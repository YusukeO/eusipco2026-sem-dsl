#!/usr/bin/env python3
"""
Generate Synthetic evaluation report for DSL2 v3.

Creates a markdown report with:
- Input images and GT
- Output images (rendered from generated DSL)
- Generated DSL codes
- Structural metrics

Author: Claude Code
Date: 2025-12-24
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


def generate_report(
    results_dir: Path,
    data_dir: Path,
    output_path: Path,
    num_display: int = 0  # 0 = all samples
):
    """Generate the evaluation report."""

    # Load results
    with open(results_dir / "results.json") as f:
        data = json.load(f)

    samples = data["samples"]
    summary = data.get("summary", {})

    # Compute metrics for each sample
    all_metrics = []
    sample_details = []

    for sample in samples:
        # Handle both formats: input_path or image_path
        img_path = sample.get("input_path") or sample.get("image_path", "")
        sid = Path(img_path).stem
        gt_path = Path(img_path)  # For synthetic, the input is the GT
        rendered_path = results_dir / "rendered" / f"{sid}_rendered.png"

        if not rendered_path.exists():
            continue

        # Compute metrics (use from sample if available)
        if "iou" in sample and sample["iou"] is not None:
            metrics = {
                "iou": sample.get("iou", 0),
                "dice": sample.get("dice", 0),
            }
            # Compute additional metrics
            try:
                gt_u8 = load_mask_u8(gt_path)
                pred_u8 = load_mask_u8(rendered_path)
                gt_b = gt_u8 > 0
                pred_b = pred_u8 > 0
                metrics["boundary_f1"] = boundary_f1(gt_b, pred_b, tol=2)
                metrics["skeleton_f1"] = skeleton_bf1(gt_b, pred_b, tol=2)
                metrics["assd"] = assd(gt_b, pred_b)
                metrics["hd95"] = hd95(gt_b, pred_b)
            except:
                pass
        else:
            metrics = compute_all_metrics(gt_path, rendered_path)

        all_metrics.append(metrics)

        # Determine pattern from path
        pattern = "UNKNOWN"
        if "vertical" in img_path.lower():
            pattern = "VSTRIPE"
        elif "horizontal" in img_path.lower():
            pattern = "HLINE"
        elif "manhattan" in img_path.lower():
            pattern = "MANHATTAN"

        # Create relative paths from report location (results/)
        # Determine relative gt_path based on pattern
        if "vertical" in img_path.lower():
            rel_gt = f"../data/dsl2_sem_v3/eval/vertical_stripe/{sid}.png"
        elif "horizontal" in img_path.lower():
            rel_gt = f"../data/dsl2_sem_v3/eval/horizontal_line/{sid}.png"
        elif "manhattan" in img_path.lower():
            rel_gt = f"../data/dsl2_sem_v3/eval/manhattan/{sid}.png"
        else:
            rel_gt = str(gt_path)  # fallback

        sample_details.append({
            "id": sid,
            "input_path": img_path,
            "gt_path": rel_gt,
            "output_path": f"dsl2_v3_synth_l2/rendered/{sid}_rendered.png",
            "dsl": sample.get("generated_code", ""),
            "metrics": metrics,
            "execution_success": sample.get("success", sample.get("execution_success", False)),
            "pattern": pattern
        })

    # Generate markdown
    lines = []
    lines.append(f"# Synthetic v3 Evaluation Report")
    lines.append(f"")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"")
    lines.append(f"## Summary")
    lines.append(f"")
    lines.append(f"- **Model**: DSL2 v3 (Qwen3-VL-8B)")
    lines.append(f"- **Dataset**: Synthetic v3 Eval")
    lines.append(f"- **Total Samples**: {data.get('num_samples', len(samples))}")
    lines.append(f"- **Execution Rate**: {data.get('exec_rate', 0)*100:.2f}%")
    lines.append(f"- **Samples Analyzed**: {len(sample_details)}")
    lines.append(f"")

    # Aggregate metrics
    if all_metrics:
        lines.append(f"### Aggregate Metrics")
        lines.append(f"")
        lines.append(f"| Metric | Mean | Std |")
        lines.append(f"|--------|------|-----|")

        for metric in ["iou", "dice", "boundary_f1", "skeleton_f1", "assd", "hd95"]:
            vals = [m.get(metric, 0) for m in all_metrics
                    if m.get(metric) is not None and not np.isnan(m.get(metric, 0))]
            if vals:
                mean_val = np.mean(vals)
                std_val = np.std(vals)
                lines.append(f"| {metric.upper()} | {mean_val:.4f} | {std_val:.4f} |")

        lines.append(f"")

    # Metric distribution by execution success
    success_metrics = [m for m, d in zip(all_metrics, sample_details) if d["execution_success"]]
    fail_metrics = [m for m, d in zip(all_metrics, sample_details) if not d["execution_success"]]

    if success_metrics:
        lines.append(f"### Successful Executions ({len(success_metrics)} samples)")
        lines.append(f"")
        lines.append(f"| Metric | Mean |")
        lines.append(f"|--------|------|")
        for metric in ["iou", "dice", "boundary_f1", "skeleton_f1"]:
            vals = [m.get(metric, 0) for m in success_metrics if m.get(metric) is not None]
            if vals:
                lines.append(f"| {metric.upper()} | {np.mean(vals):.4f} |")
        lines.append(f"")

    # Per-sample results (show all or limited)
    display_samples = sample_details if num_display == 0 else sample_details[:num_display]
    lines.append(f"## Per-Sample Results ({len(display_samples)} samples)")
    lines.append(f"")

    for i, detail in enumerate(display_samples):
        lines.append(f"### Sample {i+1}: {detail['id']}")
        lines.append(f"")
        lines.append(f"**Execution**: {'Success' if detail['execution_success'] else 'Failed'}")
        lines.append(f"")

        # Images table
        lines.append(f"| Input/GT | Output |")
        lines.append(f"|----------|--------|")
        lines.append(f"| ![GT]({detail['gt_path']}) | ![Out]({detail['output_path']}) |")
        lines.append(f"")

        # Metrics table
        lines.append(f"**Metrics:**")
        lines.append(f"")
        lines.append(f"| Metric | Value |")
        lines.append(f"|--------|-------|")

        for metric in ["iou", "dice", "boundary_f1", "skeleton_f1", "assd", "hd95"]:
            val = detail['metrics'].get(metric, 0)
            if val is not None and not np.isnan(val):
                lines.append(f"| {metric.upper()} | {val:.4f} |")

        lines.append(f"")

        # DSL code (truncated)
        lines.append(f"<details>")
        lines.append(f"<summary>Generated DSL</summary>")
        lines.append(f"")
        lines.append(f"```")
        dsl = detail['dsl']
        lines.append(dsl[:1000] + ("..." if len(dsl) > 1000 else ""))
        lines.append(f"```")
        lines.append(f"</details>")
        lines.append(f"")
        lines.append(f"---")
        lines.append(f"")

    # Pattern distribution analysis
    pattern_metrics = {"VSTRIPE": [], "HLINE": [], "MANHATTAN": []}
    for detail in sample_details:
        pattern = detail.get("pattern", "UNKNOWN")
        if pattern in pattern_metrics:
            pattern_metrics[pattern].append(detail["metrics"])

    lines.append(f"## Pattern-wise Analysis")
    lines.append(f"")
    lines.append(f"| Pattern | Count | Mean IoU | Mean Dice | Mean BF1 | Mean SkF1 |")
    lines.append(f"|---------|-------|----------|-----------|----------|-----------|")

    for pattern, metrics_list in pattern_metrics.items():
        if metrics_list:
            ious = [m.get("iou", 0) for m in metrics_list if m.get("iou") is not None]
            dices = [m.get("dice", 0) for m in metrics_list if m.get("dice") is not None]
            bf1s = [m.get("boundary_f1", 0) for m in metrics_list if m.get("boundary_f1") is not None]
            sf1s = [m.get("skeleton_f1", 0) for m in metrics_list if m.get("skeleton_f1") is not None]
            lines.append(f"| {pattern} | {len(metrics_list)} | {np.mean(ious):.4f} | {np.mean(dices):.4f} | {np.mean(bf1s) if bf1s else 0:.4f} | {np.mean(sf1s) if sf1s else 0:.4f} |")

    lines.append(f"")

    # Write report
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    print(f"Report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results-dir", type=str, required=True)
    parser.add_argument("--data-dir", type=str, default="data/dsl2_sem_v3/eval")
    parser.add_argument("--output", type=str, required=True)
    parser.add_argument("--num-display", type=int, default=0, help="0 for all samples")

    args = parser.parse_args()

    generate_report(
        Path(args.results_dir),
        Path(args.data_dir),
        Path(args.output),
        args.num_display
    )


if __name__ == "__main__":
    main()
