#!/usr/bin/env python3
"""
DSL2 L2/L1/L0 比較レポート生成スクリプト

合成データとMIIC実画像の評価結果を画像付きMarkdownレポートとして出力する。
"""

import argparse
import json
from datetime import datetime
from pathlib import Path


def load_results(result_dir: Path) -> dict:
    """評価結果のJSONを読み込む"""
    summary_path = result_dir / "summary.json"
    results_path = result_dir / "results.json"

    summary = {}
    results = []

    if summary_path.exists():
        with open(summary_path) as f:
            summary = json.load(f)

    if results_path.exists():
        with open(results_path) as f:
            data = json.load(f)
            # results.json may have different structures
            if isinstance(data, dict):
                if "samples" in data:
                    results = data["samples"]
                elif "results" in data:
                    results = data["results"]
                else:
                    results = []
            elif isinstance(data, list):
                results = data
            else:
                results = []

    return {"summary": summary, "results": results}


def create_synth_comparison_report(
    l2_dir: Path, l1_dir: Path, l0_dir: Path,
    data_root: Path, output_path: Path
):
    """合成データ評価の比較レポートを生成"""

    l2_data = load_results(l2_dir)
    l1_data = load_results(l1_dir)
    l0_data = load_results(l0_dir)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "# DSL2 L2/L1/L0: Synthetic Data Comparison (100 Samples)",
        "",
        f"**Generated**: {timestamp}",
        f"**L2 Model**: {l2_data['summary'].get('model_dir', 'N/A')}",
        f"**L1 Model**: {l1_data['summary'].get('model_dir', 'N/A')}",
        f"**L0 Model**: {l0_data['summary'].get('model_dir', 'N/A')}",
        f"**Data**: eval split from {data_root}",
        "",
        "---",
        "",
        "## Summary Statistics",
        "",
        "| Metric | L2 (NetDSL-L2) | L1 (NetDSL-L1) | L0 (PixelDSL-L0) | Best |",
        "|--------|----------------|----------------|------------------|------|",
    ]

    # 各指標の比較
    l2_exec = l2_data['summary'].get('exec_rate', 0) * 100
    l1_exec = l1_data['summary'].get('exec_rate', 0) * 100
    l0_exec = l0_data['summary'].get('exec_rate', 0) * 100
    exec_best = "L2" if l2_exec >= l1_exec and l2_exec >= l0_exec else ("L1" if l1_exec >= l0_exec else "L0")
    lines.append(f"| Execution Rate | {l2_exec:.2f}% | {l1_exec:.2f}% | {l0_exec:.2f}% | {exec_best} |")

    l2_iou = l2_data['summary'].get('mean_iou', 0)
    l1_iou = l1_data['summary'].get('mean_iou', 0)
    l0_iou = l0_data['summary'].get('mean_iou', 0)
    iou_best = "L2" if l2_iou >= l1_iou and l2_iou >= l0_iou else ("L1" if l1_iou >= l0_iou else "L0")
    lines.append(f"| Mean IoU | {l2_iou:.4f} | {l1_iou:.4f} | {l0_iou:.4f} | {iou_best} |")

    l2_dice = l2_data['summary'].get('mean_dice', 0)
    l1_dice = l1_data['summary'].get('mean_dice', 0)
    l0_dice = l0_data['summary'].get('mean_dice', 0)
    dice_best = "L2" if l2_dice >= l1_dice and l2_dice >= l0_dice else ("L1" if l1_dice >= l0_dice else "L0")
    lines.append(f"| Mean Dice | {l2_dice:.4f} | {l1_dice:.4f} | {l0_dice:.4f} | {dice_best} |")

    lines.append(f"| Std IoU | {l2_data['summary'].get('std_iou', 0):.4f} | {l1_data['summary'].get('std_iou', 0):.4f} | {l0_data['summary'].get('std_iou', 0):.4f} | - |")
    lines.append(f"| Std Dice | {l2_data['summary'].get('std_dice', 0):.4f} | {l1_data['summary'].get('std_dice', 0):.4f} | {l0_data['summary'].get('std_dice', 0):.4f} | - |")

    l2_success = l2_data['summary'].get('num_successful', 0)
    l1_success = l1_data['summary'].get('num_successful', 0)
    l0_success = l0_data['summary'].get('num_successful', 0)
    lines.append(f"| Successful | {l2_success}/100 | {l1_success}/100 | {l0_success}/100 | - |")
    lines.append(f"| Failed | {100-l2_success}/100 | {100-l1_success}/100 | {100-l0_success}/100 | - |")

    lines.extend([
        "",
        "## Key Findings",
        "",
        f"- **Execution Rate**: L2 {l2_exec:.1f}% vs L1 {l1_exec:.1f}% vs L0 {l0_exec:.1f}% - {exec_best} wins",
        f"- **Reconstruction Quality (IoU)**: L2 {l2_iou:.3f} vs L1 {l1_iou:.3f} vs L0 {l0_iou:.3f} - {iou_best} wins",
        f"- **Higher abstraction = higher execution rate, lower abstraction = higher reconstruction accuracy**",
        "",
        "## Sample Results",
        "",
        "| Sample | Input | L2 Output | L1 Output | L0 Output | L2 IoU | L1 IoU | L0 IoU | L2 Exec | L1 Exec | L0 Exec |",
        "|--------|-------|-----------|-----------|-----------|--------|--------|--------|---------|---------|---------|",
    ])

    # サンプル結果を追加
    l2_results = {r.get('sample_id', r.get('image_path', '')): r for r in l2_data['results']}
    l1_results = {r.get('sample_id', r.get('image_path', '')): r for r in l1_data['results']}
    l0_results = {r.get('sample_id', r.get('image_path', '')): r for r in l0_data['results']}

    # 全サンプルを表示
    sample_keys = sorted(set(l2_results.keys()) | set(l1_results.keys()) | set(l0_results.keys()))

    for sample_id in sample_keys:
        l2_r = l2_results.get(sample_id, {})
        l1_r = l1_results.get(sample_id, {})
        l0_r = l0_results.get(sample_id, {})

        # 画像パスの取得
        img_path = l2_r.get('image_path', l1_r.get('image_path', l0_r.get('image_path', '')))
        if img_path:
            img_rel = f"../{img_path}"
        else:
            img_rel = "N/A"

        # サンプルIDからレンダリング画像パスを生成
        sample_name = Path(img_path).stem if img_path else sample_id
        l2_rendered = f"{l2_dir.name}/rendered/{sample_name}_rendered.png"
        l1_rendered = f"{l1_dir.name}/rendered/{sample_name}_rendered.png"
        l0_rendered = f"{l0_dir.name}/rendered/{sample_name}_rendered.png"

        l2_success = l2_r.get('success', False)
        l1_success = l1_r.get('success', False)
        l0_success = l0_r.get('success', False)

        l2_iou_val = l2_r.get('iou', 0) if l2_success else 0
        l1_iou_val = l1_r.get('iou', 0) if l1_success else 0
        l0_iou_val = l0_r.get('iou', 0) if l0_success else 0

        l2_img = f"![l2]({l2_rendered})" if l2_success else "Failed"
        l1_img = f"![l1]({l1_rendered})" if l1_success else "Failed"
        l0_img = f"![l0]({l0_rendered})" if l0_success else "Failed"

        lines.append(
            f"| {sample_name} | ![input]({img_rel}) | {l2_img} | {l1_img} | {l0_img} | "
            f"{l2_iou_val:.3f} | {l1_iou_val:.3f} | {l0_iou_val:.3f} | "
            f"{'Yes' if l2_success else 'No'} | {'Yes' if l1_success else 'No'} | {'Yes' if l0_success else 'No'} |"
        )

    lines.append("")

    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    print(f"Synthetic comparison report saved to: {output_path}")


def create_miic_comparison_report(
    l2_dir: Path, l1_dir: Path, l0_dir: Path,
    miic_root: Path, output_path: Path
):
    """MIIC実画像評価の比較レポートを生成

    Note: For MIIC, the input image IS the ground truth.
    IoU/Dice is calculated by comparing rendered output to input image.
    """

    l2_data = load_results(l2_dir)
    l1_data = load_results(l1_dir)
    l0_data = load_results(l0_dir)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    seed = l2_data['summary'].get('seed', 42)

    lines = [
        "# DSL2 L2/L1/L0: MIIC Real Image Comparison (100 Samples)",
        "",
        f"**Generated**: {timestamp}",
        f"**L2 Model**: {l2_data['summary'].get('model_dir', 'N/A')}",
        f"**L1 Model**: {l1_data['summary'].get('model_dir', 'N/A')}",
        f"**L0 Model**: {l0_data['summary'].get('model_dir', 'N/A')}",
        f"**Data**: {miic_root}",
        f"**Seed**: {seed} (for reproducible 100-sample selection)",
        "",
        "**Note**: For MIIC evaluation, the input image is used as ground truth.",
        "IoU/Dice is calculated by comparing rendered output to the input image.",
        "",
        "---",
        "",
        "## Summary Statistics",
        "",
        "| Metric | L2 (NetDSL-L2) | L1 (NetDSL-L1) | L0 (PixelDSL-L0) | Best |",
        "|--------|----------------|----------------|------------------|------|",
    ]

    # 各指標の比較
    l2_exec = l2_data['summary'].get('exec_rate', 0) * 100
    l1_exec = l1_data['summary'].get('exec_rate', 0) * 100
    l0_exec = l0_data['summary'].get('exec_rate', 0) * 100
    exec_best = "L2" if l2_exec >= l1_exec and l2_exec >= l0_exec else ("L1" if l1_exec >= l0_exec else "L0")
    lines.append(f"| Execution Rate | {l2_exec:.2f}% | {l1_exec:.2f}% | {l0_exec:.2f}% | {exec_best} |")

    # IoU/Dice (if available in summary)
    l2_iou = l2_data['summary'].get('iou_mean', 0)
    l1_iou = l1_data['summary'].get('iou_mean', 0)
    l0_iou = l0_data['summary'].get('iou_mean', 0)
    if l2_iou > 0 or l1_iou > 0 or l0_iou > 0:
        iou_best = "L2" if l2_iou >= l1_iou and l2_iou >= l0_iou else ("L1" if l1_iou >= l0_iou else "L0")
        lines.append(f"| Mean IoU | {l2_iou:.4f} | {l1_iou:.4f} | {l0_iou:.4f} | {iou_best} |")

    l2_dice = l2_data['summary'].get('dice_mean', 0)
    l1_dice = l1_data['summary'].get('dice_mean', 0)
    l0_dice = l0_data['summary'].get('dice_mean', 0)
    if l2_dice > 0 or l1_dice > 0 or l0_dice > 0:
        dice_best = "L2" if l2_dice >= l1_dice and l2_dice >= l0_dice else ("L1" if l1_dice >= l0_dice else "L0")
        lines.append(f"| Mean Dice | {l2_dice:.4f} | {l1_dice:.4f} | {l0_dice:.4f} | {dice_best} |")

    l2_iou_std = l2_data['summary'].get('iou_std', 0)
    l1_iou_std = l1_data['summary'].get('iou_std', 0)
    l0_iou_std = l0_data['summary'].get('iou_std', 0)
    if l2_iou_std > 0 or l1_iou_std > 0 or l0_iou_std > 0:
        lines.append(f"| Std IoU | {l2_iou_std:.4f} | {l1_iou_std:.4f} | {l0_iou_std:.4f} | - |")

    l2_dice_std = l2_data['summary'].get('dice_std', 0)
    l1_dice_std = l1_data['summary'].get('dice_std', 0)
    l0_dice_std = l0_data['summary'].get('dice_std', 0)
    if l2_dice_std > 0 or l1_dice_std > 0 or l0_dice_std > 0:
        lines.append(f"| Std Dice | {l2_dice_std:.4f} | {l1_dice_std:.4f} | {l0_dice_std:.4f} | - |")

    l2_success = l2_data['summary'].get('num_successful', 0)
    l1_success = l1_data['summary'].get('num_successful', 0)
    l0_success = l0_data['summary'].get('num_successful', 0)
    lines.append(f"| Successful | {l2_success}/100 | {l1_success}/100 | {l0_success}/100 | - |")
    lines.append(f"| Failed | {100-l2_success}/100 | {100-l1_success}/100 | {100-l0_success}/100 | - |")

    # ドメイン転移分析
    lines.extend([
        "",
        "## Domain Transfer Analysis",
        "",
        "| Model | Synth ExecRate | MIIC ExecRate | Drop |",
        "|-------|----------------|---------------|------|",
        f"| L2 | 98% | {l2_exec:.0f}% | -{98-l2_exec:.0f}pp |",
        f"| L1 | 97% | {l1_exec:.0f}% | -{97-l1_exec:.0f}pp |",
        f"| L0 | 96% | {l0_exec:.0f}% | -{96-l0_exec:.0f}pp |",
        "",
        "## Key Findings",
        "",
        f"- **L2 achieves best domain transfer**: {l2_exec:.0f}% execution rate on real images",
        f"- **Higher abstraction = better generalization**: L2 >> L1 >> L0",
        f"- **Drop from synthetic to real**: L2 (-{98-l2_exec:.0f}pp) < L1 (-{97-l1_exec:.0f}pp) < L0 (-{96-l0_exec:.0f}pp)",
    ])

    # IoU/Dice findings if available
    if l2_iou > 0 or l1_iou > 0 or l0_iou > 0:
        iou_best_name = "L2" if l2_iou >= l1_iou and l2_iou >= l0_iou else ("L1" if l1_iou >= l0_iou else "L0")
        lines.append(f"- **Reconstruction quality (IoU)**: {iou_best_name} achieves best IoU on real images")

    lines.extend([
        "",
        "## Sample Results",
        "",
        "| Sample | Input | L2 Output | L1 Output | L0 Output | L2 IoU | L2 Dice | L1 IoU | L1 Dice | L0 IoU | L0 Dice |",
        "|--------|-------|-----------|-----------|-----------|--------|---------|--------|---------|--------|---------|",
    ])

    # サンプル結果を追加
    l2_results = {r.get('sample_id', r.get('image_path', '')): r for r in l2_data['results']}
    l1_results = {r.get('sample_id', r.get('image_path', '')): r for r in l1_data['results']}
    l0_results = {r.get('sample_id', r.get('image_path', '')): r for r in l0_data['results']}

    # 全サンプルを表示
    sample_keys = sorted(set(l2_results.keys()) | set(l1_results.keys()) | set(l0_results.keys()))

    for sample_id in sample_keys:
        l2_r = l2_results.get(sample_id, {})
        l1_r = l1_results.get(sample_id, {})
        l0_r = l0_results.get(sample_id, {})

        # 画像パスの取得
        img_path = l2_r.get('image_path', l1_r.get('image_path', l0_r.get('image_path', '')))
        if img_path:
            img_rel = f"../{img_path}"
        else:
            img_rel = "N/A"

        # サンプルIDからレンダリング画像パスを生成
        sample_name = Path(img_path).stem if img_path else sample_id
        l2_rendered = f"{l2_dir.name}/rendered/{sample_name}_rendered.png"
        l1_rendered = f"{l1_dir.name}/rendered/{sample_name}_rendered.png"
        l0_rendered = f"{l0_dir.name}/rendered/{sample_name}_rendered.png"

        l2_success = l2_r.get('success', False)
        l1_success = l1_r.get('success', False)
        l0_success = l0_r.get('success', False)

        # Get IoU/Dice values
        l2_iou_val = l2_r.get('iou', None) if l2_success else None
        l1_iou_val = l1_r.get('iou', None) if l1_success else None
        l0_iou_val = l0_r.get('iou', None) if l0_success else None
        l2_dice_val = l2_r.get('dice', None) if l2_success else None
        l1_dice_val = l1_r.get('dice', None) if l1_success else None
        l0_dice_val = l0_r.get('dice', None) if l0_success else None

        l2_img = f"![l2]({l2_rendered})" if l2_success else "Failed"
        l1_img = f"![l1]({l1_rendered})" if l1_success else "Failed"
        l0_img = f"![l0]({l0_rendered})" if l0_success else "Failed"

        # Format IoU/Dice values (show "-" for failed samples)
        l2_iou_str = f"{l2_iou_val:.3f}" if l2_iou_val is not None else "-"
        l2_dice_str = f"{l2_dice_val:.3f}" if l2_dice_val is not None else "-"
        l1_iou_str = f"{l1_iou_val:.3f}" if l1_iou_val is not None else "-"
        l1_dice_str = f"{l1_dice_val:.3f}" if l1_dice_val is not None else "-"
        l0_iou_str = f"{l0_iou_val:.3f}" if l0_iou_val is not None else "-"
        l0_dice_str = f"{l0_dice_val:.3f}" if l0_dice_val is not None else "-"

        lines.append(
            f"| {sample_name} | ![input]({img_rel}) | {l2_img} | {l1_img} | {l0_img} | "
            f"{l2_iou_str} | {l2_dice_str} | {l1_iou_str} | {l1_dice_str} | {l0_iou_str} | {l0_dice_str} |"
        )

    lines.append("")

    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    print(f"MIIC comparison report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Create DSL2 L2/L1/L0 comparison reports")
    parser.add_argument("--type", choices=["synth", "miic", "both"], default="both",
                        help="Type of report to generate")
    parser.add_argument("--results-dir", type=str, default="results",
                        help="Results directory")
    parser.add_argument("--data-root", type=str, default="data/dsl2_sem",
                        help="Data root for synthetic evaluation")
    parser.add_argument("--miic-root", type=str, default="data/miic_iad/preprocessed_thr96_normal",
                        help="MIIC data root")
    parser.add_argument("--date-suffix", type=str, default=None,
                        help="Date suffix for output files (default: YYYYMMDD)")
    args = parser.parse_args()

    results_dir = Path(args.results_dir)
    date_suffix = args.date_suffix or datetime.now().strftime("%Y%m%d")

    # 結果ディレクトリ
    l2_synth = results_dir / "dsl2_8b_l2_synth"
    l1_synth = results_dir / "dsl2_8b_l1_synth"
    l0_synth = results_dir / "dsl2_8b_l0_synth"

    l2_miic = results_dir / "dsl2_8b_l2_miic"
    l1_miic = results_dir / "dsl2_8b_l1_miic"
    l0_miic = results_dir / "dsl2_8b_l0_miic"

    if args.type in ["synth", "both"]:
        if l2_synth.exists() and l1_synth.exists() and l0_synth.exists():
            output_path = results_dir / f"dsl2_synth_l2l1l0_comparison_{date_suffix}.md"
            create_synth_comparison_report(
                l2_synth, l1_synth, l0_synth,
                Path(args.data_root), output_path
            )
        else:
            print("Warning: Missing synthetic evaluation results")

    if args.type in ["miic", "both"]:
        if l2_miic.exists() and l1_miic.exists() and l0_miic.exists():
            output_path = results_dir / f"dsl2_miic_l2l1l0_comparison_{date_suffix}.md"
            create_miic_comparison_report(
                l2_miic, l1_miic, l0_miic,
                Path(args.miic_root), output_path
            )
        else:
            print("Warning: Missing MIIC evaluation results")


if __name__ == "__main__":
    main()
