#!/usr/bin/env python3
"""
NetDSL-L2 vs PixelDSL-L0 (v2 models) Comparison Report Generator

Generates comprehensive structural comparison reports for:
- MIIC real image evaluation (100 samples)
- Synth evaluation (100 samples)

Following the format of dsl2_*_l2l1l0_comparison_structural_20251205_v2.md

Author: Claude Code
Date: 2025-12-09
"""

import json
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
from PIL import Image
from typing import Dict, List, Optional, Tuple
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src import structural_metrics, dsl_stats


def save_dsl_files(results_dir: Path, output_dir: Path) -> Dict[str, str]:
    """
    Extract DSL code from results.json and save as .dsl files.
    Returns mapping from sample_id to relative DSL file path.
    """
    data = load_results_json(results_dir)
    samples = data.get('samples', [])

    dsl_dir = output_dir / "dsl"
    dsl_dir.mkdir(parents=True, exist_ok=True)

    mapping = {}
    for sample in samples:
        sample_id = Path(sample.get('image_path', '')).stem
        dsl_code = sample.get('generated_code', '')

        if dsl_code and sample.get('success', False):
            dsl_path = dsl_dir / f"{sample_id}.dsl"
            dsl_path.write_text(dsl_code, encoding='utf-8')
            # Relative path from results directory
            mapping[sample_id] = str(dsl_path.relative_to(output_dir.parent))

    return mapping


def load_results_json(results_dir: Path) -> Dict:
    """Load results.json from a results directory."""
    results_path = results_dir / "results.json"
    if not results_path.exists():
        raise FileNotFoundError(f"results.json not found in {results_dir}")
    with open(results_path, 'r') as f:
        return json.load(f)


def load_summary_json(results_dir: Path) -> Dict:
    """Load summary.json from a results directory."""
    summary_path = results_dir / "summary.json"
    if summary_path.exists():
        with open(summary_path, 'r') as f:
            return json.load(f)
    return {}


def load_posthoc_summary(posthoc_dir: Path, level: str) -> Dict:
    """Load posthoc summary JSON."""
    summary_path = posthoc_dir / f"posthoc_summary_{level}.json"
    if summary_path.exists():
        with open(summary_path, 'r') as f:
            return json.load(f)
    return {}


def load_posthoc_csv(posthoc_dir: Path, level: str) -> pd.DataFrame:
    """Load posthoc evaluation CSV."""
    csv_path = posthoc_dir / f"posthoc_eval_{level}.csv"
    if csv_path.exists():
        return pd.read_csv(csv_path)
    return pd.DataFrame()


def load_image(path: str, base_dir: Path) -> Optional[np.ndarray]:
    """Load image as uint8 grayscale array."""
    if path is None:
        return None

    if path.startswith('/'):
        full_path = Path(path)
    else:
        full_path = base_dir / path

    if not full_path.exists():
        return None

    try:
        img = Image.open(full_path).convert('L')
        return np.array(img)
    except Exception:
        return None


def compute_structural_for_synth(
    results_dir: Path,
    level: str,
    base_dir: Path
) -> Tuple[pd.DataFrame, Dict]:
    """
    Compute structural metrics for synth samples by comparing rendered to GT.
    """
    data = load_results_json(results_dir)
    samples = data.get('samples', [])

    records = []
    for sample in samples:
        sample_id = Path(sample.get('image_path', '')).stem
        success = sample.get('success', False)

        record = {
            'sample_id': sample_id,
            'success': success,
            'original_iou': sample.get('iou', 0),
            'original_dice': sample.get('dice', 0),
        }

        if not success:
            records.append(record)
            continue

        # Load GT image
        gt_path = sample.get('image_path')
        gt_img = load_image(gt_path, base_dir)

        # Load rendered image
        rendered_name = f"{sample_id}_rendered.png"
        rendered_path = results_dir / "rendered" / rendered_name
        pred_img = load_image(str(rendered_path), base_dir) if rendered_path.exists() else None

        if gt_img is None or pred_img is None:
            records.append(record)
            continue

        # Ensure same size
        if gt_img.shape != pred_img.shape:
            pred_pil = Image.fromarray(pred_img)
            pred_pil = pred_pil.resize((gt_img.shape[1], gt_img.shape[0]), Image.NEAREST)
            pred_img = np.array(pred_pil)

        # Compute structural metrics
        try:
            metrics = structural_metrics.compute_all(gt_img, pred_img)
            for k, v in metrics.items():
                record[k] = v
        except Exception as e:
            record['metrics_error'] = str(e)

        # Compute DSL statistics
        dsl_code = sample.get('generated_code', '')
        if dsl_code:
            try:
                dsl_features = dsl_stats.compute_features(dsl_code)
                for k, v in dsl_features.items():
                    if k != 'template_str':
                        record[f'dsl_{k}'] = v
            except Exception as e:
                record['dsl_error'] = str(e)

        records.append(record)

    df = pd.DataFrame(records)

    # Compute summary
    summary = {}
    summary['n_total'] = len(df)
    summary['n_success'] = int(df['success'].sum())
    summary['exec_rate'] = float(df['success'].mean())

    success_mask = df['success'] == True
    for col in df.select_dtypes(include=[np.number]).columns:
        if col == 'success':
            continue
        vals = df.loc[success_mask, col].dropna()
        if len(vals) > 0:
            summary[f'{col}_mean'] = float(vals.mean())
            summary[f'{col}_std'] = float(vals.std())

    return df, summary


def format_float(v, precision=4):
    """Format float for display."""
    if v is None or (isinstance(v, float) and (np.isnan(v) or np.isinf(v))):
        return '-'
    return f'{v:.{precision}f}'


def get_best(vals: List[float], higher_is_better: bool = True) -> int:
    """Get index of best value (ignoring None/NaN)."""
    valid = [(i, v) for i, v in enumerate(vals) if v is not None and not np.isnan(v)]
    if not valid:
        return -1
    if higher_is_better:
        return max(valid, key=lambda x: x[1])[0]
    else:
        return min(valid, key=lambda x: x[1])[0]


def generate_miic_report(
    l2_summary: Dict,
    l0_summary: Dict,
    l2_df: pd.DataFrame,
    l0_df: pd.DataFrame,
    output_path: Path,
    base_dir: Path
) -> None:
    """Generate MIIC comparison report."""

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    lines = []
    lines.append(f"# NetDSL-L2 vs PixelDSL-L0: MIIC Real Image Structural Comparison (v2 Models)")
    lines.append("")
    lines.append(f"**Generated**: {now}")
    lines.append("**L2 Model**: checkpoints/qwen3_vl_8b_dsl2_v2 (trained on DSL2_dataset_generation_instructions_v2)")
    lines.append("**L0 Model**: checkpoints/qwen3_vl_8b_dsl2_l0_v2")
    lines.append("**Data**: data/miic_iad/preprocessed_thr96_normal")
    lines.append("**Seed**: 42 (for reproducible 100-sample selection)")
    lines.append("")
    lines.append("**Note**: For MIIC evaluation, the input image is used as ground truth.")
    lines.append("IoU/Dice is calculated by comparing rendered output to the input image.")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Summary Statistics
    lines.append("## Summary Statistics")
    lines.append("")

    l2_exec = l2_summary.get('exec_rate', 0) * 100
    l0_exec = l0_summary.get('exec_rate', 0) * 100
    l2_iou = l2_summary.get('original_iou_mean', 0)
    l0_iou = l0_summary.get('original_iou_mean', 0)
    l2_dice = l2_summary.get('original_dice_mean', 0)
    l0_dice = l0_summary.get('original_dice_mean', 0)

    lines.append("| Metric | L2 (NetDSL-L2) | L0 (PixelDSL-L0) | Best |")
    lines.append("|--------|----------------|------------------|------|")

    best_exec = "L2" if l2_exec >= l0_exec else "L0"
    best_iou = "L2" if l2_iou >= l0_iou else "L0"
    best_dice = "L2" if l2_dice >= l0_dice else "L0"

    lines.append(f"| Execution Rate | {l2_exec:.2f}% | {l0_exec:.2f}% | {best_exec} |")
    lines.append(f"| Mean IoU | {format_float(l2_iou)} | {format_float(l0_iou)} | {best_iou} |")
    lines.append(f"| Mean Dice | {format_float(l2_dice)} | {format_float(l0_dice)} | {best_dice} |")
    lines.append(f"| Std IoU | {format_float(l2_summary.get('original_iou_std', 0))} | {format_float(l0_summary.get('original_iou_std', 0))} | - |")
    lines.append(f"| Std Dice | {format_float(l2_summary.get('original_dice_std', 0))} | {format_float(l0_summary.get('original_dice_std', 0))} | - |")
    lines.append(f"| Successful | {l2_summary.get('n_success', 0)}/100 | {l0_summary.get('n_success', 0)}/100 | - |")
    lines.append(f"| Failed | {100-l2_summary.get('n_success', 0)}/100 | {100-l0_summary.get('n_success', 0)}/100 | - |")
    lines.append("")

    # Extended Structural Metrics
    lines.append("### Extended Structural Metrics")
    lines.append("")
    lines.append("| Metric | L2 | L0 | Best |")
    lines.append("|--------|----|----|------|")

    struct_metrics = [
        ('bf1_mean', 'Boundary F1@2px', True),
        ('skel_bf1_mean', 'Skeleton BF1@1px', True),
        ('x_proj_corr_mean', 'X Proj Corr', True),
        ('y_proj_corr_mean', 'Y Proj Corr', True),
        ('assd_mean', 'ASSD', False),
        ('hd95_mean', 'HD95', False),
        ('skel_chamfer_l1_mean', 'Skel Chamfer', False),
        ('width_mean_abs_err_mean', 'Width Error', False),
    ]

    for key, label, higher_better in struct_metrics:
        l2_v = l2_summary.get(key, float('nan'))
        l0_v = l0_summary.get(key, float('nan'))
        best = 'L2' if (higher_better and l2_v >= l0_v) or (not higher_better and l2_v <= l0_v) else 'L0'
        if np.isnan(l2_v) and np.isnan(l0_v):
            best = '-'
        lines.append(f"| {label} | {format_float(l2_v, 3)} | {format_float(l0_v, 3)} | {best} |")
    lines.append("")

    # Topology Metrics
    lines.append("### Topology Metrics (|Δ| lower is better)")
    lines.append("")
    lines.append("| Metric | L2 | L0 | Best |")
    lines.append("|--------|----|----|------|")

    topo_metrics = [
        ('delta_components_mean', 'ΔComponents'),
        ('delta_endpoints_mean', 'ΔEndpoints'),
        ('delta_junctions_mean', 'ΔJunctions'),
        ('delta_euler_mean', 'ΔEuler'),
    ]

    for key, label in topo_metrics:
        l2_v = abs(l2_summary.get(key, 0))
        l0_v = abs(l0_summary.get(key, 0))
        best = 'L2' if l2_v <= l0_v else 'L0'
        lines.append(f"| {label} | {format_float(l2_v, 1)} | {format_float(l0_v, 1)} | {best} |")
    lines.append("")

    # DSL Code Statistics
    lines.append("### DSL Code Statistics")
    lines.append("")
    lines.append("| Metric | L2 | L0 |")
    lines.append("|--------|----|----|")

    dsl_metrics = [
        ('dsl_dsl_lines_mean', 'Lines'),
        ('dsl_dsl_chars_mean', 'Characters'),
        ('dsl_param_tokens_mean', 'Param Tokens'),
        ('dsl_param_unique_mean', 'Unique Params'),
        ('dsl_param_digits_mean', 'Param Digits'),
    ]

    for key, label in dsl_metrics:
        l2_v = l2_summary.get(key, float('nan'))
        l0_v = l0_summary.get(key, float('nan'))
        lines.append(f"| {label} | {format_float(l2_v, 1)} | {format_float(l0_v, 1)} |")
    lines.append("")

    # VIA Metrics
    lines.append("### VIA Detection Metrics")
    lines.append("")
    lines.append("| Metric | L2 | L0 | Best |")
    lines.append("|--------|----|----|------|")

    via_metrics = [
        ('via_f1_mean', 'VIA F1', True),
        ('via_count_abs_err_mean', 'VIA Count Error', False),
        ('via_mean_center_dist_mean', 'VIA Center Dist', False),
    ]

    for key, label, higher_better in via_metrics:
        l2_v = l2_summary.get(key, float('nan'))
        l0_v = l0_summary.get(key, float('nan'))
        if np.isnan(l2_v) or np.isnan(l0_v):
            best = '-'
        else:
            best = 'L2' if (higher_better and l2_v >= l0_v) or (not higher_better and l2_v <= l0_v) else 'L0'
        lines.append(f"| {label} | {format_float(l2_v, 3)} | {format_float(l0_v, 3)} | {best} |")
    lines.append("")

    # Key Findings
    lines.append("## Key Findings")
    lines.append("")
    exec_diff = l2_exec - l0_exec
    iou_diff = l2_iou - l0_iou
    lines.append(f"- **Execution Rate**: L2 achieves {l2_exec:.1f}% vs L0's {l0_exec:.1f}% ({'+' if exec_diff >= 0 else ''}{exec_diff:.1f}pp for L2)")
    lines.append(f"- **Reconstruction (IoU)**: L2 {format_float(l2_iou)} vs L0 {format_float(l0_iou)} ({'L2 better' if l2_iou >= l0_iou else 'L0 better'})")
    lines.append("- **Higher abstraction (L2) = higher execution rate on domain transfer**")
    lines.append("- **L0 (PixelDSL) requires more primitives but may achieve different reconstruction quality**")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Sample Results Table
    lines.append("## Sample Results")
    lines.append("")

    # Merge L2 and L0 DataFrames
    if not l2_df.empty and not l0_df.empty:
        # Create unified sample table
        l2_df = l2_df.set_index('sample_id')
        l0_df = l0_df.set_index('sample_id')

        # Get common samples
        common_samples = sorted(set(l2_df.index) & set(l0_df.index))

        header = "| Sample | Input | L2 Out | L0 Out | L2 DSL | L0 DSL | L2 IoU | L0 IoU | L2 Exec | L0 Exec | L2 BF1 | L0 BF1 | L2 SkelBF1 | L0 SkelBF1 | L2 Lines | L0 Lines |"
        sep = "|--------|-------|--------|--------|--------|--------|--------|--------|---------|---------|--------|--------|------------|------------|----------|----------|"
        lines.append(header)
        lines.append(sep)

        results_base = Path("results")

        for sample_id in common_samples[:100]:  # Limit to 100 samples
            l2_row = l2_df.loc[sample_id]
            l0_row = l0_df.loc[sample_id]

            # Input image path
            input_path = f"../data/miic_iad/preprocessed_thr96_normal/{sample_id}.png"

            # Rendered paths
            l2_rendered = f"netdsl_8b_l2_miic_v2/rendered/{sample_id}_rendered.png"
            l0_rendered = f"netdsl_8b_l0_miic_v2/rendered/{sample_id}_rendered.png"

            # DSL paths
            l2_dsl_path = f"netdsl_8b_l2_miic_v2/dsl/{sample_id}.dsl"
            l0_dsl_path = f"netdsl_8b_l0_miic_v2/dsl/{sample_id}.dsl"

            l2_success = l2_row.get('success', False)
            l0_success = l0_row.get('success', False)

            l2_out = f"![l2]({l2_rendered})" if l2_success else "Failed"
            l0_out = f"![l0]({l0_rendered})" if l0_success else "Failed"

            l2_dsl = f"[l2]({l2_dsl_path})" if l2_success else "Failed"
            l0_dsl = f"[l0]({l0_dsl_path})" if l0_success else "Failed"

            l2_iou_v = format_float(l2_row.get('original_iou', 0), 3) if l2_success else "-"
            l0_iou_v = format_float(l0_row.get('original_iou', 0), 3) if l0_success else "-"

            l2_exec_v = "Yes" if l2_success else "No"
            l0_exec_v = "Yes" if l0_success else "No"

            l2_bf1 = format_float(l2_row.get('bf1', 0), 3) if l2_success else "-"
            l0_bf1 = format_float(l0_row.get('bf1', 0), 3) if l0_success else "-"

            l2_skel = format_float(l2_row.get('skel_bf1', 0), 3) if l2_success else "-"
            l0_skel = format_float(l0_row.get('skel_bf1', 0), 3) if l0_success else "-"

            l2_lines = int(l2_row.get('dsl_dsl_lines', 0)) if l2_success else "-"
            l0_lines = int(l0_row.get('dsl_dsl_lines', 0)) if l0_success else "-"

            row = f"| {sample_id} | ![input]({input_path}) | {l2_out} | {l0_out} | {l2_dsl} | {l0_dsl} | {l2_iou_v} | {l0_iou_v} | {l2_exec_v} | {l0_exec_v} | {l2_bf1} | {l0_bf1} | {l2_skel} | {l0_skel} | {l2_lines} | {l0_lines} |"
            lines.append(row)

    lines.append("")

    # Write to file - MIIC report
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"MIIC report saved to: {output_path}")


def generate_synth_report(
    l2_summary: Dict,
    l0_summary: Dict,
    l2_df: pd.DataFrame,
    l0_df: pd.DataFrame,
    output_path: Path,
    base_dir: Path
) -> None:
    """Generate Synth comparison report."""

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    lines = []
    lines.append(f"# NetDSL-L2 vs PixelDSL-L0: Synthetic Data Structural Comparison (v2 Models)")
    lines.append("")
    lines.append(f"**Generated**: {now}")
    lines.append("**L2 Model**: checkpoints/qwen3_vl_8b_dsl2_v2 (trained on DSL2_dataset_generation_instructions_v2)")
    lines.append("**L0 Model**: checkpoints/qwen3_vl_8b_dsl2_l0_v2")
    lines.append("**Data**: eval split from data/dsl2_sem_v2 (100 samples)")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Summary Statistics
    lines.append("## Summary Statistics")
    lines.append("")

    l2_exec = l2_summary.get('exec_rate', 0) * 100
    l0_exec = l0_summary.get('exec_rate', 0) * 100
    l2_iou = l2_summary.get('original_iou_mean', 0)
    l0_iou = l0_summary.get('original_iou_mean', 0)
    l2_dice = l2_summary.get('original_dice_mean', 0)
    l0_dice = l0_summary.get('original_dice_mean', 0)

    lines.append("| Metric | L2 (NetDSL-L2) | L0 (PixelDSL-L0) | Best |")
    lines.append("|--------|----------------|------------------|------|")

    best_exec = "L2" if l2_exec >= l0_exec else "L0"
    best_iou = "L2" if l2_iou >= l0_iou else "L0"
    best_dice = "L2" if l2_dice >= l0_dice else "L0"

    lines.append(f"| Execution Rate | {l2_exec:.2f}% | {l0_exec:.2f}% | {best_exec} |")
    lines.append(f"| Mean IoU | {format_float(l2_iou)} | {format_float(l0_iou)} | {best_iou} |")
    lines.append(f"| Mean Dice | {format_float(l2_dice)} | {format_float(l0_dice)} | {best_dice} |")
    lines.append(f"| Std IoU | {format_float(l2_summary.get('original_iou_std', 0))} | {format_float(l0_summary.get('original_iou_std', 0))} | - |")
    lines.append(f"| Std Dice | {format_float(l2_summary.get('original_dice_std', 0))} | {format_float(l0_summary.get('original_dice_std', 0))} | - |")
    lines.append(f"| Successful | {l2_summary.get('n_success', 0)}/100 | {l0_summary.get('n_success', 0)}/100 | - |")
    lines.append(f"| Failed | {100-l2_summary.get('n_success', 0)}/100 | {100-l0_summary.get('n_success', 0)}/100 | - |")
    lines.append("")

    # Extended Structural Metrics
    lines.append("### Extended Structural Metrics")
    lines.append("")
    lines.append("| Metric | L2 | L0 | Best |")
    lines.append("|--------|----|----|------|")

    struct_metrics = [
        ('bf1_mean', 'Boundary F1@2px', True),
        ('skel_bf1_mean', 'Skeleton BF1@1px', True),
        ('x_proj_corr_mean', 'X Proj Corr', True),
        ('y_proj_corr_mean', 'Y Proj Corr', True),
        ('assd_mean', 'ASSD', False),
        ('hd95_mean', 'HD95', False),
        ('skel_chamfer_l1_mean', 'Skel Chamfer', False),
        ('width_mean_abs_err_mean', 'Width Error', False),
    ]

    for key, label, higher_better in struct_metrics:
        l2_v = l2_summary.get(key, float('nan'))
        l0_v = l0_summary.get(key, float('nan'))
        if np.isnan(l2_v) and np.isnan(l0_v):
            best = '-'
        else:
            best = 'L2' if (higher_better and l2_v >= l0_v) or (not higher_better and l2_v <= l0_v) else 'L0'
        lines.append(f"| {label} | {format_float(l2_v, 3)} | {format_float(l0_v, 3)} | {best} |")
    lines.append("")

    # Topology Metrics
    lines.append("### Topology Metrics (|Δ| lower is better)")
    lines.append("")
    lines.append("| Metric | L2 | L0 | Best |")
    lines.append("|--------|----|----|------|")

    topo_metrics = [
        ('delta_components_mean', 'ΔComponents'),
        ('delta_endpoints_mean', 'ΔEndpoints'),
        ('delta_junctions_mean', 'ΔJunctions'),
        ('delta_euler_mean', 'ΔEuler'),
    ]

    for key, label in topo_metrics:
        l2_v = abs(l2_summary.get(key, 0))
        l0_v = abs(l0_summary.get(key, 0))
        best = 'L2' if l2_v <= l0_v else 'L0'
        lines.append(f"| {label} | {format_float(l2_v, 1)} | {format_float(l0_v, 1)} | {best} |")
    lines.append("")

    # DSL Code Statistics
    lines.append("### DSL Code Statistics")
    lines.append("")
    lines.append("| Metric | L2 | L0 |")
    lines.append("|--------|----|----|")

    dsl_metrics = [
        ('dsl_dsl_lines_mean', 'Lines'),
        ('dsl_dsl_chars_mean', 'Characters'),
        ('dsl_param_tokens_mean', 'Param Tokens'),
        ('dsl_param_unique_mean', 'Unique Params'),
        ('dsl_param_digits_mean', 'Param Digits'),
    ]

    for key, label in dsl_metrics:
        l2_v = l2_summary.get(key, float('nan'))
        l0_v = l0_summary.get(key, float('nan'))
        lines.append(f"| {label} | {format_float(l2_v, 1)} | {format_float(l0_v, 1)} |")
    lines.append("")

    # Key Findings
    lines.append("## Key Findings")
    lines.append("")
    exec_diff = l2_exec - l0_exec
    iou_diff = l2_iou - l0_iou
    lines.append(f"- **Execution Rate**: L2 achieves {l2_exec:.1f}% vs L0's {l0_exec:.1f}% ({'+' if exec_diff >= 0 else ''}{exec_diff:.1f}pp for L2)")
    lines.append(f"- **Reconstruction (IoU)**: L2 {format_float(l2_iou)} vs L0 {format_float(l0_iou)} ({'L2 better' if l2_iou >= l0_iou else 'L0 better'})")
    lines.append("- **Synthetic data (in-domain)**: Both models trained on this data distribution")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Sample Results Table
    lines.append("## Sample Results")
    lines.append("")

    if not l2_df.empty and not l0_df.empty:
        l2_df = l2_df.set_index('sample_id')
        l0_df = l0_df.set_index('sample_id')

        common_samples = sorted(set(l2_df.index) & set(l0_df.index))

        header = "| Sample | Input | L2 Out | L0 Out | L2 DSL | L0 DSL | L2 IoU | L0 IoU | L2 Exec | L0 Exec | L2 BF1 | L0 BF1 | L2 SkelBF1 | L0 SkelBF1 | L2 Lines | L0 Lines |"
        sep = "|--------|-------|--------|--------|--------|--------|--------|--------|---------|---------|--------|--------|------------|------------|----------|----------|"
        lines.append(header)
        lines.append(sep)

        for sample_id in common_samples[:100]:
            l2_row = l2_df.loc[sample_id]
            l0_row = l0_df.loc[sample_id]

            # Determine pattern type from sample_id
            if 'vertical' in sample_id:
                pattern = 'vertical_stripe'
            elif 'horizontal' in sample_id:
                pattern = 'horizontal_line'
            else:
                pattern = 'manhattan'

            input_path = f"../data/dsl2_sem_v2/eval/{pattern}/{sample_id}.png"

            l2_rendered = f"netdsl_8b_l2_synth_v2/rendered/{sample_id}_rendered.png"
            l0_rendered = f"netdsl_8b_l0_synth_v2/rendered/{sample_id}_rendered.png"

            # DSL paths
            l2_dsl_path = f"netdsl_8b_l2_synth_v2/dsl/{sample_id}.dsl"
            l0_dsl_path = f"netdsl_8b_l0_synth_v2/dsl/{sample_id}.dsl"

            l2_success = l2_row.get('success', False)
            l0_success = l0_row.get('success', False)

            l2_out = f"![l2]({l2_rendered})" if l2_success else "Failed"
            l0_out = f"![l0]({l0_rendered})" if l0_success else "Failed"

            l2_dsl = f"[l2]({l2_dsl_path})" if l2_success else "Failed"
            l0_dsl = f"[l0]({l0_dsl_path})" if l0_success else "Failed"

            l2_iou_v = format_float(l2_row.get('original_iou', 0), 3) if l2_success else "-"
            l0_iou_v = format_float(l0_row.get('original_iou', 0), 3) if l0_success else "-"

            l2_exec_v = "Yes" if l2_success else "No"
            l0_exec_v = "Yes" if l0_success else "No"

            l2_bf1 = format_float(l2_row.get('bf1', 0), 3) if l2_success else "-"
            l0_bf1 = format_float(l0_row.get('bf1', 0), 3) if l0_success else "-"

            l2_skel = format_float(l2_row.get('skel_bf1', 0), 3) if l2_success else "-"
            l0_skel = format_float(l0_row.get('skel_bf1', 0), 3) if l0_success else "-"

            l2_lines = int(l2_row.get('dsl_dsl_lines', 0)) if l2_success else "-"
            l0_lines = int(l0_row.get('dsl_dsl_lines', 0)) if l0_success else "-"

            row = f"| {sample_id} | ![input]({input_path}) | {l2_out} | {l0_out} | {l2_dsl} | {l0_dsl} | {l2_iou_v} | {l0_iou_v} | {l2_exec_v} | {l0_exec_v} | {l2_bf1} | {l0_bf1} | {l2_skel} | {l0_skel} | {l2_lines} | {l0_lines} |"
            lines.append(row)

    lines.append("")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"Synth report saved to: {output_path}")


def main():
    base_dir = Path('/workspace/binary')
    today = datetime.now().strftime('%Y%m%d')

    # Save DSL files for all results
    print("=" * 60)
    print("Saving DSL files from results.json...")
    print("=" * 60)

    l2_miic_dir = base_dir / 'results' / 'netdsl_8b_l2_miic_v2'
    l0_miic_dir = base_dir / 'results' / 'netdsl_8b_l0_miic_v2'
    l2_synth_dir = base_dir / 'results' / 'netdsl_8b_l2_synth_v2'
    l0_synth_dir = base_dir / 'results' / 'netdsl_8b_l0_synth_v2'

    save_dsl_files(l2_miic_dir, l2_miic_dir)
    print(f"  Saved DSL files to {l2_miic_dir}/dsl/")
    save_dsl_files(l0_miic_dir, l0_miic_dir)
    print(f"  Saved DSL files to {l0_miic_dir}/dsl/")
    save_dsl_files(l2_synth_dir, l2_synth_dir)
    print(f"  Saved DSL files to {l2_synth_dir}/dsl/")
    save_dsl_files(l0_synth_dir, l0_synth_dir)
    print(f"  Saved DSL files to {l0_synth_dir}/dsl/")

    # MIIC Evaluation
    print("=" * 60)
    print("Processing MIIC Evaluation")
    print("=" * 60)

    miic_posthoc_dir = base_dir / 'results' / 'posthoc_eval_miic_v2'

    l2_miic_summary = load_posthoc_summary(miic_posthoc_dir, 'l2')
    l0_miic_summary = load_posthoc_summary(miic_posthoc_dir, 'l0')

    l2_miic_df = load_posthoc_csv(miic_posthoc_dir, 'l2')
    l0_miic_df = load_posthoc_csv(miic_posthoc_dir, 'l0')

    miic_output_path = base_dir / 'results' / f'netdsl_miic_l2l0_comparison_structural_{today}.md'

    generate_miic_report(
        l2_miic_summary,
        l0_miic_summary,
        l2_miic_df,
        l0_miic_df,
        miic_output_path,
        base_dir
    )

    # Synth Evaluation
    print("=" * 60)
    print("Processing Synth Evaluation")
    print("=" * 60)

    print("Computing structural metrics for L2 synth...")
    l2_synth_df, l2_synth_summary = compute_structural_for_synth(l2_synth_dir, 'l2', base_dir)

    print("Computing structural metrics for L0 synth...")
    l0_synth_df, l0_synth_summary = compute_structural_for_synth(l0_synth_dir, 'l0', base_dir)

    synth_output_path = base_dir / 'results' / f'netdsl_synth_l2l0_comparison_structural_{today}.md'

    generate_synth_report(
        l2_synth_summary,
        l0_synth_summary,
        l2_synth_df,
        l0_synth_df,
        synth_output_path,
        base_dir
    )

    print("=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == '__main__':
    main()
