"""
Evaluate DSL2 Models on MIIC Real Images

Evaluate image-to-code generation on real SEM images.
For MIIC, the input image IS the ground truth, so we can calculate:
- Execution rate (ExecRate): percentage of valid DSL programs
- IoU/Dice: comparing rendered output to input image
- Generated DSL code

Author: Claude Code
Date: 2025-12-02
Updated: 2025-12-03 - Added IoU/Dice calculation (input image = GT)
"""

import argparse
import json
import random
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
from src.metrics import iou_score, dice_score
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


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
    dsl_level: str,
    output_dir: Path = None
) -> Dict:
    """
    Evaluate a single sample.

    For MIIC, the input image is the ground truth.
    We compare rendered output to input image to calculate IoU/Dice.

    Returns:
        Dictionary with keys: success, generated_code, error, rendered_path, iou, dice
    """
    result = {
        "image_path": str(image_path),
        "success": False,
        "generated_code": "",
        "error": None,
        "rendered_path": None,
        "iou": None,
        "dice": None
    }

    try:
        # Generate DSL code
        dsl_code = generator.generate_dsl(image_path)
        result["generated_code"] = dsl_code

        # Try to render code (to verify validity)
        if dsl_level == "l2":
            rendered_img = render_program_l2(dsl_code)
        elif dsl_level == "l1":
            rendered_img = render_program_netdsl(dsl_code)
        else:  # l0
            rendered_img = render_program_L0(dsl_code)

        # Save rendered image if output_dir provided
        if output_dir:
            rendered_dir = output_dir / "rendered"
            rendered_dir.mkdir(parents=True, exist_ok=True)
            rendered_path = rendered_dir / f"{image_path.stem}_rendered.png"
            rendered_img.save(rendered_path)
            result["rendered_path"] = str(rendered_path)

        result["success"] = True

        # Calculate IoU/Dice: input image is the ground truth
        gt_img = Image.open(image_path).convert("L")
        gt_arr = np.array(gt_img)

        # Convert rendered image to numpy array
        rendered_arr = np.array(rendered_img.convert("L"))

        # Ensure same size (resize rendered to match GT if needed)
        if gt_arr.shape != rendered_arr.shape:
            rendered_img_resized = rendered_img.convert("L").resize(
                (gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST
            )
            rendered_arr = np.array(rendered_img_resized)

        # Calculate metrics
        result["iou"] = iou_score(gt_arr, rendered_arr)
        result["dice"] = dice_score(gt_arr, rendered_arr)

    except Exception as e:
        result["error"] = str(e)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate DSL2 model on MIIC real images"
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
        "--miic-root",
        type=str,
        default="data/miic_iad/preprocessed_thr96_normal",
        help="Root directory of preprocessed MIIC images"
    )
    parser.add_argument(
        "--num-samples",
        type=int,
        default=100,
        help="Number of samples to evaluate (default: 100)"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for sample selection (default: 42)"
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
        help="Save rendered images"
    )

    args = parser.parse_args()

    # Setup paths
    miic_root = Path(args.miic_root)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("DSL2 MIIC Real Image Evaluation")
    print("=" * 60)
    print(f"Model: {args.model_dir}")
    print(f"DSL Level: {args.dsl_level.upper()}")
    print(f"Data: {miic_root}")
    print()

    # Load model
    print("Loading model...")
    generator = DSL2CodeGenerator(args.model_dir, args.dsl_level)
    print("Model loaded successfully")
    print()

    # Get image files with fixed random sampling for reproducibility
    all_image_files = sorted(miic_root.glob("*.png"))

    # Use fixed seed for reproducible sampling across L2/L1/L0 evaluations
    if args.num_samples and args.num_samples < len(all_image_files):
        random.seed(args.seed)
        image_files = sorted(random.sample(all_image_files, args.num_samples))
        print(f"Selected {args.num_samples} samples with seed={args.seed}")
    else:
        image_files = all_image_files

    print(f"Evaluating {len(image_files)} samples...")
    print()

    # Evaluate samples
    results = []
    save_dir = output_dir if args.save_rendered else None

    for img_path in tqdm(image_files, desc="Evaluating"):
        result = evaluate_sample(generator, img_path, args.dsl_level, save_dir)
        results.append(result)

    # Compute statistics
    successful = [r for r in results if r["success"]]
    exec_rate = len(successful) / len(results) if results else 0.0

    # Calculate IoU/Dice statistics for successful samples
    ious = [r["iou"] for r in successful if r["iou"] is not None]
    dices = [r["dice"] for r in successful if r["dice"] is not None]

    iou_mean = float(np.mean(ious)) if ious else 0.0
    iou_std = float(np.std(ious)) if ious else 0.0
    dice_mean = float(np.mean(dices)) if dices else 0.0
    dice_std = float(np.std(dices)) if dices else 0.0

    # Summary
    summary = {
        "model_dir": args.model_dir,
        "dsl_level": args.dsl_level,
        "miic_root": str(miic_root),
        "num_samples": len(results),
        "seed": args.seed,
        "exec_rate": exec_rate,
        "num_successful": len(successful),
        "num_failed": len(results) - len(successful),
        "iou_mean": iou_mean,
        "iou_std": iou_std,
        "dice_mean": dice_mean,
        "dice_std": dice_std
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
    if ious:
        print(f"  Mean IoU: {iou_mean:.4f} ± {iou_std:.4f}")
        print(f"  Mean Dice: {dice_mean:.4f} ± {dice_std:.4f}")
    print()
    print(f"Results saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
