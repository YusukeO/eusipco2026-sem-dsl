"""
Post-hoc structural evaluation from existing comparison markdown.
Generates v2 reports with extended metrics while preserving original structure.

Usage:
    python -m src.posthoc_structural_eval_from_comparison_md \
        --miic-md results/dsl2_miic_l2l1l0_comparison_20251203.md \
        --synth-md results/dsl2_synth_l2l1l0_comparison_20251203.md \
        --out-dir results
"""

import argparse
import json
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd
from PIL import Image

from src import structural_metrics, dsl_stats


def parse_original_md(md_content: str) -> dict:
    """
    Parse the original markdown file completely.
    Returns dict with header, summary, key_findings, and sample_rows.
    """
    lines = md_content.split('\n')

    result = {
        'header_lines': [],
        'summary_section': [],
        'domain_transfer_section': [],
        'key_findings_section': [],
        'sample_header': None,
        'sample_separator': None,
        'sample_rows': [],
    }

    current_section = 'header'
    in_sample_table = False
    sample_header_found = False

    for i, line in enumerate(lines):
        # Detect sections
        if line.startswith('## Summary Statistics'):
            current_section = 'summary'
            result['summary_section'].append(line)
            continue
        elif line.startswith('## Domain Transfer'):
            current_section = 'domain_transfer'
            result['domain_transfer_section'].append(line)
            continue
        elif line.startswith('## Key Findings'):
            current_section = 'key_findings'
            result['key_findings_section'].append(line)
            continue
        elif line.startswith('## Sample Results'):
            current_section = 'samples'
            in_sample_table = False
            sample_header_found = False
            continue

        # Add lines to appropriate section
        if current_section == 'header':
            result['header_lines'].append(line)
        elif current_section == 'summary':
            if line.startswith('## '):
                current_section = 'other'
            else:
                result['summary_section'].append(line)
        elif current_section == 'domain_transfer':
            if line.startswith('## '):
                current_section = 'other'
            else:
                result['domain_transfer_section'].append(line)
        elif current_section == 'key_findings':
            if line.startswith('## '):
                current_section = 'other'
            else:
                result['key_findings_section'].append(line)
        elif current_section == 'samples':
            if line.startswith('## '):
                break

            # Parse sample table
            if '| Sample |' in line or '|Sample|' in line:
                result['sample_header'] = line
                sample_header_found = True
                continue

            if sample_header_found and line.strip().startswith('|---'):
                result['sample_separator'] = line
                in_sample_table = True
                continue

            if in_sample_table and line.strip().startswith('|'):
                result['sample_rows'].append(line)

    return result


def parse_sample_row(row: str, data_type: str = 'synth') -> dict:
    """Parse a single sample row from the markdown table."""
    cols = [c.strip() for c in row.split('|')[1:-1]]

    sample = {
        'raw_row': row,
        'cols': cols,
        'sample_id': cols[0] if cols else '',
        'data_type': data_type,
    }

    # Parse image links
    def extract_path(cell):
        if 'Failed' in cell:
            return None
        m = re.search(r'\!\[.*?\]\((.*?)\)', cell)
        if m:
            return m.group(1)
        return None

    if len(cols) >= 5:
        sample['input_path'] = extract_path(cols[1])
        sample['l2_path'] = extract_path(cols[2])
        sample['l1_path'] = extract_path(cols[3])
        sample['l0_path'] = extract_path(cols[4])

    return sample


def load_results_json(results_dir: str) -> dict:
    """Load results.json and return dict mapping sample basename to sample data."""
    results_path = Path(results_dir) / 'results.json'
    if not results_path.exists():
        return {}

    with open(results_path, 'r') as f:
        data = json.load(f)

    # Create lookup by image basename
    lookup = {}
    for sample in data.get('samples', []):
        img_path = sample.get('image_path', '')
        basename = Path(img_path).stem
        lookup[basename] = sample

        # Also add by rendered basename
        rendered = sample.get('rendered_path', '')
        if rendered:
            rendered_basename = Path(rendered).stem.replace('_rendered', '')
            lookup[rendered_basename] = sample

    return lookup


def load_image(path: str, base_dir: str = '/workspace/binary') -> Optional[np.ndarray]:
    """Load image as uint8 array."""
    if path is None:
        return None

    # Handle relative paths
    if path.startswith('../'):
        full_path = Path(base_dir) / path.lstrip('../')
    elif path.startswith('results/'):
        full_path = Path(base_dir) / path
    else:
        full_path = Path(base_dir) / 'results' / path

    if not full_path.exists():
        # Try without results prefix
        alt_path = Path(base_dir) / path
        if alt_path.exists():
            full_path = alt_path
        else:
            return None

    try:
        img = Image.open(full_path).convert('L')
        return np.array(img)
    except Exception:
        return None


def evaluate_sample(sample: dict, results_lookups: dict, base_dir: str = '/workspace/binary') -> dict:
    """
    Evaluate a single sample across L2/L1/L0.
    Returns dict with all computed metrics.
    """
    result = {
        'sample_id': sample['sample_id'],
    }

    # Load GT image
    gt_img = load_image(sample.get('input_path'), base_dir)
    if gt_img is None:
        return result

    levels = ['l2', 'l1', 'l0']

    for level in levels:
        pred_path = sample.get(f'{level}_path')
        prefix = f'{level}_'

        if pred_path is None:
            # Failed case
            result[f'{prefix}success'] = False
            continue

        result[f'{prefix}success'] = True

        # Load prediction image
        pred_img = load_image(pred_path, base_dir)
        if pred_img is None:
            result[f'{prefix}success'] = False
            continue

        # Compute image metrics
        try:
            # Ensure same size
            if gt_img.shape != pred_img.shape:
                from PIL import Image as PILImage
                pred_pil = PILImage.fromarray(pred_img)
                pred_pil = pred_pil.resize((gt_img.shape[1], gt_img.shape[0]), PILImage.NEAREST)
                pred_img = np.array(pred_pil)

            metrics = structural_metrics.compute_all(gt_img, pred_img)
            for k, v in metrics.items():
                result[f'{prefix}{k}'] = v
        except Exception as e:
            print(f"Warning: metrics computation failed for {sample['sample_id']} {level}: {e}")

        # Get DSL code from results.json
        # Determine results directory from pred_path
        if 'l2' in pred_path:
            results_dir_key = 'dsl2_8b_l2_' + ('miic' if 'miic' in pred_path.lower() else 'synth')
        elif 'l1' in pred_path:
            results_dir_key = 'dsl2_8b_l1_' + ('miic' if 'miic' in pred_path.lower() else 'synth')
        else:
            results_dir_key = 'dsl2_8b_l0_' + ('miic' if 'miic' in pred_path.lower() else 'synth')

        full_results_dir = f'/workspace/binary/results/{results_dir_key}'

        if results_dir_key not in results_lookups:
            results_lookups[results_dir_key] = load_results_json(full_results_dir)

        lookup = results_lookups.get(results_dir_key, {})
        sample_basename = sample['sample_id']
        sample_data = lookup.get(sample_basename, {})
        dsl_code = sample_data.get('generated_code', '')

        # Compute DSL stats
        if dsl_code:
            dsl_features = dsl_stats.compute_features(dsl_code, dsl_level=level)
            for k, v in dsl_features.items():
                if k != 'template_str':  # Skip long template string
                    result[f'{prefix}dsl_{k}'] = v

            # Extract param_vec for template variance analysis
            param_vec = dsl_stats.extract_param_vector(dsl_code)
            result[f'{prefix}param_vec'] = param_vec

    return result


def compute_summary_stats(df: pd.DataFrame, levels: list = ['l2', 'l1', 'l0']) -> dict:
    """Compute summary statistics for each level."""
    summary = {}

    for level in levels:
        prefix = f'{level}_'
        success_col = f'{prefix}success'

        if success_col not in df.columns:
            continue

        success_mask = df[success_col] == True

        level_summary = {
            'n_total': len(df),
            'n_success': int(success_mask.sum()),
            'exec_rate': float(success_mask.mean()),
        }

        # Compute mean/std for numeric columns (skip string columns like template_hash)
        numeric_cols = [c for c in df.columns if c.startswith(prefix) and c != success_col]
        for col in numeric_cols:
            # Skip non-numeric columns
            if 'template_hash' in col or 'template_str' in col or 'param_vec' in col:
                continue
            vals = df.loc[success_mask, col]
            # Ensure numeric
            if vals.dtype == object:
                continue
            vals = pd.to_numeric(vals, errors='coerce').dropna()
            if len(vals) > 0:
                metric_name = col[len(prefix):]
                level_summary[f'{metric_name}_mean'] = float(vals.mean())
                level_summary[f'{metric_name}_std'] = float(vals.std())

        summary[level] = level_summary

    return summary


def compute_template_variance_and_deviation(df: pd.DataFrame, levels: list = ['l2', 'l1', 'l0']) -> tuple:
    """
    Compute template-based variance and deviation for DSL analysis.

    Returns:
        (template_stats, dev_z_values) where:
        - template_stats: dict mapping level to template group statistics
        - dev_z_values: dict mapping (sample_index, level) to dev_z value
    """
    template_stats = {}
    dev_z_values = {}

    for level in levels:
        prefix = f'{level}_'
        success_col = f'{prefix}success'
        template_hash_col = f'{prefix}dsl_template_hash'
        param_vec_col = f'{prefix}param_vec'

        if success_col not in df.columns:
            continue

        success_mask = df[success_col] == True

        # Collect samples for template grouping
        samples_for_grouping = []
        for idx, row in df[success_mask].iterrows():
            template_hash = row.get(template_hash_col, '')
            param_vec = row.get(param_vec_col, [])
            if template_hash and param_vec:
                samples_for_grouping.append({
                    'idx': idx,
                    'template_hash': template_hash,
                    'param_vec': param_vec,
                })

        # Compute template group statistics
        group_stats = dsl_stats.compute_template_group_stats(samples_for_grouping)
        template_stats[level] = group_stats

        # Compute within-group deviation for each sample
        from collections import defaultdict
        groups = defaultdict(list)
        for s in samples_for_grouping:
            groups[s['template_hash']].append(s)

        for h, group_samples in groups.items():
            if len(group_samples) < 2:
                # Cannot compute variance with single sample
                for s in group_samples:
                    dev_z_values[(s['idx'], level)] = float('nan')
                continue

            # Compute group mean and variance
            vecs = [s['param_vec'] for s in group_samples]
            if len(set(len(v) for v in vecs)) != 1:
                # Inconsistent param_vec lengths
                for s in group_samples:
                    dev_z_values[(s['idx'], level)] = float('nan')
                continue

            X = np.array(vecs)
            group_mean = X.mean(axis=0).tolist()
            group_var = X.var(axis=0, ddof=1).tolist()

            for s in group_samples:
                dev_z = dsl_stats.compute_within_group_deviation(
                    s['param_vec'], group_mean, group_var
                )
                dev_z_values[(s['idx'], level)] = dev_z

        # Compute overall feature deviation (dev_z from overall mean)
        # Features: [dsl_lines, dsl_chars, param_tokens, param_digits, param_unique]
        feature_cols = [
            f'{prefix}dsl_dsl_lines',
            f'{prefix}dsl_dsl_chars',
            f'{prefix}dsl_param_tokens',
            f'{prefix}dsl_param_digits',
            f'{prefix}dsl_param_unique',
        ]

        # Check if all feature columns exist
        if all(col in df.columns for col in feature_cols):
            # Extract features for successful samples
            feature_data = df.loc[success_mask, feature_cols].apply(pd.to_numeric, errors='coerce')

            if len(feature_data) > 1:
                mean_vec = feature_data.mean().tolist()
                std_vec = feature_data.std().tolist()

                # Compute dev_z for each sample
                for idx in feature_data.index:
                    feature_vec = feature_data.loc[idx].tolist()
                    dev_z_overall = dsl_stats.compute_deviation_from_mean(feature_vec, mean_vec, std_vec)
                    # Store as overall deviation (different from template deviation)
                    if (idx, level) not in dev_z_values or np.isnan(dev_z_values[(idx, level)]):
                        dev_z_values[(idx, level)] = dev_z_overall

    return template_stats, dev_z_values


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


def get_dsl_link(sample_id: str, level: str, data_type: str) -> str:
    """Generate link to DSL code file."""
    results_dir = f"dsl2_8b_{level}_{data_type}"
    # Link format for viewing DSL code (relative path from results/)
    return f"{results_dir}/dsl/{sample_id}.dsl"


def generate_v2_report(original_parsed: dict, samples_df: pd.DataFrame, summary: dict,
                       data_type: str, original_md_path: str, output_path: str,
                       results_lookups: dict = None, template_stats: dict = None,
                       dev_z_values: dict = None):
    """Generate v2 comparison report preserving original structure and adding extended metrics."""

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    report = []

    # === Header (modified title) ===
    for line in original_parsed['header_lines']:
        if line.startswith('# '):
            # Modify title to indicate v2
            report.append(line.replace('Comparison', 'Extended Comparison (v2)'))
        elif '**Generated**:' in line:
            report.append(f"**Generated**: {now}")
            report.append(f"**Based on**: {Path(original_md_path).name}")
        else:
            report.append(line)

    report.append("")
    report.append("---")
    report.append("")

    # === Original Summary Statistics ===
    report.append("## Summary Statistics")
    report.append("")
    for line in original_parsed['summary_section']:
        if not line.startswith('## '):
            report.append(line)

    report.append("")

    # === NEW: Extended Structural Metrics Summary ===
    report.append("### Extended Structural Metrics")
    report.append("")
    report.append("| Metric | L2 | L1 | L0 | Best |")
    report.append("|--------|----|----|----|----|")

    # Define metrics to show
    extended_metrics = [
        ('bf1_mean', 'Boundary F1@2px', True),    # higher is better
        ('skel_bf1_mean', 'Skeleton BF1@1px', True),
        ('x_proj_corr_mean', 'X Proj Corr', True),
        ('y_proj_corr_mean', 'Y Proj Corr', True),
        ('assd_mean', 'ASSD', False),             # lower is better
        ('hd95_mean', 'HD95', False),
        ('skel_chamfer_l1_mean', 'Skel Chamfer', False),
        ('width_mean_abs_err_mean', 'Width Error', False),
    ]

    for metric, label, higher_is_better in extended_metrics:
        vals = {}
        for level in ['l2', 'l1', 'l0']:
            if level in summary and metric in summary[level]:
                vals[level] = summary[level][metric]

        if vals:
            valid_vals = {k: v for k, v in vals.items() if v is not None and not np.isnan(v)}
            if valid_vals:
                if higher_is_better:
                    best = max(valid_vals.keys(), key=lambda k: valid_vals[k])
                else:
                    best = min(valid_vals.keys(), key=lambda k: valid_vals[k])
            else:
                best = '-'

            row = f"| {label} |"
            for level in ['l2', 'l1', 'l0']:
                v = vals.get(level)
                row += f" {format_value(v)} |"
            row += f" {best.upper() if best != '-' else '-'} |"
            report.append(row)

    report.append("")

    # Topology metrics - compute from samples_df directly for accurate |Δ| values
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

    for metric_base, label in topo_metrics:
        vals = {}
        for level in ['l2', 'l1', 'l0']:
            col_name = f'{level}_{metric_base}'
            if col_name in samples_df.columns:
                # Get values for successful samples only
                success_col = f'{level}_success'
                if success_col in samples_df.columns:
                    mask = samples_df[success_col] == True
                    col_vals = samples_df.loc[mask, col_name].dropna()
                else:
                    col_vals = samples_df[col_name].dropna()

                if len(col_vals) > 0:
                    # Compute mean of absolute values
                    vals[level] = float(col_vals.abs().mean())

        if vals:
            valid_vals = {k: v for k, v in vals.items() if v is not None and not np.isnan(v)}
            if valid_vals:
                best = min(valid_vals.keys(), key=lambda k: valid_vals[k])
            else:
                best = '-'

            row = f"| {label} |"
            for level in ['l2', 'l1', 'l0']:
                v = vals.get(level)
                row += f" {format_value(v, 1)} |"
            row += f" {best.upper() if best != '-' else '-'} |"
            report.append(row)

    report.append("")

    # DSL Statistics
    report.append("### DSL Code Statistics")
    report.append("")
    report.append("| Metric | L2 | L1 | L0 |")
    report.append("|--------|----|----|-----|")

    dsl_metrics = [
        ('dsl_dsl_lines_mean', 'Lines'),
        ('dsl_dsl_chars_mean', 'Characters'),
        ('dsl_param_tokens_mean', 'Param Tokens'),
        ('dsl_param_unique_mean', 'Unique Params'),
        ('dsl_param_digits_mean', 'Param Digits'),
    ]

    for metric, label in dsl_metrics:
        row = f"| {label} |"
        for level in ['l2', 'l1', 'l0']:
            v = summary.get(level, {}).get(metric)
            row += f" {format_value(v, 1)} |"
        report.append(row)

    report.append("")

    # Template Variance Analysis
    if template_stats:
        report.append("### Template Variance Analysis")
        report.append("")
        report.append("Template-based analysis groups DSL codes by their structure (replacing numeric parameters with placeholders).")
        report.append("This reveals how much the numeric parameters vary within the same structural template.")
        report.append("")
        report.append("| Metric | L2 | L1 | L0 |")
        report.append("|--------|----|----|-----|")

        for level in ['l2', 'l1', 'l0']:
            stats = template_stats.get(level, {})
            n_templates = len(stats)
            n_groups_with_var = sum(1 for h, s in stats.items() if s['count'] >= 2)

            # Compute overall average param_var_mean across groups with n>=2
            var_means = [s['param_var_mean'] for s in stats.values()
                         if s['count'] >= 2 and not np.isnan(s['param_var_mean'])]
            avg_var_mean = np.mean(var_means) if var_means else float('nan')

        row = f"| Num Templates |"
        for level in ['l2', 'l1', 'l0']:
            stats = template_stats.get(level, {})
            row += f" {len(stats)} |"
        report.append(row)

        row = f"| Groups with n≥2 |"
        for level in ['l2', 'l1', 'l0']:
            stats = template_stats.get(level, {})
            n_groups = sum(1 for s in stats.values() if s['count'] >= 2)
            row += f" {n_groups} |"
        report.append(row)

        row = f"| Avg Param Var |"
        for level in ['l2', 'l1', 'l0']:
            stats = template_stats.get(level, {})
            var_means = [s['param_var_mean'] for s in stats.values()
                         if s['count'] >= 2 and not np.isnan(s.get('param_var_mean', float('nan')))]
            avg = np.mean(var_means) if var_means else float('nan')
            row += f" {format_value(avg, 1)} |"
        report.append(row)

        report.append("")
        report.append("*Note: Template variance measures parameter diversity within structurally identical DSL codes.*")
        report.append("")

    # === Domain Transfer (if exists) ===
    if original_parsed['domain_transfer_section']:
        report.append("## Domain Transfer Analysis")
        report.append("")
        for line in original_parsed['domain_transfer_section']:
            if not line.startswith('## '):
                report.append(line)
        report.append("")

    # === Key Findings (if exists) ===
    if original_parsed['key_findings_section']:
        report.append("## Key Findings")
        report.append("")
        for line in original_parsed['key_findings_section']:
            if not line.startswith('## '):
                report.append(line)
        report.append("")

    report.append("---")
    report.append("")

    # === Sample Results - UNIFIED TABLE with all metrics ===
    report.append("## Sample Results (Unified Table)")
    report.append("")

    # Build unified header
    # Original: Sample | Input | L2 Output | L1 Output | L0 Output | L2 IoU | L1 IoU | L0 IoU | L2 Exec | L1 Exec | L0 Exec
    # New: Add L2 DSL | L1 DSL | L0 DSL after outputs, and add extended metrics including dev_z and param stats
    if data_type == 'miic':
        header = "| Sample | Input | L2 Out | L1 Out | L0 Out | L2 DSL | L1 DSL | L0 DSL | L2 IoU | L2 Dice | L1 IoU | L1 Dice | L0 IoU | L0 Dice | L2 BF1 | L1 BF1 | L0 BF1 | L2 SkelBF1 | L1 SkelBF1 | L0 SkelBF1 | L2 Ln | L1 Ln | L0 Ln | L2 PTok | L1 PTok | L0 PTok | L2 DevZ | L1 DevZ | L0 DevZ |"
        separator = "|--------|-------|--------|--------|--------|--------|--------|--------|--------|---------|--------|---------|--------|---------|--------|--------|--------|------------|------------|------------|-------|-------|-------|---------|---------|---------|---------|---------|---------|"
    else:
        header = "| Sample | Input | L2 Out | L1 Out | L0 Out | L2 DSL | L1 DSL | L0 DSL | L2 IoU | L1 IoU | L0 IoU | L2 Exec | L1 Exec | L0 Exec | L2 BF1 | L1 BF1 | L0 BF1 | L2 SkelBF1 | L1 SkelBF1 | L0 SkelBF1 | L2 Ln | L1 Ln | L0 Ln | L2 PTok | L1 PTok | L0 PTok | L2 DevZ | L1 DevZ | L0 DevZ |"
        separator = "|--------|-------|--------|--------|--------|--------|--------|--------|--------|--------|--------|---------|---------|---------|--------|--------|--------|------------|------------|------------|-------|-------|-------|---------|---------|---------|---------|---------|---------|"

    report.append(header)
    report.append(separator)

    # Build rows
    for idx, df_row in samples_df.iterrows():
        sample_id = df_row['sample_id']

        # Find corresponding original row to get image paths
        original_row = None
        for orig_row in original_parsed['sample_rows']:
            if sample_id in orig_row:
                original_row = orig_row
                break

        if original_row is None:
            continue

        # Parse original row
        orig_cols = [c.strip() for c in original_row.split('|')[1:-1]]

        # Extract components from original
        input_cell = orig_cols[1] if len(orig_cols) > 1 else ''
        l2_out_cell = orig_cols[2] if len(orig_cols) > 2 else ''
        l1_out_cell = orig_cols[3] if len(orig_cols) > 3 else ''
        l0_out_cell = orig_cols[4] if len(orig_cols) > 4 else ''

        # Generate DSL links
        def make_dsl_link(sample_id, level, data_type, results_lookups, df_row):
            """Generate DSL code link."""
            # Check if failed
            success_col = f'{level}_success'
            if success_col in df_row and df_row[success_col] == False:
                return 'Failed'

            if data_type == 'synth':
                # For synth data, link to the actual DSL file in data/dsl2_sem/eval/
                # sample_id format: manhattan_eval_00000, horizontal_eval_00001, vertical_stripe_eval_00002
                # Determine pattern from sample_id
                if sample_id.startswith('manhattan'):
                    pattern = 'manhattan'
                elif sample_id.startswith('horizontal'):
                    pattern = 'horizontal_line'
                elif sample_id.startswith('vertical'):
                    pattern = 'vertical_stripe'
                else:
                    pattern = 'manhattan'  # fallback

                dsl_path = f"../data/dsl2_sem/eval/{pattern}/{sample_id}_{level}.dsl"
                return f"[{level}]({dsl_path})"
            else:
                # For MIIC data, link to extracted DSL files in results/dsl2_8b_{level}_miic/dsl/
                results_dir = f"dsl2_8b_{level}_miic"
                dsl_path = f"{results_dir}/dsl/{sample_id}.dsl"
                return f"[{level}]({dsl_path})"

        l2_dsl_cell = make_dsl_link(sample_id, 'l2', data_type, results_lookups, df_row)
        l1_dsl_cell = make_dsl_link(sample_id, 'l1', data_type, results_lookups, df_row)
        l0_dsl_cell = make_dsl_link(sample_id, 'l0', data_type, results_lookups, df_row)

        # Get metrics from df_row
        def get_metric(level, metric):
            col = f'{level}_{metric}'
            if col in df_row:
                v = df_row[col]
                if pd.isna(v):
                    return '-'
                return format_value(v)
            return '-'

        def get_exec(level):
            col = f'{level}_success'
            if col in df_row:
                v = df_row[col]
                if pd.isna(v):
                    return '-'
                return 'Yes' if v else 'No'
            return '-'

        def get_lines(level):
            col = f'{level}_dsl_dsl_lines'
            if col in df_row:
                v = df_row[col]
                if pd.isna(v):
                    return '-'
                return str(int(v))
            return '-'

        def get_param_tokens(level):
            col = f'{level}_dsl_param_tokens'
            if col in df_row:
                v = df_row[col]
                if pd.isna(v):
                    return '-'
                return str(int(v))
            return '-'

        def get_dev_z(level):
            if dev_z_values is None:
                return '-'
            v = dev_z_values.get((idx, level))
            if v is None or (isinstance(v, float) and np.isnan(v)):
                return '-'
            return format_value(v, 2)

        # Get original IoU/Dice values from original_cols
        if data_type == 'miic':
            # MIIC: cols[5]=L2 IoU, cols[6]=L2 Dice, cols[7]=L1 IoU, cols[8]=L1 Dice, cols[9]=L0 IoU, cols[10]=L0 Dice
            l2_iou = orig_cols[5] if len(orig_cols) > 5 else '-'
            l2_dice = orig_cols[6] if len(orig_cols) > 6 else '-'
            l1_iou = orig_cols[7] if len(orig_cols) > 7 else '-'
            l1_dice = orig_cols[8] if len(orig_cols) > 8 else '-'
            l0_iou = orig_cols[9] if len(orig_cols) > 9 else '-'
            l0_dice = orig_cols[10] if len(orig_cols) > 10 else '-'

            row_str = f"| {sample_id} | {input_cell} | {l2_out_cell} | {l1_out_cell} | {l0_out_cell} | {l2_dsl_cell} | {l1_dsl_cell} | {l0_dsl_cell} | {l2_iou} | {l2_dice} | {l1_iou} | {l1_dice} | {l0_iou} | {l0_dice} | {get_metric('l2', 'bf1')} | {get_metric('l1', 'bf1')} | {get_metric('l0', 'bf1')} | {get_metric('l2', 'skel_bf1')} | {get_metric('l1', 'skel_bf1')} | {get_metric('l0', 'skel_bf1')} | {get_lines('l2')} | {get_lines('l1')} | {get_lines('l0')} | {get_param_tokens('l2')} | {get_param_tokens('l1')} | {get_param_tokens('l0')} | {get_dev_z('l2')} | {get_dev_z('l1')} | {get_dev_z('l0')} |"
        else:
            # Synth: cols[5]=L2 IoU, cols[6]=L1 IoU, cols[7]=L0 IoU, cols[8]=L2 Exec, cols[9]=L1 Exec, cols[10]=L0 Exec
            l2_iou = orig_cols[5] if len(orig_cols) > 5 else '-'
            l1_iou = orig_cols[6] if len(orig_cols) > 6 else '-'
            l0_iou = orig_cols[7] if len(orig_cols) > 7 else '-'
            l2_exec = orig_cols[8] if len(orig_cols) > 8 else '-'
            l1_exec = orig_cols[9] if len(orig_cols) > 9 else '-'
            l0_exec = orig_cols[10] if len(orig_cols) > 10 else '-'

            row_str = f"| {sample_id} | {input_cell} | {l2_out_cell} | {l1_out_cell} | {l0_out_cell} | {l2_dsl_cell} | {l1_dsl_cell} | {l0_dsl_cell} | {l2_iou} | {l1_iou} | {l0_iou} | {l2_exec} | {l1_exec} | {l0_exec} | {get_metric('l2', 'bf1')} | {get_metric('l1', 'bf1')} | {get_metric('l0', 'bf1')} | {get_metric('l2', 'skel_bf1')} | {get_metric('l1', 'skel_bf1')} | {get_metric('l0', 'skel_bf1')} | {get_lines('l2')} | {get_lines('l1')} | {get_lines('l0')} | {get_param_tokens('l2')} | {get_param_tokens('l1')} | {get_param_tokens('l0')} | {get_dev_z('l2')} | {get_dev_z('l1')} | {get_dev_z('l0')} |"

        report.append(row_str)

    report.append("")
    report.append("---")
    report.append("")

    # === Worst Samples Analysis ===
    report.append("## Worst Samples Analysis")
    report.append("")

    for metric, label in [('l2_bf1', 'L2 Boundary F1'), ('l2_skel_bf1', 'L2 Skeleton BF1')]:
        if metric in samples_df.columns:
            report.append(f"### Worst 10 by {label}")
            report.append("")
            sorted_df = samples_df.dropna(subset=[metric]).sort_values(metric, ascending=True).head(10)
            report.append("| Rank | Sample | Value |")
            report.append("|------|--------|-------|")
            for i, (_, row) in enumerate(sorted_df.iterrows(), 1):
                report.append(f"| {i} | {row['sample_id']} | {format_value(row[metric])} |")
            report.append("")

    report.append("---")
    report.append("")
    report.append("*Generated by posthoc_structural_eval_from_comparison_md.py*")

    # Write report
    with open(output_path, 'w') as f:
        f.write('\n'.join(report))

    print(f"Report saved to: {output_path}")


def process_comparison_md(md_path: str, output_md_path: str, output_csv_path: str,
                          data_type: str, base_dir: str = '/workspace/binary'):
    """Process a comparison markdown file and generate v2 report."""

    print(f"Processing {md_path}...")

    # Read markdown
    with open(md_path, 'r') as f:
        md_content = f.read()

    # Parse original MD structure
    original_parsed = parse_original_md(md_content)
    print(f"  Found {len(original_parsed['sample_rows'])} sample rows")

    if not original_parsed['sample_rows']:
        print("  No samples found, skipping")
        return

    # Parse each sample row with data_type
    samples = [parse_sample_row(row, data_type) for row in original_parsed['sample_rows']]

    # Evaluate each sample
    results_lookups = {}
    evaluated = []

    for i, sample in enumerate(samples):
        if (i + 1) % 20 == 0:
            print(f"  Evaluating sample {i+1}/{len(samples)}...")
        result = evaluate_sample(sample, results_lookups, base_dir)
        evaluated.append(result)

    # Create DataFrame
    df = pd.DataFrame(evaluated)

    # Compute summary
    summary = compute_summary_stats(df)

    # Compute template variance and deviation
    print("  Computing template variance and deviation...")
    template_stats, dev_z_values = compute_template_variance_and_deviation(df)

    # Add dev_z to DataFrame for CSV export
    for level in ['l2', 'l1', 'l0']:
        col_name = f'{level}_dev_z'
        df[col_name] = df.index.map(lambda idx: dev_z_values.get((idx, level), float('nan')))

    # Generate report with results_lookups for DSL links
    generate_v2_report(original_parsed, df, summary, data_type, md_path, output_md_path,
                       results_lookups, template_stats, dev_z_values)

    # Remove param_vec columns before saving CSV (they are lists, not suitable for CSV)
    csv_df = df.drop(columns=[c for c in df.columns if 'param_vec' in c], errors='ignore')

    # Save CSV
    csv_dir = Path(output_csv_path).parent
    csv_dir.mkdir(parents=True, exist_ok=True)
    csv_df.to_csv(output_csv_path, index=False)
    print(f"  CSV saved to: {output_csv_path}")


def main():
    parser = argparse.ArgumentParser(description='Post-hoc structural evaluation from comparison MD')
    parser.add_argument('--miic-md', type=str,
                        default='results/dsl2_miic_l2l1l0_comparison_20251203.md',
                        help='Path to MIIC comparison markdown')
    parser.add_argument('--synth-md', type=str,
                        default='results/dsl2_synth_l2l1l0_comparison_20251203.md',
                        help='Path to Synth comparison markdown')
    parser.add_argument('--out-dir', type=str, default='results',
                        help='Output directory')
    parser.add_argument('--date', type=str, default=None,
                        help='Date suffix for output files (default: today)')
    args = parser.parse_args()

    date_suffix = args.date or datetime.now().strftime('%Y%m%d')
    base_dir = '/workspace/binary'

    # Process MIIC
    if args.miic_md and os.path.exists(os.path.join(base_dir, args.miic_md)):
        miic_out_md = os.path.join(args.out_dir, f'dsl2_miic_l2l1l0_comparison_structural_{date_suffix}_v2.md')
        miic_out_csv = os.path.join(args.out_dir, f'posthoc_structural/miic_samples_{date_suffix}_v2.csv')
        process_comparison_md(
            os.path.join(base_dir, args.miic_md),
            os.path.join(base_dir, miic_out_md),
            os.path.join(base_dir, miic_out_csv),
            'miic',
            base_dir
        )

    # Process Synth
    if args.synth_md and os.path.exists(os.path.join(base_dir, args.synth_md)):
        synth_out_md = os.path.join(args.out_dir, f'dsl2_synth_l2l1l0_comparison_structural_{date_suffix}_v2.md')
        synth_out_csv = os.path.join(args.out_dir, f'posthoc_structural/synth_samples_{date_suffix}_v2.csv')
        process_comparison_md(
            os.path.join(base_dir, args.synth_md),
            os.path.join(base_dir, synth_out_md),
            os.path.join(base_dir, synth_out_csv),
            'synth',
            base_dir
        )

    print("\nDone!")


if __name__ == '__main__':
    main()
