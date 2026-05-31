"""
Analyze NetDSL Code Statistics (RQ2-NetDSL)

Compare code statistics between NetDSL-L1 and PixelDSL-L0:
- Line counts, character counts, token counts
- Number of RECT/CIRCLE primitives in L0

Author: Claude Code
Date: 2025-11-24
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List
import numpy as np


def analyze_l1_file(l1_path: Path) -> Dict:
    """Analyze a NetDSL-L1 file."""
    content = l1_path.read_text(encoding="utf-8")
    lines = [l.strip() for l in content.splitlines() if l.strip() and not l.strip().startswith('#')]

    return {
        "lines": len(lines),
        "chars": len(content),
        "tokens": len(content.split())
    }


def analyze_l0_file(l0_path: Path) -> Dict:
    """Analyze a PixelDSL-L0 file."""
    content = l0_path.read_text(encoding="utf-8")
    lines = [l.strip() for l in content.splitlines() if l.strip() and not l.strip().startswith('#')]

    # Count RECT and CIRCLE lines
    n_rect = sum(1 for l in lines if l.startswith('RECT'))
    n_circle = sum(1 for l in lines if l.startswith('CIRCLE'))

    return {
        "lines": len(lines),
        "chars": len(content),
        "tokens": len(content.split()),
        "n_rect": n_rect,
        "n_circle": n_circle
    }


def analyze_split(data_root: Path, split: str) -> Dict:
    """
    Analyze code statistics for a split (train or eval).

    Args:
        data_root: Root directory (e.g., data/netdsl_sem)
        split: 'train' or 'eval'

    Returns:
        Statistics dictionary
    """
    split_dir = data_root / split
    l1_dir = split_dir / "l1"
    l0_dir = split_dir / "l0"

    l1_files = sorted(l1_dir.glob("*.l1"))
    l0_files = sorted(l0_dir.glob("*.l0"))

    print(f"Analyzing {split} split: {len(l1_files)} L1 files, {len(l0_files)} L0 files")

    # Collect statistics
    l1_stats = []
    l0_stats = []

    for l1_path, l0_path in zip(l1_files, l0_files):
        l1_stats.append(analyze_l1_file(l1_path))
        l0_stats.append(analyze_l0_file(l0_path))

    # Compute summary statistics
    def compute_summary(stats_list: List[Dict], prefix: str) -> Dict:
        summary = {}
        for key in ["lines", "chars", "tokens"]:
            values = [s[key] for s in stats_list]
            summary[f"{prefix}_mean_{key}"] = float(np.mean(values))
            summary[f"{prefix}_std_{key}"] = float(np.std(values))
            summary[f"{prefix}_min_{key}"] = int(np.min(values))
            summary[f"{prefix}_max_{key}"] = int(np.max(values))

        # L0-specific
        if prefix == "l0":
            for key in ["n_rect", "n_circle"]:
                values = [s[key] for s in stats_list]
                summary[f"{prefix}_mean_{key}"] = float(np.mean(values))
                summary[f"{prefix}_std_{key}"] = float(np.std(values))
                summary[f"{prefix}_min_{key}"] = int(np.min(values))
                summary[f"{prefix}_max_{key}"] = int(np.max(values))

        return summary

    summary = {
        "n_samples": len(l1_files),
        **compute_summary(l1_stats, "l1"),
        **compute_summary(l0_stats, "l0")
    }

    # Compression ratio: L1 vs L0
    l1_mean_lines = summary["l1_mean_lines"]
    l0_mean_lines = summary["l0_mean_lines"]
    summary["compression_ratio_lines"] = l0_mean_lines / l1_mean_lines if l1_mean_lines > 0 else 0

    l1_mean_chars = summary["l1_mean_chars"]
    l0_mean_chars = summary["l0_mean_chars"]
    summary["compression_ratio_chars"] = l0_mean_chars / l1_mean_chars if l1_mean_chars > 0 else 0

    return summary


def main():
    parser = argparse.ArgumentParser(
        description="Analyze NetDSL code statistics (RQ2-NetDSL)"
    )
    parser.add_argument(
        "--data-root",
        type=str,
        default="data/netdsl_sem",
        help="Root directory of NetDSL dataset (default: data/netdsl_sem)"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="results/netdsl_code_stats.json",
        help="Output JSON file (default: results/netdsl_code_stats.json)"
    )

    args = parser.parse_args()

    data_root = Path(args.data_root)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("NetDSL Code Statistics Analysis (RQ2-NetDSL)")
    print("=" * 60)
    print(f"Data root: {data_root}")
    print()

    # Analyze train and eval splits
    train_stats = analyze_split(data_root, "train")
    eval_stats = analyze_split(data_root, "eval")

    # Combine results
    results = {
        "train": train_stats,
        "eval": eval_stats,
        "overall": {
            "n_train": train_stats["n_samples"],
            "n_eval": eval_stats["n_samples"],
            "total_samples": train_stats["n_samples"] + eval_stats["n_samples"]
        }
    }

    # Save results
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print()
    print("=" * 60)
    print("Summary:")
    print(f"  Train samples: {train_stats['n_samples']}")
    print(f"  Eval samples: {eval_stats['n_samples']}")
    print()
    print(f"NetDSL-L1 (train):")
    print(f"  Mean lines: {train_stats['l1_mean_lines']:.1f} ± {train_stats['l1_std_lines']:.1f}")
    print(f"  Mean chars: {train_stats['l1_mean_chars']:.1f} ± {train_stats['l1_std_chars']:.1f}")
    print(f"  Mean tokens: {train_stats['l1_mean_tokens']:.1f} ± {train_stats['l1_std_tokens']:.1f}")
    print()
    print(f"PixelDSL-L0 (train):")
    print(f"  Mean lines: {train_stats['l0_mean_lines']:.1f} ± {train_stats['l0_std_lines']:.1f}")
    print(f"  Mean chars: {train_stats['l0_mean_chars']:.1f} ± {train_stats['l0_std_chars']:.1f}")
    print(f"  Mean tokens: {train_stats['l0_mean_tokens']:.1f} ± {train_stats['l0_std_tokens']:.1f}")
    print(f"  Mean RECTs: {train_stats['l0_mean_n_rect']:.1f} ± {train_stats['l0_std_n_rect']:.1f}")
    print(f"  Mean CIRCLEs: {train_stats['l0_mean_n_circle']:.1f} ± {train_stats['l0_std_n_circle']:.1f}")
    print()
    print(f"Compression ratio (L0/L1):")
    print(f"  Lines: {train_stats['compression_ratio_lines']:.2f}x")
    print(f"  Chars: {train_stats['compression_ratio_chars']:.2f}x")
    print()
    print(f"Results saved to: {output_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
