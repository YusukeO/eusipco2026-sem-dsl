"""
Evaluate DSL2 v3 Models on MIIC Real Images (Binary vs Raw Comparison)

Key features:
- Support both Binary and Raw input images
- Always use Binary (thr96) images as Ground Truth for fair comparison
- Use common_100_files.txt for reproducible evaluation set

Author: Claude Code
Date: 2025-12-23
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List
from tqdm import tqdm
import numpy as np
from PIL import Image

# Import runtime modules
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.netdsl_runtime import render_program_netdsl, render_program_L0
from src.dsl2_runtime import render_from_l2, render_program_l2
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


def compute_binary_metrics(pred_img: Image.Image, gt_img: Image.Image) -> Dict[str, float]:
    """Compute IoU and Dice between two binary images."""
    # Convert to numpy arrays
    if pred_img.mode != "L":
        pred_img = pred_img.convert("L")
    if gt_img.mode != "L":
        gt_img = gt_img.convert("L")

    pred_arr = np.array(pred_img) > 127
    gt_arr = np.array(gt_img) > 127

    # Ensure same size
    if pred_arr.shape != gt_arr.shape:
        pred_img_resized = pred_img.resize((gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST)
        pred_arr = np.array(pred_img_resized) > 127

    # Compute metrics
    intersection = np.logical_and(pred_arr, gt_arr).sum()
    union = np.logical_or(pred_arr, gt_arr).sum()
    pred_sum = pred_arr.sum()
    gt_sum = gt_arr.sum()

    iou = intersection / union if union > 0 else 0.0
    dice = (2 * intersection) / (pred_sum + gt_sum) if (pred_sum + gt_sum) > 0 else 0.0

    return {"iou": float(iou), "dice": float(dice)}


class DSL2CodeGenerator:
    """Wrapper for DSL2 code generation using LLaMA-Factory ChatModel."""

    def __init__(self, model_dir: str, dsl_level: str = "l2"):
        self.dsl_level = dsl_level
        args = dict(
            model_name_or_path=model_dir,
            template="qwen3_vl_nothink",
            finetuning_type="full"
        )
        self.chat_model = ChatModel(args)

    def _collect_text(self, responses: List) -> str:
        parts = []
        for resp in responses:
            text = getattr(resp, "response_text", None)
            if text is None:
                text = str(resp)
            parts.append(text)
        return "".join(parts)

    def generate_dsl(self, image_path: Path) -> str:
        instruction = """You are given a binary SEM-like image. Generate the NetDSL-L2 program that reproduces this image.

NetDSL-L2 Syntax:
- CANVAS W H: Set canvas size (256x256)
- WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments: Manhattan wiring with optional dogbone caps
  - x0, y0: start position
  - base_w: line width
  - cap_s_len, cap_s_w: start cap length and width (0 for none)
  - cap_e_len, cap_e_w: end cap length and width (0 for none)
  - segments: H length or V length sequence
- VIA x y r: Circle at (x,y) with radius r"""

        messages = [{"role": "user", "content": instruction}]
        responses = list(self.chat_model.chat(messages, images=[str(image_path)]))
        dsl_code = self._collect_text(responses)
        torch_gc()
        return dsl_code


def evaluate_sample(
    generator: DSL2CodeGenerator,
    input_image_path: Path,
    gt_image_path: Path,
    output_dir: Path = None,
    save_dsl: bool = True
) -> Dict:
    """
    Evaluate a single sample.

    Args:
        input_image_path: Path to input image (Binary or Raw)
        gt_image_path: Path to ground truth image (always Binary thr96)
        output_dir: Directory to save results
        save_dsl: Whether to save DSL code to file
    """
    result = {
        "input_path": str(input_image_path),
        "gt_path": str(gt_image_path),
        "success": False,
        "iou": 0.0,
        "dice": 0.0,
        "generated_code": "",
        "error": None
    }

    try:
        # Generate DSL code
        dsl_code = generator.generate_dsl(input_image_path)
        result["generated_code"] = dsl_code

        # Save DSL code
        if save_dsl and output_dir:
            dsl_dir = output_dir / "dsl"
            dsl_dir.mkdir(parents=True, exist_ok=True)
            dsl_path = dsl_dir / f"{input_image_path.stem}.dsl"
            with open(dsl_path, "w") as f:
                f.write(dsl_code)

        # Render code
        rendered_img = render_program_l2(dsl_code)

        # Save rendered image
        if output_dir:
            rendered_dir = output_dir / "rendered"
            rendered_dir.mkdir(parents=True, exist_ok=True)
            rendered_path = rendered_dir / f"{input_image_path.stem}_rendered.png"
            rendered_img.save(rendered_path)
            result["rendered_path"] = str(rendered_path)

        # Load ground truth (always Binary thr96)
        gt_img = Image.open(gt_image_path)

        # Compute metrics against Binary GT
        metrics = compute_binary_metrics(rendered_img, gt_img)
        result["iou"] = metrics["iou"]
        result["dice"] = metrics["dice"]
        result["success"] = True

    except Exception as e:
        result["error"] = str(e)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate DSL2 v3 model on MIIC images (Binary vs Raw)"
    )
    parser.add_argument(
        "--model-dir",
        type=str,
        required=True,
        help="Path to trained model checkpoint"
    )
    parser.add_argument(
        "--input-type",
        type=str,
        required=True,
        choices=["binary", "raw"],
        help="Input image type: binary (thr96) or raw"
    )
    parser.add_argument(
        "--binary-dir",
        type=str,
        default="data/miic_iad/preprocessed_thr96_normal",
        help="Directory of binary (thr96) images (also used as GT)"
    )
    parser.add_argument(
        "--raw-dir",
        type=str,
        default="data/miic_iad/normal_img",
        help="Directory of raw images"
    )
    parser.add_argument(
        "--file-list",
        type=str,
        default="data/miic_iad/common_100_files.txt",
        help="File containing list of images to evaluate"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        required=True,
        help="Output directory for results"
    )
    parser.add_argument(
        "--num-samples",
        type=int,
        default=None,
        help="Limit number of samples (default: all in file list)"
    )

    args = parser.parse_args()

    # Setup paths
    binary_dir = Path(args.binary_dir)
    raw_dir = Path(args.raw_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Load file list
    with open(args.file_list, "r") as f:
        file_names = [line.strip() for line in f if line.strip()]

    if args.num_samples:
        file_names = file_names[:args.num_samples]

    # Build input and GT paths
    input_paths = []
    gt_paths = []

    for name in file_names:
        # GT is always binary (thr96)
        gt_path = binary_dir / f"{name}.png"
        if not gt_path.exists():
            print(f"Warning: GT not found for {name}, skipping")
            continue

        # Input depends on input_type
        if args.input_type == "binary":
            input_path = binary_dir / f"{name}.png"
        else:  # raw
            # Try both .jpg and .png extensions
            input_path = raw_dir / f"{name}.jpg"
            if not input_path.exists():
                input_path = raw_dir / f"{name}.png"

        if not input_path.exists():
            print(f"Warning: Input not found for {name}, skipping")
            continue

        input_paths.append(input_path)
        gt_paths.append(gt_path)

    print("=" * 60)
    print("DSL2 v3 MIIC Evaluation")
    print("=" * 60)
    print(f"Model: {args.model_dir}")
    print(f"Input Type: {args.input_type.upper()}")
    print(f"GT Type: Binary (thr96)")
    print(f"Samples: {len(input_paths)}")
    print()

    # Load model
    print("Loading model...")
    generator = DSL2CodeGenerator(args.model_dir)
    print("Model loaded successfully")
    print()

    # Evaluate samples
    results = []
    for input_path, gt_path in tqdm(zip(input_paths, gt_paths), total=len(input_paths), desc="Evaluating"):
        result = evaluate_sample(generator, input_path, gt_path, output_dir)
        results.append(result)

    # Compute statistics
    successful = [r for r in results if r["success"]]
    exec_rate = len(successful) / len(results) if results else 0.0

    if successful:
        mean_iou = np.mean([r["iou"] for r in successful])
        std_iou = np.std([r["iou"] for r in successful])
        mean_dice = np.mean([r["dice"] for r in successful])
        std_dice = np.std([r["dice"] for r in successful])
    else:
        mean_iou = std_iou = mean_dice = std_dice = 0.0

    # Summary
    summary = {
        "model_dir": args.model_dir,
        "input_type": args.input_type,
        "gt_type": "binary_thr96",
        "num_samples": len(results),
        "exec_rate": exec_rate,
        "mean_iou": float(mean_iou),
        "std_iou": float(std_iou),
        "mean_dice": float(mean_dice),
        "std_dice": float(std_dice),
        "num_successful": len(successful),
        "num_failed": len(results) - len(successful)
    }

    # Save results
    with open(output_dir / "results.json", "w") as f:
        json.dump({"summary": summary, "samples": results}, f, indent=2)

    with open(output_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    # Print summary
    print()
    print("=" * 60)
    print("Results:")
    print(f"  Total samples: {len(results)}")
    print(f"  Execution rate: {exec_rate:.2%} ({len(successful)}/{len(results)})")
    print(f"  Mean IoU: {mean_iou:.4f} ± {std_iou:.4f}")
    print(f"  Mean Dice: {mean_dice:.4f} ± {std_dice:.4f}")
    print()
    print(f"Results saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
