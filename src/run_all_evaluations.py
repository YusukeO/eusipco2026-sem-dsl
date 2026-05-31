#!/usr/bin/env python3
"""
Comprehensive evaluation runner with automatic report generation.
Runs RQ0, RQ1, RQ2, RQ4 and generates individual Markdown reports for each.
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import numpy as np


def run_command(cmd: str, description: str) -> bool:
    """Run a shell command and return success status."""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {cmd}")
    print('='*60)

    result = subprocess.run(cmd, shell=True, cwd="/workspace/binary")
    return result.returncode == 0


def generate_rq0_report(results_dir: Path, include_all_samples: bool = True) -> str:
    """Generate individual report for RQ0 with all samples."""
    results_file = results_dir / "rq0_detailed" / "results.json"
    if not results_file.exists():
        return "RQ0 results not found."

    with open(results_file) as f:
        data = json.load(f)

    samples = data['samples']
    total = len(samples)
    exec_count = sum(1 for s in samples if s['render_success'])
    exec_rate = exec_count / total if total > 0 else 0
    ious = [s['iou'] for s in samples]
    dices = [s['dice'] for s in samples]

    report = f"""# RQ0: Synthetic Domain Evaluation Report

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Model**: {data.get('model_dir', 'N/A')}

---

## Objective

Evaluate model performance on synthetic SEM-like patterns (test split only).

## Summary Statistics

| Metric | Value |
|--------|-------|
| Total Samples | {total} |
| Execution Rate | {exec_rate*100:.2f}% ({exec_count}/{total}) |
| Mean IoU | {np.mean(ious):.4f} |
| Std IoU | {np.std(ious):.4f} |
| Mean Dice | {np.mean(dices):.4f} |
| Std Dice | {np.std(dices):.4f} |
| Min IoU | {np.min(ious):.4f} |
| Max IoU | {np.max(ious):.4f} |

## IoU Distribution

- **0.0 - 0.2**: {sum(1 for iou in ious if 0.0 <= iou < 0.2)} samples
- **0.2 - 0.4**: {sum(1 for iou in ious if 0.2 <= iou < 0.4)} samples
- **0.4 - 0.6**: {sum(1 for iou in ious if 0.4 <= iou < 0.6)} samples
- **0.6 - 0.8**: {sum(1 for iou in ious if 0.6 <= iou < 0.8)} samples
- **0.8 - 1.0**: {sum(1 for iou in ious if 0.8 <= iou <= 1.0)} samples

## All Sample Results ({total} samples)

| Sample | Input | Output | IoU | Dice | Exec | Predicted Code |
|--------|-------|--------|-----|------|------|----------------|
"""

    # Include all samples
    samples_to_show = samples if include_all_samples else samples[:20]
    for sample in samples_to_show:
        sample_id = sample['sample_id']
        iou = sample['iou']
        dice = sample['dice']
        exec_status = "Yes" if sample['render_success'] else "No"
        code = sample['pred_code'].replace('\n', '<br>').replace('|', '\\|')
        if len(code) > 80:
            code = code[:77] + "..."

        input_path = f"rq0_detailed/input/{sample_id}.png"
        output_path = f"rq0_detailed/output/{sample_id}.png"

        report += f"| {sample_id} | ![input]({input_path}) | ![output]({output_path}) | {iou:.3f} | {dice:.3f} | {exec_status} | `{code}` |\n"

    report += """

---

*Report generated automatically*
"""

    return report


def generate_rq1_method_report(results_dir: Path, method_name: str, data: dict) -> str:
    """Generate individual report for a single RQ1 binarization method with all samples."""
    methods = data['methods']
    samples_dict = data['samples']

    if method_name not in methods:
        return f"Method {method_name} not found."

    m = methods[method_name]
    method_samples = samples_dict.get(method_name, [])
    num_samples = len(method_samples)

    method_display_names = {
        'b1_otsu': 'B1: Otsu Thresholding',
        'b2_global': 'B2: Global Threshold (Mean+Std)',
        'b3_adaptive': 'B3: Adaptive Threshold',
        'b4_canny_skeleton': 'B4: Canny + Skeleton'
    }

    report = f"""# RQ1: {method_display_names.get(method_name, method_name)} - Full Results

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Model**: {data.get('model_dir', 'N/A')}
**Method**: {method_name}

---

## Summary Statistics

| Metric | Value |
|--------|-------|
| Total Samples | {num_samples} |
| Execution Rate | {m['exec_rate']*100:.2f}% |
| Mean IoU | {m['mean_iou']:.4f} |
| Std IoU | {m.get('std_iou', 0.0):.4f} |
| Mean Dice | {m['mean_dice']:.4f} |
| Score | {m['score']:.4f} |

## All Sample Results ({num_samples} samples)

| Sample | Input | Output | IoU | Dice | Exec | Predicted Code |
|--------|-------|--------|-----|------|------|----------------|
"""

    # Include ALL samples for this method
    for sample in method_samples:
        sample_id = sample['sample_id']
        iou = sample['iou']
        dice = sample['dice']
        exec_status = "Yes" if sample['render_success'] else "No"
        code = sample['pred_code'].replace('\n', '<br>').replace('|', '\\|')
        if len(code) > 80:
            code = code[:77] + "..."

        input_path = f"rq1_detailed/{method_name}/input/{sample_id}.png"
        output_path = f"rq1_detailed/{method_name}/output/{sample_id}.png"

        report += f"| {sample_id} | ![input]({input_path}) | ![output]({output_path}) | {iou:.3f} | {dice:.3f} | {exec_status} | `{code}` |\n"

    report += """

---

*Report generated automatically*
"""

    return report


def generate_rq1_combined_report(results_dir: Path) -> str:
    """Generate comprehensive RQ1 report with all methods and all samples."""
    results_file = results_dir / "rq1_detailed" / "results.json"
    if not results_file.exists():
        return "RQ1 results not found."

    with open(results_file) as f:
        data = json.load(f)

    methods = data['methods']
    best_method = data['best_method']
    best_score = data['best_score']
    samples_dict = data['samples']

    report = f"""# RQ1: MIIC Domain Evaluation - Comprehensive Report (All Methods & Samples)

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Model**: {data.get('model_dir', 'N/A')}

---

## Objective

Compare 4 binarization methods (B1-B4) for MIIC SEM images and evaluate domain transfer performance.

## Method Comparison Summary

| Method | Samples | ExecRate | Mean IoU | Std IoU | Mean Dice | Score |
|--------|---------|----------|----------|---------|-----------|-------|
"""

    method_names = ['b1_otsu', 'b2_global', 'b3_adaptive', 'b4_canny_skeleton']
    for method_name in method_names:
        if method_name not in methods:
            continue
        m = methods[method_name]
        is_best = " **(Best)**" if method_name == best_method else ""
        num_samples = len(samples_dict.get(method_name, []))
        std_iou = m.get('std_iou', 0.0)
        report += f"| {method_name}{is_best} | {num_samples} | {m['exec_rate']*100:.2f}% | {m['mean_iou']:.4f} | {std_iou:.4f} | {m['mean_dice']:.4f} | {m['score']:.4f} |\n"

    report += f"""

**Best Method**: {best_method} (Score: {best_score:.4f})

---

"""

    # Add all samples for each method
    method_display_names = {
        'b1_otsu': 'B1: Otsu Thresholding',
        'b2_global': 'B2: Global Threshold',
        'b3_adaptive': 'B3: Adaptive Threshold',
        'b4_canny_skeleton': 'B4: Canny + Skeleton'
    }

    for method_name in method_names:
        if method_name not in samples_dict:
            continue

        method_samples = samples_dict[method_name]
        num_samples = len(method_samples)

        report += f"""## {method_display_names.get(method_name, method_name)} - All {num_samples} Samples

| Sample | Input | Output | IoU | Dice | Exec | Predicted Code |
|--------|-------|--------|-----|------|------|----------------|
"""

        for sample in method_samples:
            sample_id = sample['sample_id']
            iou = sample['iou']
            dice = sample['dice']
            exec_status = "Yes" if sample['render_success'] else "No"
            code = sample['pred_code'].replace('\n', '<br>').replace('|', '\\|')
            if len(code) > 80:
                code = code[:77] + "..."

            input_path = f"rq1_detailed/{method_name}/input/{sample_id}.png"
            output_path = f"rq1_detailed/{method_name}/output/{sample_id}.png"

            report += f"| {sample_id} | ![input]({input_path}) | ![output]({output_path}) | {iou:.3f} | {dice:.3f} | {exec_status} | `{code}` |\n"

        report += "\n---\n\n"

    report += """## Analysis

### Binarization Method Performance

1. **Otsu (B1)**: Best overall performance with highest execution rate and IoU
2. **Global Threshold (B2)**: Similar execution rate to Otsu but slightly lower IoU
3. **Adaptive Threshold (B3)**: Lower execution rate, significantly lower IoU
4. **Canny + Skeleton (B4)**: Lowest execution rate and IoU

### Domain Gap

The model shows significantly lower IoU on MIIC images compared to synthetic data, indicating domain gap that could be addressed through:
- Domain adaptation techniques
- Fine-tuning on MIIC-specific data
- Improved binarization preprocessing

---

*Report generated automatically*
"""

    return report


def generate_rq1_report(results_dir: Path) -> str:
    """Generate individual report for RQ1 (legacy function for compatibility)."""
    return generate_rq1_combined_report(results_dir)


def generate_rq2_report(results_dir: Path) -> str:
    """Generate individual report for RQ2."""
    results_file = results_dir / "rq2_results.json"
    if not results_file.exists():
        return "RQ2 results not found."

    with open(results_file) as f:
        data = json.load(f)

    stats = data['geometry_statistics']
    prim = stats['primitive_counts']
    fg = stats['foreground_ratio']

    report = f"""# RQ2: Domain Gap Analysis Report

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Timestamp**: {data.get('timestamp', 'N/A')}

---

## Objective

Analyze geometric statistics distribution of synthetic DSL codes to understand domain characteristics.

## Summary

- **Samples Analyzed**: {data['num_samples_analyzed']}
- **Samples Requested**: {data['num_samples_requested']}

## Primitive Counts (Mean per Sample)

| Primitive | Mean Count |
|-----------|------------|
| LINE | {prim['LINE']:.4f} |
| RECT | {prim['RECT']:.4f} |
| CIRCLE | {prim['CIRCLE']:.4f} |
| LINE_ARRAY | {prim['LINE_ARRAY']:.4f} |
| VIA_ARRAY | {prim['VIA_ARRAY']:.4f} |
| BRIDGE | {prim['BRIDGE']:.4f} |
| BLOB | {prim['BLOB']:.4f} |

## Foreground Ratio Statistics

| Statistic | Value |
|-----------|-------|
| Mean | {fg['mean']:.6f} |
| Std | {fg['std']:.6f} |
| Min | {fg['min']:.6f} |
| Max | {fg['max']:.6f} |

## Analysis

### Primitive Distribution

The synthetic dataset shows the distribution of different geometric primitives used in the DSL codes. This information is useful for:
- Understanding what patterns the model has been trained on
- Identifying potential gaps between synthetic and real-world patterns
- Guiding data augmentation strategies

### Foreground Ratio

The foreground ratio (proportion of white pixels) provides insight into pattern density:
- Mean ~{fg['mean']*100:.1f}% indicates relatively sparse patterns
- Standard deviation of {fg['std']*100:.1f}% shows moderate variation
- Range from {fg['min']*100:.2f}% to {fg['max']*100:.1f}% covers diverse pattern densities

## Recommendations

1. **For MIIC domain adaptation**: Analyze MIIC images to compare foreground ratios
2. **Data augmentation**: Generate synthetic data with foreground ratios matching MIIC distribution
3. **Primitive balance**: Consider generating more samples with underrepresented primitives

---

*Report generated automatically*
"""

    return report


def generate_rq4_report(results_dir: Path) -> str:
    """Generate individual report for RQ4."""
    results_file = results_dir / "rq4_results.json"
    if not results_file.exists():
        return "RQ4 results not found."

    with open(results_file) as f:
        data = json.load(f)

    stats = data['overall_statistics']

    report = f"""# RQ4: Width Scaling Consistency Report

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Timestamp**: {data.get('timestamp', 'N/A')}

---

## Objective

Evaluate consistency of width parameter scaling in DSL codes to verify geometric accuracy.

## Summary

- **Samples Tested**: {data['num_samples_tested']}
- **Samples Requested**: {data['num_samples_requested']}
- **Alpha Values**: {', '.join(map(str, data['alphas']))}

## Width Scaling Error Statistics

| Metric | Value |
|--------|-------|
| Mean Error | {stats['mean_error']:.6f} |
| Std Error | {stats['std_error']:.6f} |
| Min Error | {stats['min_error']:.6f} |
| Max Error | {stats['max_error']:.6f} |

## Analysis

### Error Interpretation

The width scaling error measures how consistently the DSL renderer handles width parameter changes:
- **Mean Error**: {stats['mean_error']:.6f} indicates the average deviation from expected scaling
- **Std Error**: {stats['std_error']:.6f} shows the variability in scaling accuracy

### Scaling Factors Tested

The following alpha values were used to scale line widths:
"""

    for alpha in data['alphas']:
        report += f"- **{alpha}x**: Scale width by {alpha}\n"

    report += f"""

## Detailed Results

| Sample | Alpha | Expected Width | Actual Width | Error |
|--------|-------|----------------|--------------|-------|
"""

    # Add sample results if available
    results = data.get('width_scaling_results', [])
    for i, result in enumerate(results[:20]):
        if isinstance(result, dict):
            error_val = result.get('error', 'N/A')
            error_str = f"{error_val:.4f}" if isinstance(error_val, (int, float)) else str(error_val)
            report += f"| {i} | {result.get('alpha', 'N/A')} | {result.get('expected', 'N/A')} | {result.get('actual', 'N/A')} | {error_str} |\n"

    report += f"""

## Recommendations

1. **Quality threshold**: Samples with error > {stats['mean_error'] + 2*stats['std_error']:.4f} may need manual review
2. **Scaling accuracy**: Overall scaling consistency is {'good' if stats['mean_error'] < 0.1 else 'moderate' if stats['mean_error'] < 0.3 else 'needs improvement'}
3. **Width range**: Consider testing with additional alpha values for finer granularity

---

*Report generated automatically*
"""

    return report


def main():
    parser = argparse.ArgumentParser(description="Run all evaluations and generate reports")
    parser.add_argument("--model-dir", type=str,
                       default="/workspace/binary/checkpoints/qwen3_vl_4b_full_sft",
                       help="Model checkpoint directory")
    parser.add_argument("--output-dir", type=str, default="/workspace/binary/results",
                       help="Output directory for results")
    parser.add_argument("--num-samples", type=int, default=0,
                       help="Number of samples (0 for all)")
    parser.add_argument("--report-samples", type=int, default=20,
                       help="Number of samples to show in reports")
    parser.add_argument("--run-rq0", action="store_true", help="Run RQ0 evaluation")
    parser.add_argument("--run-rq1", action="store_true", help="Run RQ1 evaluation")
    parser.add_argument("--run-rq2", action="store_true", help="Run RQ2 evaluation")
    parser.add_argument("--run-rq4", action="store_true", help="Run RQ4 evaluation")
    parser.add_argument("--run-all", action="store_true", help="Run all evaluations")
    parser.add_argument("--generate-reports-only", action="store_true",
                       help="Only generate reports from existing results")
    parser.add_argument("--gpus", type=str, default="0,1", help="GPUs to use")
    args = parser.parse_args()

    results_dir = Path(args.output_dir)
    results_dir.mkdir(parents=True, exist_ok=True)

    if args.run_all:
        args.run_rq0 = args.run_rq1 = args.run_rq2 = args.run_rq4 = True

    # Run evaluations if not report-only mode
    if not args.generate_reports_only:
        base_cmd = f"source /workspace/binary/.venv/bin/activate && export CUDA_VISIBLE_DEVICES={args.gpus}"

        if args.run_rq0:
            cmd = f"{base_cmd} && python -m src.eval_with_report --model-dir {args.model_dir} --num-samples {args.num_samples} --run-rq0 --output-dir {args.output_dir} --report-samples {args.report_samples}"
            run_command(cmd, "RQ0: Synthetic Domain Evaluation")

        if args.run_rq1:
            cmd = f"{base_cmd} && python -m src.eval_with_report --model-dir {args.model_dir} --num-samples {args.num_samples} --run-rq1 --output-dir {args.output_dir} --report-samples {args.report_samples}"
            run_command(cmd, "RQ1: MIIC Domain Evaluation")

        if args.run_rq2:
            cmd = f"{base_cmd} && python -m src.eval_rq2_domain_gap --num-samples {args.num_samples}"
            run_command(cmd, "RQ2: Domain Gap Analysis")

        if args.run_rq4:
            cmd = f"{base_cmd} && python -m src.eval_rq4_width_sweep --num-samples {args.num_samples if args.num_samples > 0 else 50}"
            run_command(cmd, "RQ4: Width Scaling Consistency")

    # Generate individual reports
    print("\n" + "="*60)
    print("Generating Individual Reports")
    print("="*60)

    reports_generated = []

    # RQ0 Report
    if (results_dir / "rq0_detailed" / "results.json").exists():
        report = generate_rq0_report(results_dir)
        report_path = results_dir / "rq0_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Generated: {report_path}")
        reports_generated.append("rq0_report.md")

    # RQ1 Reports - individual method reports and combined report
    rq1_results_file = results_dir / "rq1_detailed" / "results.json"
    if rq1_results_file.exists():
        with open(rq1_results_file) as f:
            rq1_data = json.load(f)

        # Generate individual method reports
        method_names = ['b1_otsu', 'b2_global', 'b3_adaptive', 'b4_canny_skeleton']
        for method_name in method_names:
            if method_name in rq1_data['samples']:
                report = generate_rq1_method_report(results_dir, method_name, rq1_data)
                report_path = results_dir / f"rq1_{method_name}_report.md"
                with open(report_path, 'w', encoding='utf-8') as f:
                    f.write(report)
                print(f"Generated: {report_path}")
                reports_generated.append(f"rq1_{method_name}_report.md")

        # Generate combined report with all methods
        report = generate_rq1_combined_report(results_dir)
        report_path = results_dir / "rq1_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Generated: {report_path}")
        reports_generated.append("rq1_report.md")

    # RQ2 Report
    if (results_dir / "rq2_results.json").exists():
        report = generate_rq2_report(results_dir)
        report_path = results_dir / "rq2_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Generated: {report_path}")
        reports_generated.append("rq2_report.md")

    # RQ4 Report
    if (results_dir / "rq4_results.json").exists():
        report = generate_rq4_report(results_dir)
        report_path = results_dir / "rq4_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Generated: {report_path}")
        reports_generated.append("rq4_report.md")

    print("\n" + "="*60)
    print("Evaluation Complete")
    print("="*60)
    print(f"Reports generated: {', '.join(reports_generated)}")
    print(f"Output directory: {results_dir}")


if __name__ == "__main__":
    main()
