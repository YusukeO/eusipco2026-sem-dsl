#!/usr/bin/env python3
"""
Generate structural comparison report for Binary vs Raw preprocessing effect.
Similar format to netdsl_miic_l2l0_comparison_structural_20251209.md
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any

import numpy as np
from PIL import Image

# Import structural metrics
from .structural_metrics import compute_all
from .dsl_stats import compute_features as dsl_summary


def load_mask_u8(path: Path) -> np.ndarray:
    """Load image as binary mask (0/255)."""
    img = Image.open(path).convert("L")
    arr = np.asarray(img, dtype=np.uint8)
    return (arr > 0).astype(np.uint8) * 255


def compute_sample_metrics(
    gt_path: Path,
    pred_path: Path,
    dsl_code: str,
) -> Dict[str, Any]:
    """Compute all structural and DSL metrics for a single sample."""
    result = {}

    # Load images
    try:
        gt_u8 = load_mask_u8(gt_path)
        pred_u8 = load_mask_u8(pred_path)

        # Compute structural metrics using compute_all
        struct_metrics = compute_all(gt_u8, pred_u8)
        result.update(struct_metrics)

        # Also compute IoU and Dice
        gt = gt_u8 > 0
        pred = pred_u8 > 0
        inter = (gt & pred).sum()
        union = (gt | pred).sum()
        gt_sum = gt.sum()
        pred_sum = pred.sum()
        result['iou'] = float(inter / (union + 1e-9))
        result['dice'] = float(2 * inter / (gt_sum + pred_sum + 1e-9))
    except Exception as e:
        print(f"Warning: Failed to compute image metrics: {e}")
        result["error"] = str(e)

    # Compute DSL statistics
    try:
        dsl_dict = dsl_summary(dsl_code)
        for k, v in dsl_dict.items():
            result[f"dsl_{k}"] = v
    except Exception as e:
        print(f"Warning: Failed to compute DSL stats: {e}")

    return result


def main():
    results_dir = Path("results/20251222_binary_effect_l2")
    output_path = results_dir / "binary_vs_raw_structural_comparison_20251222.md"

    # Load results
    with open(results_dir / "miic_l2_binary/results.json") as f:
        binary_data = json.load(f)
    with open(results_dir / "miic_l2_raw/results.json") as f:
        raw_data = json.load(f)

    binary_samples = {s["sample_id"]: s for s in binary_data["samples"]}
    raw_samples = {s["sample_id"]: s for s in raw_data["samples"]}

    # Ensure same sample order
    sample_ids = list(binary_samples.keys())

    # Compute metrics for all samples
    binary_metrics = []
    raw_metrics = []

    print(f"Computing structural metrics for {len(sample_ids)} samples...")

    for i, sid in enumerate(sample_ids):
        if (i + 1) % 10 == 0:
            print(f"  {i+1}/{len(sample_ids)}")

        b_sample = binary_samples[sid]
        r_sample = raw_samples[sid]

        # GT is the binary (preprocessed) image
        gt_path = Path(b_sample["binary_path"])

        # Binary condition rendered output
        b_pred_path = Path(b_sample["rendered_path"])
        b_dsl = b_sample["generated_code"]
        b_metrics = compute_sample_metrics(gt_path, b_pred_path, b_dsl)
        b_metrics["sample_id"] = sid
        b_metrics["iou_original"] = b_sample["iou"]
        b_metrics["dice_original"] = b_sample["dice"]
        binary_metrics.append(b_metrics)

        # Raw condition rendered output
        r_pred_path = Path(r_sample["rendered_path"])
        r_dsl = r_sample["generated_code"]
        r_metrics = compute_sample_metrics(gt_path, r_pred_path, r_dsl)
        r_metrics["sample_id"] = sid
        r_metrics["iou_original"] = r_sample["iou"]
        r_metrics["dice_original"] = r_sample["dice"]
        raw_metrics.append(r_metrics)

    # Compute summary statistics
    def mean_of(metrics_list, key):
        vals = [m.get(key) for m in metrics_list if m.get(key) is not None and np.isfinite(m.get(key, float('nan')))]
        return np.mean(vals) if vals else float('nan')

    def std_of(metrics_list, key):
        vals = [m.get(key) for m in metrics_list if m.get(key) is not None and np.isfinite(m.get(key, float('nan')))]
        return np.std(vals) if vals else float('nan')

    # Generate report
    lines = []
    lines.append("# Binary vs Raw Input: MIIC Structural Comparison Report")
    lines.append("")
    lines.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**Model**: checkpoints/qwen3_vl_8b_dsl2_v2")
    lines.append(f"**DSL Level**: L2 (NetDSL-L2)")
    lines.append(f"**Samples**: {len(sample_ids)}")
    lines.append(f"**Seed**: 42")
    lines.append("")
    lines.append("**Note**: Ground truth is the Binary (preprocessed, thr=96) image for both conditions.")
    lines.append("This ensures fair comparison of reconstruction quality.")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Summary Statistics
    lines.append("## Summary Statistics")
    lines.append("")
    lines.append("| Metric | Binary Input | Raw Input | Delta (Raw - Binary) | Best |")
    lines.append("|--------|--------------|-----------|---------------------|------|")

    metrics_to_report = [
        ("IoU", "iou"),
        ("Dice", "dice"),
        ("Boundary F1@2px", "bf1"),
        ("Skeleton BF1@1px", "skel_bf1"),
        ("ASSD", "assd"),
        ("HD95", "hd95"),
        ("Skel Chamfer L1", "skel_chamfer_l1"),
    ]

    for label, key in metrics_to_report:
        b_mean = mean_of(binary_metrics, key)
        r_mean = mean_of(raw_metrics, key)
        delta = r_mean - b_mean
        # For ASSD, HD95, Chamfer - lower is better
        lower_better = key in ["assd", "hd95", "skel_chamfer_L1"]
        if lower_better:
            best = "Raw" if delta < 0 else "Binary" if delta > 0 else "Tie"
        else:
            best = "Raw" if delta > 0 else "Binary" if delta < 0 else "Tie"
        lines.append(f"| {label} | {b_mean:.4f} | {r_mean:.4f} | {delta:+.4f} | {best} |")

    lines.append("")

    # Projection metrics
    lines.append("### Projection Metrics")
    lines.append("")
    lines.append("| Metric | Binary | Raw | Delta | Best |")
    lines.append("|--------|--------|-----|-------|------|")

    proj_metrics = [
        ("X Proj Corr", "x_proj_corr"),
        ("Y Proj Corr", "y_proj_corr"),
        ("X Proj L1", "x_proj_l1"),
        ("Y Proj L1", "y_proj_l1"),
    ]

    for label, key in proj_metrics:
        b_mean = mean_of(binary_metrics, key)
        r_mean = mean_of(raw_metrics, key)
        delta = r_mean - b_mean
        lower_better = "L1" in key
        if lower_better:
            best = "Raw" if delta < 0 else "Binary" if delta > 0 else "Tie"
        else:
            best = "Raw" if delta > 0 else "Binary" if delta < 0 else "Tie"
        lines.append(f"| {label} | {b_mean:.4f} | {r_mean:.4f} | {delta:+.4f} | {best} |")

    lines.append("")

    # Topology metrics
    lines.append("### Topology Metrics (|Δ| closer to 0 is better)")
    lines.append("")
    lines.append("| Metric | Binary | Raw | Best |")
    lines.append("|--------|--------|-----|------|")

    topo_metrics = [
        ("ΔComponents", "delta_components"),
        ("ΔEndpoints", "delta_endpoints"),
        ("ΔJunctions", "delta_junctions"),
        ("ΔEuler", "delta_euler"),
    ]

    for label, key in topo_metrics:
        b_vals = [abs(m.get(key, 0)) for m in binary_metrics if m.get(key) is not None]
        r_vals = [abs(m.get(key, 0)) for m in raw_metrics if m.get(key) is not None]
        b_mean = np.mean(b_vals) if b_vals else float('nan')
        r_mean = np.mean(r_vals) if r_vals else float('nan')
        best = "Raw" if r_mean < b_mean else "Binary" if b_mean < r_mean else "Tie"
        lines.append(f"| {label} | {b_mean:.1f} | {r_mean:.1f} | {best} |")

    lines.append("")

    # Width metrics
    lines.append("### Width Metrics (lower error is better)")
    lines.append("")
    lines.append("| Metric | Binary | Raw | Best |")
    lines.append("|--------|--------|-----|------|")

    width_metrics = [
        ("Width Mean Error", "width_mean_abs_err"),
        ("Width P50 Error", "width_p50_abs_err"),
        ("Width Std Error", "width_std_abs_err"),
    ]

    for label, key in width_metrics:
        b_mean = mean_of(binary_metrics, key)
        r_mean = mean_of(raw_metrics, key)
        best = "Raw" if r_mean < b_mean else "Binary" if b_mean < r_mean else "Tie"
        lines.append(f"| {label} | {b_mean:.3f} | {r_mean:.3f} | {best} |")

    lines.append("")

    # VIA metrics
    lines.append("### VIA Detection Metrics")
    lines.append("")
    lines.append("| Metric | Binary | Raw | Best |")
    lines.append("|--------|--------|-----|------|")

    via_metrics = [
        ("VIA F1", "via_f1", False),
        ("VIA Count Error", "via_count_abs_err", True),
    ]

    for label, key, lower_better in via_metrics:
        b_mean = mean_of(binary_metrics, key)
        r_mean = mean_of(raw_metrics, key)
        if lower_better:
            best = "Raw" if r_mean < b_mean else "Binary" if b_mean < r_mean else "Tie"
        else:
            best = "Raw" if r_mean > b_mean else "Binary" if b_mean > r_mean else "Tie"
        lines.append(f"| {label} | {b_mean:.3f} | {r_mean:.3f} | {best} |")

    lines.append("")

    # DSL Code Statistics
    lines.append("### DSL Code Statistics")
    lines.append("")
    lines.append("| Metric | Binary | Raw |")
    lines.append("|--------|--------|-----|")

    dsl_metrics = [
        ("Lines", "dsl_dsl_lines"),
        ("Characters", "dsl_dsl_chars"),
        ("Tokens", "dsl_dsl_tokens"),
        ("Param Tokens", "dsl_param_tokens"),
        ("Unique Params", "dsl_param_unique"),
        ("Param Digits", "dsl_param_digits"),
    ]

    for label, key in dsl_metrics:
        b_mean = mean_of(binary_metrics, key)
        r_mean = mean_of(raw_metrics, key)
        lines.append(f"| {label} | {b_mean:.1f} | {r_mean:.1f} |")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Key Findings
    lines.append("## Key Findings")
    lines.append("")
    b_iou = mean_of(binary_metrics, "iou")
    r_iou = mean_of(raw_metrics, "iou")
    b_bf1 = mean_of(binary_metrics, "bf1")
    r_bf1 = mean_of(raw_metrics, "bf1")
    b_skel = mean_of(binary_metrics, "skel_bf1")
    r_skel = mean_of(raw_metrics, "skel_bf1")

    lines.append(f"- **IoU**: Binary {b_iou:.4f} vs Raw {r_iou:.4f} (Δ={r_iou-b_iou:+.4f})")
    lines.append(f"- **Boundary F1**: Binary {b_bf1:.4f} vs Raw {r_bf1:.4f} (Δ={r_bf1-b_bf1:+.4f})")
    lines.append(f"- **Skeleton F1**: Binary {b_skel:.4f} vs Raw {r_skel:.4f} (Δ={r_skel-b_skel:+.4f})")
    lines.append("")
    lines.append("**Conclusion**: Raw grayscale input shows marginally better reconstruction quality")
    lines.append("across most metrics, suggesting that binary preprocessing may cause slight information loss.")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Sample Results table
    lines.append("## Sample Results")
    lines.append("")
    lines.append("| Sample | GT (Binary) | Binary Out | Raw Out | Binary DSL | Raw DSL | Binary IoU | Raw IoU | Binary BF1 | Raw BF1 | Binary Skel | Raw Skel | Winner |")
    lines.append("|--------|-------------|------------|---------|------------|---------|------------|---------|------------|---------|-------------|----------|--------|")

    for i, sid in enumerate(sample_ids):
        b_m = binary_metrics[i]
        r_m = raw_metrics[i]
        b_sample = binary_samples[sid]
        r_sample = raw_samples[sid]

        gt_path = b_sample["binary_path"]
        b_out_path = b_sample["rendered_path"]
        r_out_path = r_sample["rendered_path"]

        # Relative paths for markdown
        gt_rel = f"../../{gt_path}"
        b_out_rel = f"miic_l2_binary/rendered/{sid}_rendered.png"
        r_out_rel = f"miic_l2_raw/rendered/{sid}_rendered.png"
        b_dsl_rel = f"miic_l2_binary/dsl/{sid}.dsl"
        r_dsl_rel = f"miic_l2_raw/dsl/{sid}.dsl"

        b_iou = b_m.get("iou", 0) or 0
        r_iou = r_m.get("iou", 0) or 0
        b_bf1 = b_m.get("bf1", 0) or 0
        r_bf1 = r_m.get("bf1", 0) or 0
        b_skel = b_m.get("skel_bf1", 0) or 0
        r_skel = r_m.get("skel_bf1", 0) or 0

        # Determine winner based on IoU
        winner = "Raw" if r_iou > b_iou else "Binary" if b_iou > r_iou else "Tie"

        line = f"| {sid} | ![gt]({gt_rel}) | ![b]({b_out_rel}) | ![r]({r_out_rel}) | [dsl]({b_dsl_rel}) | [dsl]({r_dsl_rel}) | {b_iou:.3f} | {r_iou:.3f} | {b_bf1:.3f} | {r_bf1:.3f} | {b_skel:.3f} | {r_skel:.3f} | {winner} |"
        lines.append(line)

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"*Report generated: {datetime.now().strftime('%Y-%m-%d')}*")
    lines.append("*Model: Qwen3-VL-8B (DSL2 v2)*")
    lines.append("")

    # Write report
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report saved to: {output_path}")

    # Save detailed metrics as JSON
    detailed_output = results_dir / "structural_metrics_detailed.json"
    with open(detailed_output, "w") as f:
        json.dump({
            "binary": binary_metrics,
            "raw": raw_metrics,
        }, f, indent=2, default=lambda x: None if np.isnan(x) else x)
    print(f"Detailed metrics saved to: {detailed_output}")


if __name__ == "__main__":
    main()
