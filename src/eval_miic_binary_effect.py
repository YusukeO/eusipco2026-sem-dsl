"""
Evaluate Binary Effect on MIIC Images

Compare inference results between:
- Condition A (Binary): preprocessed_thr96_normal (binarized images)
- Condition B (Raw): normal_img (original grayscale images)

Uses the same 100 common samples for fair comparison.

Author: Claude Code
Date: 2025-12-22
"""

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List, Tuple
from tqdm import tqdm
import numpy as np
from PIL import Image

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.netdsl_runtime import render_program_netdsl, render_program_L0
from src.dsl2_runtime import render_from_l2, render_program_l2
from src.metrics import iou_score, dice_score
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


class DSL2CodeGenerator:
    """Wrapper for DSL2/L0 code generation using LLaMA-Factory ChatModel."""

    def __init__(self, model_dir: str, dsl_level: str):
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
        else:  # l0
            instruction = """You are given a binary SEM-like image. Generate the PixelDSL-L0 program (CANVAS/RECT/CIRCLE only) that reproduces this image.
<image>"""

        messages = [{"role": "user", "content": instruction}]
        responses = list(self.chat_model.chat(messages, images=[str(image_path)]))
        dsl_code = self._collect_text(responses)
        torch_gc()
        return dsl_code


def find_common_samples(
    binary_dir: Path,
    raw_dir: Path,
    num_samples: int = 100,
    seed: int = 42
) -> List[Tuple[Path, Path]]:
    """
    Find common samples between binary and raw directories.
    Returns list of (binary_path, raw_path) tuples.
    """
    binary_files = {p.stem: p for p in binary_dir.glob("*.png")}
    raw_files = {p.stem: p for p in raw_dir.glob("*.jpg")}

    common_stems = sorted(set(binary_files.keys()) & set(raw_files.keys()))

    if num_samples < len(common_stems):
        random.seed(seed)
        selected = sorted(random.sample(common_stems, num_samples))
    else:
        selected = common_stems[:num_samples]

    return [(binary_files[s], raw_files[s]) for s in selected]


def evaluate_sample(
    generator: DSL2CodeGenerator,
    image_path: Path,
    dsl_level: str,
    output_dir: Path = None,
    gt_path: Path = None
) -> Dict:
    """
    Evaluate a single sample.
    gt_path: Path to ground truth (binary) image for IoU/Dice calculation.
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
        dsl_code = generator.generate_dsl(image_path)
        result["generated_code"] = dsl_code

        if dsl_level == "l2":
            rendered_img = render_program_l2(dsl_code)
        else:  # l0
            rendered_img = render_program_L0(dsl_code)

        if output_dir:
            rendered_dir = output_dir / "rendered"
            rendered_dir.mkdir(parents=True, exist_ok=True)
            rendered_path = rendered_dir / f"{image_path.stem}_rendered.png"
            rendered_img.save(rendered_path)
            result["rendered_path"] = str(rendered_path)

            # Save DSL code
            dsl_dir = output_dir / "dsl"
            dsl_dir.mkdir(parents=True, exist_ok=True)
            dsl_path = dsl_dir / f"{image_path.stem}.dsl"
            dsl_path.write_text(dsl_code, encoding="utf-8")

        result["success"] = True

        # Calculate IoU/Dice using specified GT
        if gt_path and gt_path.exists():
            gt_img = Image.open(gt_path).convert("L")
        else:
            # Use input image as GT
            gt_img = Image.open(image_path).convert("L")

        gt_arr = np.array(gt_img)
        rendered_arr = np.array(rendered_img.convert("L"))

        if gt_arr.shape != rendered_arr.shape:
            rendered_img_resized = rendered_img.convert("L").resize(
                (gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST
            )
            rendered_arr = np.array(rendered_img_resized)

        result["iou"] = iou_score(gt_arr, rendered_arr)
        result["dice"] = dice_score(gt_arr, rendered_arr)

    except Exception as e:
        result["error"] = str(e)

    return result


def run_evaluation(
    model_dir: str,
    dsl_level: str,
    sample_pairs: List[Tuple[Path, Path]],
    condition: str,  # "binary" or "raw"
    output_dir: Path,
    save_rendered: bool = True,
    use_binary_as_gt: bool = True
) -> Dict:
    """
    Run evaluation on specified condition.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*60}")
    print(f"Evaluation: {condition.upper()} condition")
    print(f"Model: {model_dir}")
    print(f"DSL Level: {dsl_level.upper()}")
    print(f"Samples: {len(sample_pairs)}")
    print(f"{'='*60}")

    generator = DSL2CodeGenerator(model_dir, dsl_level)
    print("Model loaded successfully\n")

    results = []
    save_dir = output_dir if save_rendered else None

    for binary_path, raw_path in tqdm(sample_pairs, desc=f"Evaluating {condition}"):
        input_path = binary_path if condition == "binary" else raw_path
        gt_path = binary_path if use_binary_as_gt else None

        result = evaluate_sample(generator, input_path, dsl_level, save_dir, gt_path)
        result["sample_id"] = binary_path.stem
        result["binary_path"] = str(binary_path)
        result["raw_path"] = str(raw_path)
        result["condition"] = condition
        results.append(result)

    # Compute statistics
    successful = [r for r in results if r["success"]]
    exec_rate = len(successful) / len(results) if results else 0.0

    ious = [r["iou"] for r in successful if r["iou"] is not None]
    dices = [r["dice"] for r in successful if r["dice"] is not None]

    iou_mean = float(np.mean(ious)) if ious else 0.0
    iou_std = float(np.std(ious)) if ious else 0.0
    dice_mean = float(np.mean(dices)) if dices else 0.0
    dice_std = float(np.std(dices)) if dices else 0.0

    summary = {
        "model_dir": model_dir,
        "dsl_level": dsl_level,
        "condition": condition,
        "num_samples": len(results),
        "exec_rate": exec_rate,
        "num_successful": len(successful),
        "num_failed": len(results) - len(successful),
        "iou_mean": iou_mean,
        "iou_std": iou_std,
        "dice_mean": dice_mean,
        "dice_std": dice_std
    }

    # Save results
    with open(output_dir / "results.json", "w") as f:
        json.dump({"summary": summary, "samples": results}, f, indent=2)

    with open(output_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print(f"\nResults ({condition}):")
    print(f"  Execution rate: {exec_rate:.2%} ({len(successful)}/{len(results)})")
    print(f"  Mean IoU: {iou_mean:.4f} +/- {iou_std:.4f}")
    print(f"  Mean Dice: {dice_mean:.4f} +/- {dice_std:.4f}")

    return summary


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate binary preprocessing effect on MIIC images"
    )
    parser.add_argument(
        "--model-dir",
        type=str,
        required=True,
        help="Path to trained model checkpoint"
    )
    parser.add_argument(
        "--dsl-level",
        type=str,
        required=True,
        choices=["l2", "l0"],
        help="DSL level: l2 or l0"
    )
    parser.add_argument(
        "--binary-dir",
        type=str,
        default="data/miic_iad/preprocessed_thr96_normal",
        help="Directory of binarized images"
    )
    parser.add_argument(
        "--raw-dir",
        type=str,
        default="data/miic_iad/normal_img",
        help="Directory of raw images"
    )
    parser.add_argument(
        "--num-samples",
        type=int,
        default=100,
        help="Number of samples to evaluate"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for sample selection"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        required=True,
        help="Base output directory"
    )
    parser.add_argument(
        "--condition",
        type=str,
        choices=["binary", "raw", "both"],
        default="both",
        help="Which condition to evaluate"
    )
    parser.add_argument(
        "--save-rendered",
        action="store_true",
        help="Save rendered images"
    )

    args = parser.parse_args()

    binary_dir = Path(args.binary_dir)
    raw_dir = Path(args.raw_dir)
    base_output = Path(args.output_dir)

    # Find common samples
    print(f"Finding common samples between {binary_dir} and {raw_dir}...")
    sample_pairs = find_common_samples(
        binary_dir, raw_dir,
        num_samples=args.num_samples,
        seed=args.seed
    )
    print(f"Found {len(sample_pairs)} common samples")

    # Save sample list
    base_output.mkdir(parents=True, exist_ok=True)
    sample_list = [{"binary": str(b), "raw": str(r)} for b, r in sample_pairs]
    with open(base_output / "sample_list.json", "w") as f:
        json.dump(sample_list, f, indent=2)

    summaries = {}

    if args.condition in ["binary", "both"]:
        output_binary = base_output / f"miic_{args.dsl_level}_binary"
        summaries["binary"] = run_evaluation(
            args.model_dir, args.dsl_level, sample_pairs,
            "binary", output_binary, args.save_rendered
        )

    if args.condition in ["raw", "both"]:
        output_raw = base_output / f"miic_{args.dsl_level}_raw"
        summaries["raw"] = run_evaluation(
            args.model_dir, args.dsl_level, sample_pairs,
            "raw", output_raw, args.save_rendered
        )

    # Create comparison summary if both conditions evaluated
    if args.condition == "both":
        comparison = {
            "dsl_level": args.dsl_level,
            "model_dir": args.model_dir,
            "num_samples": args.num_samples,
            "seed": args.seed,
            "binary": summaries["binary"],
            "raw": summaries["raw"],
            "delta_exec_rate": summaries["binary"]["exec_rate"] - summaries["raw"]["exec_rate"],
            "delta_iou_mean": summaries["binary"]["iou_mean"] - summaries["raw"]["iou_mean"],
            "delta_dice_mean": summaries["binary"]["dice_mean"] - summaries["raw"]["dice_mean"]
        }

        with open(base_output / "comparison_summary.json", "w") as f:
            json.dump(comparison, f, indent=2)

        print(f"\n{'='*60}")
        print("Comparison Summary (Binary - Raw):")
        print(f"  Delta Exec Rate: {comparison['delta_exec_rate']:+.2%}")
        print(f"  Delta IoU: {comparison['delta_iou_mean']:+.4f}")
        print(f"  Delta Dice: {comparison['delta_dice_mean']:+.4f}")
        print(f"{'='*60}")


if __name__ == "__main__":
    main()
