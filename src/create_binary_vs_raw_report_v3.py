#!/usr/bin/env python3
"""
Generate Binary vs Raw comparison report for DSL2 v3.

Creates a markdown report with:
- Input images (Binary and Raw)
- Output images (from Binary and Raw inputs)
- Generated DSL codes
- Structural metrics comparison with winner determination

Author: Claude Code
Date: 2025-12-23
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional
import argparse

import numpy as np
from PIL import Image

# Import structural metrics
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.structural_metrics import boundary_f1, skeleton_bf1, assd, hd95


def load_mask_u8(path: Path) -> np.ndarray:
    """Load image as binary mask (0/255)."""
    img = Image.open(path).convert("L")
    arr = np.asarray(img, dtype=np.uint8)
    return (arr > 0).astype(np.uint8) * 255


def compute_iou_dice(gt: np.ndarray, pred: np.ndarray) -> Dict[str, float]:
    """Compute IoU and Dice."""
    gt_b = gt > 0
    pred_b = pred > 0
    inter = (gt_b & pred_b).sum()
    union = (gt_b | pred_b).sum()
    gt_sum = gt_b.sum()
    pred_sum = pred_b.sum()

    iou = float(inter / (union + 1e-9))
    dice = float(2 * inter / (gt_sum + pred_sum + 1e-9))
    return {"iou": iou, "dice": dice}


def compute_all_metrics(gt_path: Path, pred_path: Path) -> Dict[str, float]:
    """Compute all structural metrics."""
    try:
        gt_u8 = load_mask_u8(gt_path)
        pred_u8 = load_mask_u8(pred_path)

        gt_b = gt_u8 > 0
        pred_b = pred_u8 > 0

        metrics = compute_iou_dice(gt_u8, pred_u8)
        metrics["boundary_f1"] = boundary_f1(gt_b, pred_b, tol=2)
        metrics["skeleton_f1"] = skeleton_bf1(gt_b, pred_b, tol=2)
        metrics["assd"] = assd(gt_b, pred_b)
        metrics["hd95"] = hd95(gt_b, pred_b)

        return metrics
    except Exception as e:
        return {"error": str(e), "iou": 0.0, "dice": 0.0, "boundary_f1": 0.0, "skeleton_f1": 0.0}


def determine_winner(binary_metrics: Dict, raw_metrics: Dict, metric_name: str) -> str:
    """Determine winner for a metric (higher is better for most, lower for distance metrics)."""
    lower_is_better = metric_name in ["assd", "hd95"]

    b_val = binary_metrics.get(metric_name, 0)
    r_val = raw_metrics.get(metric_name, 0)

    if b_val is None or np.isnan(b_val):
        b_val = 0 if not lower_is_better else float('inf')
    if r_val is None or np.isnan(r_val):
        r_val = 0 if not lower_is_better else float('inf')

    if lower_is_better:
        if b_val < r_val:
            return "Binary"
        elif r_val < b_val:
            return "Raw"
        else:
            return "Tie"
    else:
        if b_val > r_val:
            return "Binary"
        elif r_val > b_val:
            return "Raw"
        else:
            return "Tie"


def generate_report(
    binary_results_dir: Path,
    raw_results_dir: Path,
    binary_input_dir: Path,
    raw_input_dir: Path,
    output_path: Path,
    num_samples: int = 0  # 0 = all samples
):
    """Generate the comparison report."""

    # Load results
    with open(binary_results_dir / "results.json") as f:
        binary_data = json.load(f)
    with open(raw_results_dir / "results.json") as f:
        raw_data = json.load(f)

    binary_samples = {Path(s["input_path"]).stem: s for s in binary_data["samples"]}
    raw_samples = {Path(s["input_path"]).stem: s for s in raw_data["samples"]}

    # Find common samples
    common_ids = set(binary_samples.keys()) & set(raw_samples.keys())
    common_ids = sorted(list(common_ids))
    if num_samples > 0:
        common_ids = common_ids[:num_samples]

    # Compute metrics for each sample
    all_metrics_binary = []
    all_metrics_raw = []
    sample_details = []

    for sid in common_ids:
        b_sample = binary_samples[sid]
        r_sample = raw_samples[sid]

        # GT is always binary
        gt_path = binary_input_dir / f"{sid}.png"

        # Rendered paths
        b_rendered_path = binary_results_dir / "rendered" / f"{sid}_rendered.png"
        r_rendered_path = raw_results_dir / "rendered" / f"{sid}_rendered.png"

        if not b_rendered_path.exists() or not r_rendered_path.exists():
            continue

        # Compute metrics
        b_metrics = compute_all_metrics(gt_path, b_rendered_path)
        r_metrics = compute_all_metrics(gt_path, r_rendered_path)

        all_metrics_binary.append(b_metrics)
        all_metrics_raw.append(r_metrics)

        # Create relative paths from report location (results/)
        sample_details.append({
            "id": sid,
            "binary_input": f"../data/miic_iad/preprocessed_thr96_normal/{sid}.png",
            "raw_input": f"../data/miic_iad/normal_img/{sid}.jpg",
            "binary_output": f"dsl2_v3_miic_binary_l2/rendered/{sid}_rendered.png",
            "raw_output": f"dsl2_v3_miic_raw_l2/rendered/{sid}_rendered.png",
            "binary_dsl": b_sample.get("generated_code", ""),
            "raw_dsl": r_sample.get("generated_code", ""),
            "binary_metrics": b_metrics,
            "raw_metrics": r_metrics
        })

    # Generate markdown
    lines = []
    lines.append(f"# Binary vs Raw Input Comparison Report (v3)")
    lines.append(f"")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"")
    lines.append(f"## Summary")
    lines.append(f"")
    lines.append(f"- **Model**: DSL2 v3 (Qwen3-VL-8B)")
    lines.append(f"- **Ground Truth**: Binary (thr96) images")
    lines.append(f"- **Samples Evaluated**: {len(sample_details)}")
    lines.append(f"")

    # Aggregate metrics
    if all_metrics_binary:
        lines.append(f"### Aggregate Metrics")
        lines.append(f"")
        lines.append(f"| Metric | Binary Input | Raw Input | Winner |")
        lines.append(f"|--------|--------------|-----------|--------|")

        for metric in ["iou", "dice", "boundary_f1", "skeleton_f1"]:
            b_vals = [m.get(metric, 0) for m in all_metrics_binary if m.get(metric) is not None]
            r_vals = [m.get(metric, 0) for m in all_metrics_raw if m.get(metric) is not None]

            b_mean = np.mean(b_vals) if b_vals else 0
            r_mean = np.mean(r_vals) if r_vals else 0

            winner = "Binary" if b_mean > r_mean else ("Raw" if r_mean > b_mean else "Tie")
            lines.append(f"| {metric.upper()} | {b_mean:.4f} | {r_mean:.4f} | **{winner}** |")

        lines.append(f"")

    # Per-sample results
    lines.append(f"## Per-Sample Comparison")
    lines.append(f"")

    for i, detail in enumerate(sample_details):  # Show all samples
        lines.append(f"### Sample {i+1}: {detail['id']}")
        lines.append(f"")

        # Images table
        lines.append(f"| Input (Binary) | Input (Raw) | Output (Binary) | Output (Raw) |")
        lines.append(f"|----------------|-------------|-----------------|--------------|")
        lines.append(f"| ![Binary]({detail['binary_input']}) | ![Raw]({detail['raw_input']}) | ![OutB]({detail['binary_output']}) | ![OutR]({detail['raw_output']}) |")
        lines.append(f"")

        # Metrics table
        lines.append(f"**Metrics:**")
        lines.append(f"")
        lines.append(f"| Metric | Binary | Raw | Winner |")
        lines.append(f"|--------|--------|-----|--------|")

        for metric in ["iou", "dice", "boundary_f1", "skeleton_f1"]:
            b_val = detail['binary_metrics'].get(metric, 0)
            r_val = detail['raw_metrics'].get(metric, 0)
            winner = determine_winner(detail['binary_metrics'], detail['raw_metrics'], metric)
            lines.append(f"| {metric.upper()} | {b_val:.4f} | {r_val:.4f} | **{winner}** |")

        lines.append(f"")

        # DSL codes (truncated)
        lines.append(f"<details>")
        lines.append(f"<summary>Generated DSL (Binary Input)</summary>")
        lines.append(f"")
        lines.append(f"```")
        lines.append(detail['binary_dsl'][:500] + ("..." if len(detail['binary_dsl']) > 500 else ""))
        lines.append(f"```")
        lines.append(f"</details>")
        lines.append(f"")
        lines.append(f"<details>")
        lines.append(f"<summary>Generated DSL (Raw Input)</summary>")
        lines.append(f"")
        lines.append(f"```")
        lines.append(detail['raw_dsl'][:500] + ("..." if len(detail['raw_dsl']) > 500 else ""))
        lines.append(f"```")
        lines.append(f"</details>")
        lines.append(f"")
        lines.append(f"---")
        lines.append(f"")

    # Write report
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    print(f"Report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary-results", type=str, required=True)
    parser.add_argument("--raw-results", type=str, required=True)
    parser.add_argument("--binary-input-dir", type=str, default="data/miic_iad/preprocessed_thr96_normal")
    parser.add_argument("--raw-input-dir", type=str, default="data/miic_iad/normal_img")
    parser.add_argument("--output", type=str, required=True)
    parser.add_argument("--num-samples", type=int, default=0, help="0 for all samples")

    args = parser.parse_args()

    generate_report(
        Path(args.binary_results),
        Path(args.raw_results),
        Path(args.binary_input_dir),
        Path(args.raw_input_dir),
        Path(args.output),
        args.num_samples
    )


if __name__ == "__main__":
    main()
