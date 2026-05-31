"""
Post-hoc Evaluation Pipeline for DSL2 L2/L1/L0 Models

This script evaluates inference results without re-running model inference.
It reads from results.json files and computes comprehensive metrics including:
- Basic metrics: IoU, Dice
- Structural metrics: Boundary F1, Skeleton F1, ASSD, HD95, etc.
- Topology metrics: ΔComponents, ΔEndpoints, ΔJunctions, ΔEuler
- DSL statistics: lines, tokens, params, template hash

Usage:
    # Evaluate a single results directory
    python -m src.posthoc_eval --results-dir results/dsl2_8b_l2_miic --data-type miic

    # Evaluate multiple directories and generate comparison report
    python -m src.posthoc_eval \
        --l2-results results/dsl2_8b_l2_miic \
        --l1-results results/dsl2_8b_l1_miic \
        --l0-results results/dsl2_8b_l0_miic \
        --data-type miic \
        --output-report results/dsl2_miic_comparison_v2.md

Author: Claude Code
Date: 2025-12-05
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List, Any
import numpy as np
import pandas as pd
from PIL import Image
from tqdm import tqdm

from src import structural_metrics, dsl_stats


def load_results_json(results_dir: str) -> Dict:
    """Load results.json from a results directory."""
    results_path = Path(results_dir) / "results.json"
    if not results_path.exists():
        raise FileNotFoundError(f"results.json not found in {results_dir}")

    with open(results_path, 'r') as f:
        return json.load(f)


def load_image(path: str, base_dir: str = '/workspace/binary') -> Optional[np.ndarray]:
    """Load image as uint8 grayscale array."""
    if path is None:
        return None

    # Handle relative paths
    if path.startswith('../'):
        full_path = Path(base_dir) / path.lstrip('../')
    elif path.startswith('/'):
        full_path = Path(path)
    else:
        full_path = Path(base_dir) / path

    if not full_path.exists():
        return None

    try:
        img = Image.open(full_path).convert('L')
        return np.array(img)
    except Exception:
        return None


def evaluate_single_sample(
    sample: Dict,
    data_type: str,
    base_dir: str = '/workspace/binary'
) -> Dict:
    """
    Evaluate a single sample using structural and DSL metrics.

    Args:
        sample: Sample dict from results.json (with image_path, success, generated_code, rendered_path)
        data_type: 'miic' or 'synth'
        base_dir: Base directory for resolving paths

    Returns:
        Dict with all computed metrics
    """
    result = {
        'sample_id': Path(sample.get('image_path', '')).stem,
        'success': sample.get('success', False),
        'original_iou': sample.get('iou'),
        'original_dice': sample.get('dice'),
    }

    if not result['success']:
        return result

    # Load GT image (input image for MIIC, same image for synth)
    gt_path = sample.get('image_path')
    gt_img = load_image(gt_path, base_dir)

    # Load rendered image
    rendered_path = sample.get('rendered_path')
    if rendered_path:
        # Handle relative path from results directory
        if not rendered_path.startswith('/'):
            # rendered_path is relative to the results directory
            rendered_path = str(Path(base_dir) / rendered_path)
    pred_img = load_image(rendered_path, base_dir) if rendered_path else None

    if gt_img is None or pred_img is None:
        return result

    # Ensure same size
    if gt_img.shape != pred_img.shape:
        pred_pil = Image.fromarray(pred_img)
        pred_pil = pred_pil.resize((gt_img.shape[1], gt_img.shape[0]), Image.NEAREST)
        pred_img = np.array(pred_pil)

    # Compute structural metrics
    try:
        metrics = structural_metrics.compute_all(gt_img, pred_img)
        for k, v in metrics.items():
            result[k] = v
    except Exception as e:
        result['metrics_error'] = str(e)

    # Compute DSL statistics
    dsl_code = sample.get('generated_code', '')
    if dsl_code:
        try:
            dsl_features = dsl_stats.compute_features(dsl_code)
            for k, v in dsl_features.items():
                if k != 'template_str':  # Skip long template string
                    result[f'dsl_{k}'] = v
        except Exception as e:
            result['dsl_error'] = str(e)

    return result


def evaluate_results_dir(
    results_dir: str,
    data_type: str,
    base_dir: str = '/workspace/binary'
) -> pd.DataFrame:
    """
    Evaluate all samples in a results directory.

    Args:
        results_dir: Path to results directory with results.json
        data_type: 'miic' or 'synth'
        base_dir: Base directory for resolving paths

    Returns:
        DataFrame with all sample evaluations
    """
    data = load_results_json(results_dir)
    samples = data.get('samples', [])

    print(f"Evaluating {len(samples)} samples from {results_dir}...")

    evaluated = []
    for sample in tqdm(samples, desc="Evaluating"):
        result = evaluate_single_sample(sample, data_type, base_dir)
        evaluated.append(result)

    return pd.DataFrame(evaluated)


def compute_summary_stats(df: pd.DataFrame) -> Dict:
    """Compute summary statistics from evaluation DataFrame."""
    summary = {}

    # Success rate
    if 'success' in df.columns:
        summary['n_total'] = len(df)
        summary['n_success'] = int(df['success'].sum())
        summary['exec_rate'] = float(df['success'].mean())

    # Compute mean/std for numeric columns
    success_mask = df['success'] == True if 'success' in df.columns else pd.Series([True] * len(df))

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if col == 'success':
            continue
        vals = df.loc[success_mask, col].dropna()
        if len(vals) > 0:
            summary[f'{col}_mean'] = float(vals.mean())
            summary[f'{col}_std'] = float(vals.std())

    return summary


def format_value(v, precision: int = 3) -> str:
    """Format a value for display."""
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return '-'
    if isinstance(v, bool):
        return 'Yes' if v else 'No'
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        if abs(v) < 0.001 and v != 0:
            return f'{v:.2e}'
        return f'{v:.{precision}f}'
    return str(v)


def generate_comparison_report(
    l2_df: Optional[pd.DataFrame],
    l1_df: Optional[pd.DataFrame],
    l0_df: Optional[pd.DataFrame],
    l2_summary: Optional[Dict],
    l1_summary: Optional[Dict],
    l0_summary: Optional[Dict],
    data_type: str,
    output_path: str,
    metadata: Dict = None
):
    """Generate a comprehensive comparison report in Markdown format."""

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    report = []

    # Header
    data_label = "MIIC Real Image" if data_type == "miic" else "Synthetic"
    report.append(f"# DSL2 L2/L1/L0: {data_label} Comprehensive Evaluation Report")
    report.append("")
    report.append(f"**Generated**: {now}")
    if metadata:
        if metadata.get('l2_results'):
            report.append(f"**L2 Results**: {metadata['l2_results']}")
        if metadata.get('l1_results'):
            report.append(f"**L1 Results**: {metadata['l1_results']}")
        if metadata.get('l0_results'):
            report.append(f"**L0 Results**: {metadata['l0_results']}")
    report.append("")
    report.append("---")
    report.append("")

    # Summary Statistics
    report.append("## Summary Statistics")
    report.append("")
    report.append("| Metric | L2 | L1 | L0 | Best |")
    report.append("|--------|----|----|----|----|")

    def get_summary_val(summary, key):
        return summary.get(key) if summary else None

    def best_level(vals, higher_is_better=True):
        valid = {k: v for k, v in vals.items() if v is not None and not np.isnan(v)}
        if not valid:
            return '-'
        if higher_is_better:
            return max(valid.keys(), key=lambda k: valid[k]).upper()
        else:
            return min(valid.keys(), key=lambda k: valid[k]).upper()

    # Execution Rate
    vals = {'l2': get_summary_val(l2_summary, 'exec_rate'),
            'l1': get_summary_val(l1_summary, 'exec_rate'),
            'l0': get_summary_val(l0_summary, 'exec_rate')}
    report.append(f"| Execution Rate | {format_value(vals['l2']*100 if vals['l2'] else None, 1)}% | {format_value(vals['l1']*100 if vals['l1'] else None, 1)}% | {format_value(vals['l0']*100 if vals['l0'] else None, 1)}% | {best_level(vals, True)} |")

    # IoU
    vals = {'l2': get_summary_val(l2_summary, 'iou_mean'),
            'l1': get_summary_val(l1_summary, 'iou_mean'),
            'l0': get_summary_val(l0_summary, 'iou_mean')}
    report.append(f"| Mean IoU | {format_value(vals['l2'])} | {format_value(vals['l1'])} | {format_value(vals['l0'])} | {best_level(vals, True)} |")

    # Dice
    vals = {'l2': get_summary_val(l2_summary, 'dice_mean'),
            'l1': get_summary_val(l1_summary, 'dice_mean'),
            'l0': get_summary_val(l0_summary, 'dice_mean')}
    report.append(f"| Mean Dice | {format_value(vals['l2'])} | {format_value(vals['l1'])} | {format_value(vals['l0'])} | {best_level(vals, True)} |")

    report.append("")

    # Extended Structural Metrics
    report.append("### Extended Structural Metrics")
    report.append("")
    report.append("| Metric | L2 | L1 | L0 | Best |")
    report.append("|--------|----|----|----|----|")

    extended_metrics = [
        ('bf1_mean', 'Boundary F1@2px', True),
        ('skel_bf1_mean', 'Skeleton BF1@1px', True),
        ('x_proj_corr_mean', 'X Proj Corr', True),
        ('y_proj_corr_mean', 'Y Proj Corr', True),
        ('assd_mean', 'ASSD', False),
        ('hd95_mean', 'HD95', False),
        ('skel_chamfer_l1_mean', 'Skel Chamfer', False),
        ('width_mean_abs_err_mean', 'Width Error', False),
    ]

    for metric, label, higher_is_better in extended_metrics:
        vals = {
            'l2': get_summary_val(l2_summary, metric),
            'l1': get_summary_val(l1_summary, metric),
            'l0': get_summary_val(l0_summary, metric)
        }
        best = best_level(vals, higher_is_better)
        report.append(f"| {label} | {format_value(vals['l2'])} | {format_value(vals['l1'])} | {format_value(vals['l0'])} | {best} |")

    report.append("")

    # Topology Metrics
    report.append("### Topology Metrics (|Δ| lower is better)")
    report.append("")
    report.append("| Metric | L2 | L1 | L0 | Best |")
    report.append("|--------|----|----|----|----|")

    topo_metrics = [
        ('delta_components', 'ΔComponents'),
        ('delta_endpoints', 'ΔEndpoints'),
        ('delta_junctions', 'ΔJunctions'),
        ('delta_euler', 'ΔEuler'),
    ]

    # Compute mean of absolute values from DataFrames
    for metric_base, label in topo_metrics:
        vals = {}
        for level, df in [('l2', l2_df), ('l1', l1_df), ('l0', l0_df)]:
            if df is not None and metric_base in df.columns:
                success_mask = df['success'] == True if 'success' in df.columns else pd.Series([True] * len(df))
                col_vals = df.loc[success_mask, metric_base].dropna()
                if len(col_vals) > 0:
                    vals[level] = float(col_vals.abs().mean())

        best = best_level(vals, higher_is_better=False)
        report.append(f"| {label} | {format_value(vals.get('l2'), 1)} | {format_value(vals.get('l1'), 1)} | {format_value(vals.get('l0'), 1)} | {best} |")

    report.append("")

    # DSL Code Statistics
    report.append("### DSL Code Statistics")
    report.append("")
    report.append("| Metric | L2 | L1 | L0 |")
    report.append("|--------|----|----|-----|")

    dsl_metrics = [
        ('dsl_dsl_lines_mean', 'Lines'),
        ('dsl_dsl_chars_mean', 'Characters'),
        ('dsl_param_tokens_mean', 'Param Tokens'),
        ('dsl_param_unique_mean', 'Unique Params'),
    ]

    for metric, label in dsl_metrics:
        row = f"| {label} |"
        for summary in [l2_summary, l1_summary, l0_summary]:
            v = get_summary_val(summary, metric)
            row += f" {format_value(v, 1)} |"
        report.append(row)

    report.append("")
    report.append("---")
    report.append("")

    # Sample Results Table
    report.append("## Sample Results")
    report.append("")

    # Build unified sample table
    # Get all sample IDs (assuming same samples across levels)
    all_sample_ids = set()
    for df in [l2_df, l1_df, l0_df]:
        if df is not None and 'sample_id' in df.columns:
            all_sample_ids.update(df['sample_id'].tolist())

    if all_sample_ids:
        header = "| Sample | L2 Success | L1 Success | L0 Success | L2 IoU | L1 IoU | L0 IoU | L2 BF1 | L1 BF1 | L0 BF1 |"
        separator = "|--------|------------|------------|------------|--------|--------|--------|--------|--------|--------|"
        report.append(header)
        report.append(separator)

        for sample_id in sorted(all_sample_ids):
            def get_val(df, col):
                if df is None or col not in df.columns:
                    return None
                row = df[df['sample_id'] == sample_id]
                if len(row) == 0:
                    return None
                return row[col].iloc[0]

            l2_success = get_val(l2_df, 'success')
            l1_success = get_val(l1_df, 'success')
            l0_success = get_val(l0_df, 'success')

            l2_iou = get_val(l2_df, 'iou') if l2_success else None
            l1_iou = get_val(l1_df, 'iou') if l1_success else None
            l0_iou = get_val(l0_df, 'iou') if l0_success else None

            l2_bf1 = get_val(l2_df, 'bf1') if l2_success else None
            l1_bf1 = get_val(l1_df, 'bf1') if l1_success else None
            l0_bf1 = get_val(l0_df, 'bf1') if l0_success else None

            row = f"| {sample_id} | {'✓' if l2_success else '✗'} | {'✓' if l1_success else '✗'} | {'✓' if l0_success else '✗'} | {format_value(l2_iou)} | {format_value(l1_iou)} | {format_value(l0_iou)} | {format_value(l2_bf1)} | {format_value(l1_bf1)} | {format_value(l0_bf1)} |"
            report.append(row)

    report.append("")
    report.append("---")
    report.append("")
    report.append("*Generated by posthoc_eval.py*")

    # Write report
    with open(output_path, 'w') as f:
        f.write('\n'.join(report))

    print(f"Report saved to: {output_path}")


def save_evaluation_results(
    df: pd.DataFrame,
    summary: Dict,
    output_dir: str,
    suffix: str = ""
):
    """Save evaluation results to JSON and CSV files."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Save detailed CSV
    csv_path = output_path / f"posthoc_eval{suffix}.csv"
    df.to_csv(csv_path, index=False)
    print(f"CSV saved to: {csv_path}")

    # Save summary JSON
    summary_path = output_path / f"posthoc_summary{suffix}.json"
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"Summary saved to: {summary_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Post-hoc evaluation of DSL2 inference results"
    )

    # Single directory evaluation
    parser.add_argument(
        "--results-dir",
        type=str,
        help="Path to single results directory with results.json"
    )

    # Multi-level comparison
    parser.add_argument(
        "--l2-results",
        type=str,
        help="Path to L2 results directory"
    )
    parser.add_argument(
        "--l1-results",
        type=str,
        help="Path to L1 results directory"
    )
    parser.add_argument(
        "--l0-results",
        type=str,
        help="Path to L0 results directory"
    )

    # Common options
    parser.add_argument(
        "--data-type",
        type=str,
        required=True,
        choices=["miic", "synth"],
        help="Data type: miic (real images) or synth (synthetic)"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="results/posthoc_eval",
        help="Output directory for evaluation results"
    )
    parser.add_argument(
        "--output-report",
        type=str,
        help="Path to output comparison report (markdown)"
    )
    parser.add_argument(
        "--base-dir",
        type=str,
        default="/workspace/binary",
        help="Base directory for resolving paths"
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.results_dir and not (args.l2_results or args.l1_results or args.l0_results):
        parser.error("Either --results-dir or at least one of --l2-results/--l1-results/--l0-results required")

    print("=" * 60)
    print("Post-hoc DSL2 Evaluation")
    print("=" * 60)
    print(f"Data type: {args.data_type}")
    print()

    if args.results_dir:
        # Single directory evaluation
        print(f"Evaluating: {args.results_dir}")
        df = evaluate_results_dir(args.results_dir, args.data_type, args.base_dir)
        summary = compute_summary_stats(df)
        save_evaluation_results(df, summary, args.output_dir)

        print()
        print("Summary:")
        print(f"  Total: {summary.get('n_total', 0)}")
        print(f"  Success: {summary.get('n_success', 0)}")
        print(f"  Exec Rate: {summary.get('exec_rate', 0):.2%}")
        if 'iou_mean' in summary:
            print(f"  Mean IoU: {summary['iou_mean']:.4f}")
        if 'bf1_mean' in summary:
            print(f"  Mean BF1: {summary['bf1_mean']:.4f}")

    else:
        # Multi-level comparison
        l2_df, l1_df, l0_df = None, None, None
        l2_summary, l1_summary, l0_summary = None, None, None

        if args.l2_results:
            print(f"Evaluating L2: {args.l2_results}")
            l2_df = evaluate_results_dir(args.l2_results, args.data_type, args.base_dir)
            l2_summary = compute_summary_stats(l2_df)
            save_evaluation_results(l2_df, l2_summary, args.output_dir, "_l2")

        if args.l1_results:
            print(f"Evaluating L1: {args.l1_results}")
            l1_df = evaluate_results_dir(args.l1_results, args.data_type, args.base_dir)
            l1_summary = compute_summary_stats(l1_df)
            save_evaluation_results(l1_df, l1_summary, args.output_dir, "_l1")

        if args.l0_results:
            print(f"Evaluating L0: {args.l0_results}")
            l0_df = evaluate_results_dir(args.l0_results, args.data_type, args.base_dir)
            l0_summary = compute_summary_stats(l0_df)
            save_evaluation_results(l0_df, l0_summary, args.output_dir, "_l0")

        # Generate comparison report
        if args.output_report:
            metadata = {
                'l2_results': args.l2_results,
                'l1_results': args.l1_results,
                'l0_results': args.l0_results,
            }
            generate_comparison_report(
                l2_df, l1_df, l0_df,
                l2_summary, l1_summary, l0_summary,
                args.data_type,
                args.output_report,
                metadata
            )

    print()
    print("=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()
