"""
Evaluate DSL2 Models on Synthetic Data

Compare L2/L1/L0 model performance on DSL2 eval dataset:
- Load trained model (L2, L1, or L0)
- Generate DSL code from DSL2 eval images
- Render code back to images
- Compute IoU and Dice metrics vs ground truth
- Report execution rate and accuracy statistics

Author: Claude Code
Date: 2025-12-02
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List
import numpy as np
from PIL import Image
from tqdm import tqdm

# Import runtime modules
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.netdsl_runtime import render_program_netdsl, render_program_L0
from src.dsl2_runtime import render_from_l2, render_program_l2
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


def compute_binary_metrics(pred_img: Image.Image, gt_img: Image.Image) -> Dict[str, float]:
    """
    Compute IoU and Dice/F1 between two binary images.
    """
    # Convert to numpy arrays
    if pred_img.mode != "1":
        pred_img = pred_img.convert("1")
    if gt_img.mode != "1":
        gt_img = gt_img.convert("1")

    pred_arr = np.array(pred_img, dtype=bool)
    gt_arr = np.array(gt_img, dtype=bool)

    # Compute intersection and union
    intersection = np.logical_and(pred_arr, gt_arr).sum()
    union = np.logical_or(pred_arr, gt_arr).sum()
    pred_sum = pred_arr.sum()
    gt_sum = gt_arr.sum()

    # IoU
    iou = intersection / union if union > 0 else 0.0

    # Dice/F1
    dice = (2 * intersection) / (pred_sum + gt_sum) if (pred_sum + gt_sum) > 0 else 0.0

    return {"iou": float(iou), "dice": float(dice)}


class DSL2CodeGenerator:
    """Wrapper for DSL2/L1/L0 code generation using LLaMA-Factory ChatModel."""

    def __init__(self, model_dir: str, dsl_level: str):
        """
        Args:
            model_dir: Path to trained model checkpoint
            dsl_level: "l2", "l1", or "l0"
        """
        self.dsl_level = dsl_level
        args = dict(
            model_name_or_path=model_dir,
            template="qwen3_vl_nothink",
            finetuning_type="full"
        )
        self.chat_model = ChatModel(args)

    def _collect_text(self, responses: List) -> str:
        """Collect response text from ChatModel responses."""
        parts = []
        for resp in responses:
            text = getattr(resp, "response_text", None)
            if text is None:
                text = str(resp)
            parts.append(text)
        return "".join(parts)

    def generate_dsl(self, image_path: Path) -> str:
        """Generate DSL code from an image."""
        if self.dsl_level == "l2":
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
        elif self.dsl_level == "l1":
            instruction = """You are given a binary SEM-like image. Generate the NetDSL-L1 program that reproduces this image.

NetDSL-L1 Syntax:
- CANVAS W H: Set canvas size
- SETW w: Set line width to w pixels
- HSTRIPE x0 x1 y: Horizontal stripe from x0 to x1 at y
- VSTRIPE x y0 y1: Vertical stripe from y0 to y1 at x
- WIRE x0 y0 d1 s1 [d2 s2 ...]: Manhattan wire (H/V segments)
- DOGBONE_H x0 x1 y: Horizontal dogbone cap
- DOGBONE_V x y0 y1: Vertical dogbone cap
- VIA x y r: Circle at (x,y) with radius r"""
        else:  # l0
            instruction = """You are given a binary SEM-like image. Generate the PixelDSL-L0 program that reproduces this image.

PixelDSL-L0 Syntax:
- CANVAS W H: Set canvas size (256x256)
- RECT x y w h: Draw filled white rectangle at (x,y) with width w and height h
- CIRCLE cx cy r: Draw filled white circle at center (cx,cy) with radius r"""

        messages = [{"role": "user", "content": instruction}]
        responses = list(self.chat_model.chat(messages, images=[str(image_path)]))
        dsl_code = self._collect_text(responses)
        torch_gc()
        return dsl_code


def evaluate_sample(
    generator: DSL2CodeGenerator,
    image_path: Path,
    gt_image_path: Path,
    dsl_level: str,
    rendered_dir: Path = None
) -> Dict:
    """
    Evaluate a single sample.

    Returns:
        Dictionary with keys: success, iou, dice, generated_code, error
    """
    result = {
        "image_path": str(image_path),
        "success": False,
        "iou": 0.0,
        "dice": 0.0,
        "generated_code": "",
        "error": None
    }

    try:
        # Generate DSL code
        dsl_code = generator.generate_dsl(image_path)
        result["generated_code"] = dsl_code

        # Render code based on DSL level
        if dsl_level == "l2":
            rendered_img = render_program_l2(dsl_code)
        elif dsl_level == "l1":
            rendered_img = render_program_netdsl(dsl_code)
        else:  # l0
            rendered_img = render_program_L0(dsl_code)

        # Save rendered image if requested
        if rendered_dir is not None:
            rendered_path = rendered_dir / f"{image_path.stem}_rendered.png"
            rendered_img.save(rendered_path)

        # Load ground truth
        gt_img = Image.open(gt_image_path)

        # Compute metrics
        metrics = compute_binary_metrics(rendered_img, gt_img)
        result["iou"] = metrics["iou"]
        result["dice"] = metrics["dice"]
        result["success"] = True

    except Exception as e:
        result["error"] = str(e)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate DSL2 model on synthetic data"
    )
    parser.add_argument(
        "--model-dir",
        type=str,
        required=True,
        help="Path to trained model checkpoint directory"
    )
    parser.add_argument(
        "--dsl-level",
        type=str,
        required=True,
        choices=["l2", "l1", "l0"],
        help="DSL level: l2 (NetDSL-L2), l1 (NetDSL-L1), or l0 (PixelDSL-L0)"
    )
    parser.add_argument(
        "--data-root",
        type=str,
        default="data/dsl2_sem",
        help="Root directory of DSL2 dataset"
    )
    parser.add_argument(
        "--split",
        type=str,
        default="eval",
        help="Data split to evaluate (default: eval)"
    )
    parser.add_argument(
        "--num-samples",
        type=int,
        default=None,
        help="Number of samples to evaluate (default: all)"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        required=True,
        help="Output directory for results"
    )
    parser.add_argument(
        "--save-rendered",
        action="store_true",
        help="Save rendered images to output_dir/rendered/"
    )

    args = parser.parse_args()

    # Setup paths
    data_root = Path(args.data_root)
    split_dir = data_root / args.split
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Collect all image files from all pattern subdirectories
    image_files = []
    for pattern_dir in ["vertical_stripe", "horizontal_line", "manhattan"]:
        pattern_path = split_dir / pattern_dir
        if pattern_path.exists():
            image_files.extend(sorted(pattern_path.glob("*.png")))

    if args.num_samples:
        image_files = image_files[:args.num_samples]

    # Setup rendered image directory if requested
    rendered_dir = None
    if args.save_rendered:
        rendered_dir = output_dir / "rendered"
        rendered_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("DSL2 Synthetic Data Evaluation")
    print("=" * 60)
    print(f"Model: {args.model_dir}")
    print(f"DSL Level: {args.dsl_level.upper()}")
    print(f"Data: {split_dir}")
    print(f"Total images found: {len(image_files)}")
    if args.save_rendered:
        print(f"Saving rendered images to: {rendered_dir}")
    print()

    # Load model
    print("Loading model...")
    generator = DSL2CodeGenerator(args.model_dir, args.dsl_level)
    print("Model loaded successfully")
    print()

    print(f"Evaluating {len(image_files)} samples...")
    print()

    # Evaluate samples
    results = []
    for img_path in tqdm(image_files, desc="Evaluating"):
        result = evaluate_sample(generator, img_path, img_path, args.dsl_level, rendered_dir)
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
        "dsl_level": args.dsl_level,
        "data_split": args.split,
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
    results_json = output_dir / "results.json"
    with open(results_json, "w", encoding="utf-8") as f:
        json.dump({
            "summary": summary,
            "samples": results
        }, f, indent=2)

    summary_json = output_dir / "summary.json"
    with open(summary_json, "w", encoding="utf-8") as f:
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
