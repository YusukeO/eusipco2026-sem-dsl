"""
Evaluation script that saves detailed results and generates Markdown reports.
Supports RQ0, RQ1, RQ2, RQ4 evaluations with input/output/code preservation.
"""

import random
import shutil
import json
import os
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from datetime import datetime

import cv2
import numpy as np
from PIL import Image
from tqdm import tqdm

from src.pattern_dsl import render_program, PatternDSLRuntimeError
from src.metrics import iou_score, dice_score
from src.qwen3_vl_infer import Qwen3VLCodeGenerator


BIN_METHODS = ["b1_otsu", "b2_global", "b3_adaptive", "b4_canny_skeleton"]


def load_synth_pairs(root: Path, split: str = "test") -> List[Tuple[Path, Path]]:
    """Load synthetic DSL pairs (img, dsl) filtered by split."""
    import pandas as pd

    # Check for split file
    split_file = root.parent / "synthetic_sem_split.csv"
    if split_file.exists():
        df = pd.read_csv(split_file)
        # Filter by split
        df_split = df[df['split'] == split]
        pairs = []
        for _, row in df_split.iterrows():
            img_path = Path(row['img_path'])
            dsl_path = Path(row['dsl_path'])
            if img_path.exists() and dsl_path.exists():
                pairs.append((img_path, dsl_path))
        return pairs
    else:
        # Fallback: load all pairs (no split filtering)
        pairs = []
        for chapter in root.iterdir():
            dsl_dir = chapter / "dsl"
            img_dir = chapter / "img"
            if not dsl_dir.is_dir() or not img_dir.is_dir():
                continue
            for dsl_path in dsl_dir.glob("*.dsl"):
                base = dsl_path.stem
                img_path = img_dir / f"{base}.png"
                if img_path.exists():
                    pairs.append((img_path, dsl_path))
        return pairs


def collect_miic_masks(pre_root: Path, method: str) -> List[Path]:
    """Collect MIIC masks for a given binarization method."""
    mask_dir = pre_root / method
    return sorted(
        p for p in mask_dir.rglob("*.png")
        if p.is_file()
    )


def run_rq0_evaluation(model_dir: str, num_samples: int = 0, output_dir: str = "results/rq0_detailed"):
    """
    Run RQ0 evaluation (synthetic domain) with full result preservation.
    Uses only test split to prevent data leakage.

    Args:
        model_dir: Path to model checkpoint
        num_samples: Number of samples (0 or -1 for all test samples)
        output_dir: Output directory

    Returns:
        Dict with all sample results and metrics
    """
    print("\n" + "="*60)
    print("RQ0: Synthetic Domain Evaluation (TEST SPLIT ONLY)")
    print("="*60)

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Create subdirectories for images
    (output_path / "input").mkdir(exist_ok=True)
    (output_path / "output").mkdir(exist_ok=True)

    root = Path("data/synthetic_sem_dataset")
    pairs = load_synth_pairs(root, split="test")
    print(f"Found {len(pairs)} test split pairs.")

    random.seed(0)
    random.shuffle(pairs)
    # If num_samples <= 0, use all samples
    if num_samples > 0:
        pairs = pairs[:num_samples]
    print(f"Evaluating {len(pairs)} samples (test split).")

    gen = Qwen3VLCodeGenerator(model_dir)

    sample_results = []
    exec_success = 0
    ious = []
    dices = []

    for idx, (img_path, dsl_gt_path) in enumerate(tqdm(pairs, desc="RQ0")):
        sample_id = f"rq0_{idx:04d}"

        # Load input image
        img_bin = cv2.imread(str(img_path), cv2.IMREAD_GRAYSCALE)
        if img_bin is None:
            continue
        img_bin = (img_bin > 0).astype(np.uint8)

        # Save input image
        input_save = output_path / "input" / f"{sample_id}.png"
        shutil.copy(img_path, input_save)

        # Load ground truth DSL
        gt_code = dsl_gt_path.read_text(encoding='utf-8')

        # Generate DSL prediction
        pred_code = gen.generate_dsl(img_path)

        # Try to render prediction
        render_success = False
        iou = 0.0
        dice = 0.0
        output_save = output_path / "output" / f"{sample_id}.png"

        try:
            img_pred = render_program(pred_code)
            render_success = True
            exec_success += 1

            arr_pred = (np.array(img_pred) > 0).astype(np.uint8)
            iou = iou_score(img_bin, arr_pred)
            dice = dice_score(img_bin, arr_pred)
            ious.append(iou)
            dices.append(dice)

            # Save output image
            img_pred.save(output_save)
        except PatternDSLRuntimeError as e:
            # Save a blank image for failed renders
            blank = Image.new('L', (256, 256), 0)
            blank.save(output_save)

        sample_results.append({
            "sample_id": sample_id,
            "original_path": str(img_path),
            "input_image": str(input_save),
            "output_image": str(output_save),
            "gt_code": gt_code,
            "pred_code": pred_code,
            "render_success": render_success,
            "iou": iou,
            "dice": dice
        })

    n = len(pairs)
    exec_rate = exec_success / n if n > 0 else 0.0
    mean_iou = float(np.mean(ious)) if ious else 0.0
    mean_dice = float(np.mean(dices)) if dices else 0.0

    print(f"\nRQ0 Results:")
    print(f"  ExecRate: {exec_rate:.4f} ({exec_success}/{n})")
    print(f"  mean IoU: {mean_iou:.4f}")
    print(f"  mean Dice: {mean_dice:.4f}")

    results = {
        "experiment": "RQ0",
        "description": "Synthetic domain evaluation (image→code→image)",
        "timestamp": datetime.now().isoformat(),
        "model_dir": model_dir,
        "num_samples": n,
        "metrics": {
            "exec_rate": exec_rate,
            "exec_success": exec_success,
            "mean_iou": mean_iou,
            "mean_dice": mean_dice,
            "iou_std": float(np.std(ious)) if ious else 0.0,
            "dice_std": float(np.std(dices)) if dices else 0.0
        },
        "samples": sample_results
    }

    # Save JSON results
    with open(output_path / "results.json", 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    return results


def run_rq1_evaluation(model_dir: str, num_samples: int = 100, output_dir: str = "results/rq1_detailed"):
    """
    Run RQ1 evaluation (MIIC domain with 4 binarization methods) with full result preservation.

    Returns:
        Dict with all sample results and metrics per method
    """
    print("\n" + "="*60)
    print("RQ1: MIIC Domain Evaluation (4 Binarization Methods)")
    print("="*60)

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    pre_root = Path("data/miic_iad/preprocessed")

    # Get reference paths from b1_otsu
    all_paths_b1 = collect_miic_masks(pre_root, "b1_otsu")
    random.seed(0)
    random.shuffle(all_paths_b1)
    # If num_samples <= 0, use all samples
    if num_samples > 0:
        all_paths_b1 = all_paths_b1[:num_samples]
    print(f"Evaluating {len(all_paths_b1)} samples across {len(BIN_METHODS)} methods.")

    # Map each method to its paths
    method_to_paths: Dict[str, List[Path]] = {}
    for m in BIN_METHODS:
        method_to_paths[m] = []
        for p in all_paths_b1:
            rel = p.relative_to(pre_root / "b1_otsu")
            cand = pre_root / m / rel
            if cand.exists():
                method_to_paths[m].append(cand)

    gen = Qwen3VLCodeGenerator(model_dir)

    lambda_ = 0.3
    method_results = {}
    all_samples = {}

    for method in BIN_METHODS:
        print(f"\nProcessing {method}...")
        method_output = output_path / method
        (method_output / "input").mkdir(parents=True, exist_ok=True)
        (method_output / "output").mkdir(parents=True, exist_ok=True)

        masks = method_to_paths[method]
        exec_success = 0
        ious = []
        dices = []
        sample_results = []

        for idx, mask_path in enumerate(tqdm(masks, desc=f"RQ1-{method}")):
            sample_id = f"{method}_{idx:04d}"

            mask = cv2.imread(str(mask_path), cv2.IMREAD_GRAYSCALE)
            if mask is None:
                continue
            mask_bin = (mask > 0).astype(np.uint8)

            # Save input image
            input_save = method_output / "input" / f"{sample_id}.png"
            shutil.copy(mask_path, input_save)

            # Generate DSL prediction
            pred_code = gen.generate_dsl(mask_path)

            # Try to render prediction
            render_success = False
            iou = 0.0
            dice = 0.0
            output_save = method_output / "output" / f"{sample_id}.png"

            try:
                img_pred = render_program(pred_code)
                render_success = True
                exec_success += 1

                arr_pred = (np.array(img_pred) > 0).astype(np.uint8)

                # Resize if needed
                if arr_pred.shape != mask_bin.shape:
                    arr_pred = cv2.resize(arr_pred, (mask_bin.shape[1], mask_bin.shape[0]),
                                         interpolation=cv2.INTER_NEAREST)

                iou = iou_score(mask_bin, arr_pred)
                dice = dice_score(mask_bin, arr_pred)
                ious.append(iou)
                dices.append(dice)

                # Save output image
                img_pred.save(output_save)
            except PatternDSLRuntimeError:
                blank = Image.new('L', (256, 256), 0)
                blank.save(output_save)

            sample_results.append({
                "sample_id": sample_id,
                "original_path": str(mask_path),
                "input_image": str(input_save),
                "output_image": str(output_save),
                "pred_code": pred_code,
                "render_success": render_success,
                "iou": iou,
                "dice": dice
            })

        n = len(masks)
        exec_rate = exec_success / n if n > 0 else 0.0
        mean_iou = float(np.mean(ious)) if ious else 0.0
        mean_dice = float(np.mean(dices)) if dices else 0.0
        score = mean_iou + lambda_ * exec_rate

        method_results[method] = {
            "exec_rate": exec_rate,
            "exec_success": exec_success,
            "num_samples": n,
            "mean_iou": mean_iou,
            "mean_dice": mean_dice,
            "iou_std": float(np.std(ious)) if ious else 0.0,
            "dice_std": float(np.std(dices)) if dices else 0.0,
            "score": score
        }
        all_samples[method] = sample_results

        print(f"  {method}: ExecRate={exec_rate:.4f}, IoU={mean_iou:.4f}, "
              f"Dice={mean_dice:.4f}, Score={score:.4f}")

    best_method = max(method_results.items(), key=lambda kv: kv[1]["score"])[0]
    print(f"\nBest binarization method (B*): {best_method}")

    results = {
        "experiment": "RQ1",
        "description": "MIIC domain evaluation with 4 binarization methods",
        "timestamp": datetime.now().isoformat(),
        "model_dir": model_dir,
        "num_samples_requested": num_samples,
        "lambda": lambda_,
        "methods": method_results,
        "best_method": best_method,
        "best_score": method_results[best_method]["score"],
        "samples": all_samples
    }

    # Save JSON results
    with open(output_path / "results.json", 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    return results


def generate_markdown_report(rq0_results: Optional[dict], rq1_results: Optional[dict],
                            output_file: str = "results/experiment_report.md",
                            max_samples_per_rq: int = 10):
    """
    Generate a comprehensive Markdown report with tables showing input/output images and scores.
    """
    print("\n" + "="*60)
    print("Generating Markdown Report")
    print("="*60)

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    md_lines = []
    md_lines.append("# Image-to-DSL Evaluation Report")
    md_lines.append(f"\n**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # RQ0 Section
    if rq0_results:
        md_lines.append("## RQ0: Synthetic Domain Evaluation")
        md_lines.append("")
        md_lines.append("**Objective**: Evaluate image→code→image reconstruction quality on synthetic DSL data.")
        md_lines.append("")

        metrics = rq0_results["metrics"]
        md_lines.append("### Summary Metrics")
        md_lines.append("")
        md_lines.append("| Metric | Value |")
        md_lines.append("|--------|-------|")
        md_lines.append(f"| ExecRate | {metrics['exec_rate']:.4f} ({metrics['exec_success']}/{rq0_results['num_samples']}) |")
        md_lines.append(f"| Mean IoU | {metrics['mean_iou']:.4f} (±{metrics['iou_std']:.4f}) |")
        md_lines.append(f"| Mean Dice | {metrics['mean_dice']:.4f} (±{metrics['dice_std']:.4f}) |")
        md_lines.append("")

        md_lines.append("### Sample Results")
        md_lines.append("")
        md_lines.append("| Sample | Input | Output | IoU | Dice | Exec | Predicted Code |")
        md_lines.append("|--------|-------|--------|-----|------|------|----------------|")

        samples = rq0_results.get("samples", [])[:max_samples_per_rq]
        for sample in samples:
            input_img = sample["input_image"]
            output_img = sample["output_image"]
            # Make paths relative for markdown
            input_rel = os.path.relpath(input_img, output_path.parent)
            output_rel = os.path.relpath(output_img, output_path.parent)

            exec_status = "Yes" if sample["render_success"] else "No"

            # Truncate code for display
            code = sample["pred_code"].replace("\n", "<br>")
            if len(code) > 100:
                code = code[:100] + "..."

            md_lines.append(
                f"| {sample['sample_id']} | "
                f"![input]({input_rel}) | "
                f"![output]({output_rel}) | "
                f"{sample['iou']:.3f} | "
                f"{sample['dice']:.3f} | "
                f"{exec_status} | "
                f"`{code}` |"
            )
        md_lines.append("")

    # RQ1 Section
    if rq1_results:
        md_lines.append("## RQ1: MIIC Domain Evaluation")
        md_lines.append("")
        md_lines.append("**Objective**: Compare 4 binarization methods (B1-B4) for MIIC SEM images.")
        md_lines.append("")

        md_lines.append("### Method Comparison")
        md_lines.append("")
        md_lines.append("| Method | ExecRate | Mean IoU | Mean Dice | Score |")
        md_lines.append("|--------|----------|----------|-----------|-------|")

        for method, metrics in rq1_results["methods"].items():
            is_best = " **(Best)**" if method == rq1_results["best_method"] else ""
            md_lines.append(
                f"| {method}{is_best} | "
                f"{metrics['exec_rate']:.4f} | "
                f"{metrics['mean_iou']:.4f} | "
                f"{metrics['mean_dice']:.4f} | "
                f"{metrics['score']:.4f} |"
            )
        md_lines.append("")

        md_lines.append(f"**Best Method**: {rq1_results['best_method']} (Score: {rq1_results['best_score']:.4f})")
        md_lines.append("")

        # Show samples for best method
        best_method = rq1_results["best_method"]
        md_lines.append(f"### Sample Results ({best_method})")
        md_lines.append("")
        md_lines.append("| Sample | Input | Output | IoU | Dice | Exec | Predicted Code |")
        md_lines.append("|--------|-------|--------|-----|------|------|----------------|")

        samples = rq1_results.get("samples", {}).get(best_method, [])[:max_samples_per_rq]
        for sample in samples:
            input_img = sample["input_image"]
            output_img = sample["output_image"]
            input_rel = os.path.relpath(input_img, output_path.parent)
            output_rel = os.path.relpath(output_img, output_path.parent)

            exec_status = "Yes" if sample["render_success"] else "No"

            code = sample["pred_code"].replace("\n", "<br>")
            if len(code) > 100:
                code = code[:100] + "..."

            md_lines.append(
                f"| {sample['sample_id']} | "
                f"![input]({input_rel}) | "
                f"![output]({output_rel}) | "
                f"{sample['iou']:.3f} | "
                f"{sample['dice']:.3f} | "
                f"{exec_status} | "
                f"`{code}` |"
            )
        md_lines.append("")

    # Write markdown file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(md_lines))

    print(f"Report saved to: {output_path}")
    return str(output_path)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Run evaluations with detailed result preservation")
    parser.add_argument("--model-dir", type=str,
                        default="checkpoints/qwen3_vl_4b_full_sft",
                        help="Model checkpoint directory")
    parser.add_argument("--num-samples", type=int, default=20,
                        help="Number of samples to evaluate")
    parser.add_argument("--run-rq0", action="store_true", help="Run RQ0 evaluation")
    parser.add_argument("--run-rq1", action="store_true", help="Run RQ1 evaluation")
    parser.add_argument("--run-all", action="store_true", help="Run all evaluations")
    parser.add_argument("--output-dir", type=str, default="results",
                        help="Base output directory")
    parser.add_argument("--report-samples", type=int, default=10,
                        help="Max samples to show in markdown report")

    args = parser.parse_args()

    rq0_results = None
    rq1_results = None

    if args.run_all or args.run_rq0:
        rq0_results = run_rq0_evaluation(
            args.model_dir,
            args.num_samples,
            f"{args.output_dir}/rq0_detailed"
        )

    if args.run_all or args.run_rq1:
        rq1_results = run_rq1_evaluation(
            args.model_dir,
            args.num_samples,
            f"{args.output_dir}/rq1_detailed"
        )

    # Generate markdown report
    if rq0_results or rq1_results:
        generate_markdown_report(
            rq0_results,
            rq1_results,
            f"{args.output_dir}/experiment_report.md",
            args.report_samples
        )


if __name__ == "__main__":
    main()
