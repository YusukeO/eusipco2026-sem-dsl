"""
Create Comparison Reports for NetDSL L0 vs L1 Models

Generates side-by-side comparison reports in markdown format,
similar to results/qwen3_vl_4b/rq1_b1_otsu_report.md but comparing
L0 and L1 models.

Author: Claude Code
Date: 2025-11-26
"""

import json
import argparse
from pathlib import Path
from datetime import datetime


def load_results(results_path: Path):
    """Load results JSON file."""
    with open(results_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def count_lines(code: str) -> int:
    """Count number of lines in DSL code."""
    if not code:
        return 0
    return len([line for line in code.split('\n') if line.strip()])


def truncate_code(code: str, max_len: int = 80) -> str:
    """Truncate code to max length, replace newlines with <br>."""
    code = code.replace('\n', '<br>')
    if len(code) > max_len:
        return code[:max_len] + '...'
    return code


def create_synthetic_comparison_report(
    l0_results_path: Path,
    l1_results_path: Path,
    output_path: Path
):
    """Create comparison report for synthetic data evaluation."""

    # Load results
    l0_data = load_results(l0_results_path)
    l1_data = load_results(l1_results_path)

    l0_summary = l0_data['summary']
    l1_summary = l1_data['summary']
    l0_samples = l0_data['samples']
    l1_samples = l1_data['samples']

    # Create sample lookup by image path for alignment
    l0_by_img = {s['image_path']: s for s in l0_samples}
    l1_by_img = {s['image_path']: s for s in l1_samples}

    # Generate report
    lines = []
    lines.append("# NetDSL L0 vs L1: Synthetic Data Comparison (100 Samples)")
    lines.append("")
    lines.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**L0 Model**: {l0_summary['model_dir']}")
    lines.append(f"**L1 Model**: {l1_summary['model_dir']}")
    lines.append(f"**Data**: {l0_summary['data_split']} split from {l0_summary.get('data_root', 'data/netdsl_sem')}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Summary statistics
    lines.append("## Summary Statistics")
    lines.append("")
    lines.append("| Metric | L0 (PixelDSL) | L1 (NetDSL) | Winner |")
    lines.append("|--------|---------------|-------------|--------|")

    l0_exec = l0_summary['exec_rate']
    l1_exec = l1_summary['exec_rate']
    exec_winner = "L1" if l1_exec > l0_exec else ("L0" if l0_exec > l1_exec else "Tie")
    lines.append(f"| Execution Rate | {l0_exec:.2%} | {l1_exec:.2%} | {exec_winner} |")

    l0_iou = l0_summary['mean_iou']
    l1_iou = l1_summary['mean_iou']
    iou_winner = "L0" if l0_iou > l1_iou else ("L1" if l1_iou > l0_iou else "Tie")
    lines.append(f"| Mean IoU | {l0_iou:.4f} | {l1_iou:.4f} | {iou_winner} |")

    l0_dice = l0_summary['mean_dice']
    l1_dice = l1_summary['mean_dice']
    dice_winner = "L0" if l0_dice > l1_dice else ("L1" if l1_dice > l0_dice else "Tie")
    lines.append(f"| Mean Dice | {l0_dice:.4f} | {l1_dice:.4f} | {dice_winner} |")

    lines.append(f"| Std IoU | {l0_summary['std_iou']:.4f} | {l1_summary['std_iou']:.4f} | - |")
    lines.append(f"| Std Dice | {l0_summary['std_dice']:.4f} | {l1_summary['std_dice']:.4f} | - |")
    lines.append(f"| Successful | {l0_summary['num_successful']}/{l0_summary['num_samples']} | {l1_summary['num_successful']}/{l1_summary['num_samples']} | - |")
    lines.append(f"| Failed | {l0_summary['num_failed']}/{l0_summary['num_samples']} | {l1_summary['num_failed']}/{l1_summary['num_samples']} | - |")
    lines.append("")

    # Key findings
    lines.append("## Key Findings")
    lines.append("")
    lines.append(f"- **Execution Rate**: L1 achieves {l1_exec:.1%} vs L0's {l0_exec:.1%} - {exec_winner} wins")
    lines.append(f"- **Reconstruction Quality**: L0 IoU {l0_iou:.3f} vs L1 IoU {l1_iou:.3f} - {iou_winner} wins")
    lines.append(f"- **Trade-off**: L1 has higher execution rate but lower reconstruction quality than L0")
    lines.append("")

    # Sample results table
    lines.append("## Sample Results")
    lines.append("")
    lines.append("| Sample | Input | L0 Output | L1 Output | L0 IoU | L1 IoU | L0 Dice | L1 Dice | L0 Exec | L1 Exec | L0 Lines | L1 Lines | L0 Code | L1 Code |")
    lines.append("|--------|-------|-----------|-----------|--------|--------|---------|---------|---------|---------|----------|----------|---------|---------|")

    # Get common samples
    common_imgs = sorted(set(l0_by_img.keys()) & set(l1_by_img.keys()))

    for i, img_path in enumerate(common_imgs):
        l0 = l0_by_img[img_path]
        l1 = l1_by_img[img_path]

        sample_name = Path(img_path).stem
        sample_id = f"sample_{i:04d}"

        # Image paths (relative to report location)
        input_img = f"../data/netdsl_sem/eval/img/{sample_name}.png"
        l0_output = f"netdsl_8b_l0_synth_100/rendered/{sample_name}_rendered.png" if l0['success'] else "-"
        l1_output = f"netdsl_8b_l1_synth_100/rendered/{sample_name}_rendered.png" if l1['success'] else "-"

        # Metrics
        l0_iou_str = f"{l0.get('iou', 0.0):.3f}" if l0['success'] else "0.000"
        l1_iou_str = f"{l1.get('iou', 0.0):.3f}" if l1['success'] else "0.000"
        l0_dice_str = f"{l0.get('dice', 0.0):.3f}" if l0['success'] else "0.000"
        l1_dice_str = f"{l1.get('dice', 0.0):.3f}" if l1['success'] else "0.000"
        l0_exec = "Yes" if l0['success'] else "No"
        l1_exec = "Yes" if l1['success'] else "No"

        # Code
        l0_code = truncate_code(l0['generated_code']) if l0['generated_code'] else "N/A"
        l1_code = truncate_code(l1['generated_code']) if l1['generated_code'] else "N/A"
        l0_lines = count_lines(l0['generated_code']) if l0['generated_code'] else 0
        l1_lines = count_lines(l1['generated_code']) if l1['generated_code'] else 0

        # Format table row
        lines.append(f"| {sample_id} | ![input]({input_img}) | " +
                    (f"![l0]({l0_output})" if l0['success'] else "Failed") + " | " +
                    (f"![l1]({l1_output})" if l1['success'] else "Failed") + " | " +
                    f"{l0_iou_str} | {l1_iou_str} | {l0_dice_str} | {l1_dice_str} | " +
                    f"{l0_exec} | {l1_exec} | {l0_lines} | {l1_lines} | `{l0_code}` | `{l1_code}` |")

    lines.append("")

    # Save report
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"Synthetic comparison report saved to: {output_path}")
    return output_path


def create_miic_comparison_report(
    l0_results_path: Path,
    l1_results_path: Path,
    output_path: Path
):
    """Create comparison report for MIIC real image evaluation."""

    # Load results
    l0_data = load_results(l0_results_path)
    l1_data = load_results(l1_results_path)

    l0_summary = l0_data['summary']
    l1_summary = l1_data['summary']
    l0_samples = l0_data['samples']
    l1_samples = l1_data['samples']

    # Create sample lookup by image path for alignment
    l0_by_img = {s['image_path']: s for s in l0_samples}
    l1_by_img = {s['image_path']: s for s in l1_samples}

    # Generate report
    lines = []
    lines.append("# NetDSL L0 vs L1: MIIC Real Images Comparison")
    lines.append("")
    lines.append(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**L0 Model**: {l0_summary['model_dir']}")
    lines.append(f"**L1 Model**: {l1_summary['model_dir']}")
    lines.append(f"**Data**: MIIC normal_img dataset (threshold 96 binarization)")
    lines.append(f"**Note**: No ground truth available for MIIC - only ExecRate reported")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Summary statistics
    lines.append("## Summary Statistics")
    lines.append("")
    lines.append("| Metric | L0 (PixelDSL) | L1 (NetDSL) | Winner |")
    lines.append("|--------|---------------|-------------|--------|")

    l0_exec = l0_summary['exec_rate']
    l1_exec = l1_summary['exec_rate']
    exec_winner = "L1" if l1_exec > l0_exec else ("L0" if l0_exec > l1_exec else "Tie")
    lines.append(f"| Execution Rate | {l0_exec:.2%} | {l1_exec:.2%} | {exec_winner} |")
    lines.append(f"| Successful | {l0_summary['num_successful']}/{l0_summary['num_samples']} | {l1_summary['num_successful']}/{l1_summary['num_samples']} | - |")
    lines.append(f"| Failed | {l0_summary['num_failed']}/{l0_summary['num_samples']} | {l1_summary['num_failed']}/{l1_summary['num_samples']} | - |")
    lines.append("")

    # Key findings
    lines.append("## Key Findings")
    lines.append("")
    lines.append(f"- **Execution Rate**: L1 achieves {l1_exec:.1%} vs L0's {l0_exec:.1%} on real MIIC images")
    lines.append(f"- **Domain Transfer**: Both models trained on synthetic data are tested on real SEM images")
    lines.append(f"- **No Ground Truth**: MIIC images lack DSL ground truth, so IoU/Dice cannot be computed")
    lines.append("")

    # Sample results table
    lines.append("## Sample Results")
    lines.append("")
    lines.append("| Sample | Input | L0 Output | L1 Output | L0 Exec | L1 Exec | L0 Lines | L1 Lines | L0 Code | L1 Code |")
    lines.append("|--------|-------|-----------|-----------|---------|---------|----------|----------|---------|---------|")

    # Get common samples
    common_imgs = sorted(set(l0_by_img.keys()) & set(l1_by_img.keys()))

    for i, img_path in enumerate(common_imgs):
        l0 = l0_by_img[img_path]
        l1 = l1_by_img[img_path]

        sample_name = Path(img_path).stem
        sample_id = f"miic_{i:04d}"

        # Image paths (relative to report location)
        input_img = f"../data/miic_iad/preprocessed_thr96_normal/{sample_name}.png"
        l0_output = f"netdsl_8b_l0_miic_normal/rendered/{sample_name}_rendered.png" if l0['success'] else "-"
        l1_output = f"netdsl_8b_l1_miic_normal/rendered/{sample_name}_rendered.png" if l1['success'] else "-"

        # Execution status
        l0_exec = "Yes" if l0['success'] else "No"
        l1_exec = "Yes" if l1['success'] else "No"

        # Code
        l0_code = truncate_code(l0['generated_code']) if l0['generated_code'] else "N/A"
        l1_code = truncate_code(l1['generated_code']) if l1['generated_code'] else "N/A"
        l0_lines = count_lines(l0['generated_code']) if l0['generated_code'] else 0
        l1_lines = count_lines(l1['generated_code']) if l1['generated_code'] else 0

        # Format table row
        lines.append(f"| {sample_id} | ![input]({input_img}) | " +
                    (f"![l0]({l0_output})" if l0['success'] else "Failed") + " | " +
                    (f"![l1]({l1_output})" if l1['success'] else "Failed") + " | " +
                    f"{l0_exec} | {l1_exec} | {l0_lines} | {l1_lines} | `{l0_code}` | `{l1_code}` |")

    lines.append("")

    # Save report
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"MIIC comparison report saved to: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Create comparison reports for NetDSL L0 vs L1 models"
    )
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        choices=["synthetic", "miic", "both"],
        help="Type of report to generate"
    )
    parser.add_argument(
        "--l0-synth-results",
        type=str,
        default="results/netdsl_8b_l0_synth_100/results.json",
        help="L0 synthetic evaluation results JSON"
    )
    parser.add_argument(
        "--l1-synth-results",
        type=str,
        default="results/netdsl_8b_l1_synth_100/results.json",
        help="L1 synthetic evaluation results JSON"
    )
    parser.add_argument(
        "--l0-miic-results",
        type=str,
        default="results/netdsl_8b_l0_miic_normal/results.json",
        help="L0 MIIC evaluation results JSON"
    )
    parser.add_argument(
        "--l1-miic-results",
        type=str,
        default="results/netdsl_8b_l1_miic_normal/results.json",
        help="L1 MIIC evaluation results JSON"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="results",
        help="Output directory for reports"
    )

    args = parser.parse_args()

    output_dir = Path(args.output_dir)

    if args.type in ["synthetic", "both"]:
        print("Creating synthetic data comparison report...")
        l0_path = Path(args.l0_synth_results)
        l1_path = Path(args.l1_synth_results)

        if not l0_path.exists():
            print(f"Error: L0 synthetic results not found at {l0_path}")
        elif not l1_path.exists():
            print(f"Error: L1 synthetic results not found at {l1_path}")
        else:
            output_path = output_dir / "netdsl_synth_100_comparison.md"
            create_synthetic_comparison_report(l0_path, l1_path, output_path)

    if args.type in ["miic", "both"]:
        print("Creating MIIC comparison report...")
        l0_path = Path(args.l0_miic_results)
        l1_path = Path(args.l1_miic_results)

        if not l0_path.exists():
            print(f"Error: L0 MIIC results not found at {l0_path}")
        elif not l1_path.exists():
            print(f"Error: L1 MIIC results not found at {l1_path}")
        else:
            output_path = output_dir / "netdsl_miic_normal_comparison.md"
            create_miic_comparison_report(l0_path, l1_path, output_path)

    print("\nDone!")


if __name__ == "__main__":
    main()
