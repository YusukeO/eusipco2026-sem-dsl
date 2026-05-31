"""
Prepare NetDSL SFT Dataset for LLaMA-Factory

Creates Alpaca+images format JSON files for:
- NetDSL-L1 (high-level wiring DSL)
- PixelDSL-L0 (low-level primitives)

Author: Claude Code
Date: 2025-11-24
"""

import argparse
import json
from pathlib import Path
from typing import List, Dict


def prepare_split_dataset(
    data_root: Path,
    split: str = "train",
    dsl_level: str = "l1"
) -> List[Dict]:
    """
    Prepare dataset from a specific split (train or eval).

    Args:
        data_root: Root directory (e.g., data/netdsl_sem)
        split: 'train' or 'eval'
        dsl_level: 'l1' or 'l0'

    Returns:
        List of Alpaca+images format dictionaries
    """
    split_dir = data_root / split
    img_dir = split_dir / "img"
    dsl_dir = split_dir / dsl_level

    if not img_dir.exists():
        raise FileNotFoundError(f"Image directory not found: {img_dir}")
    if not dsl_dir.exists():
        raise FileNotFoundError(f"DSL directory not found: {dsl_dir}")

    # Get all DSL files
    dsl_files = sorted(dsl_dir.glob(f"*.{dsl_level}"))
    print(f"Found {len(dsl_files)} {dsl_level.upper()} files in {split} split")

    # Instruction text
    if dsl_level == "l1":
        instruction = (
            "You are given a binary SEM-like image. "
            "Generate the NetDSL-L1 program that reproduces this image.\n<image>"
        )
    else:  # l0
        instruction = (
            "You are given a binary SEM-like image. "
            "Generate the PixelDSL-L0 program (CANVAS/RECT/CIRCLE only) "
            "that reproduces this image.\n<image>"
        )

    dataset = []
    for dsl_path in dsl_files:
        # Get corresponding image path
        base_name = dsl_path.stem  # e.g., "sample_000123"
        img_path = img_dir / f"{base_name}.png"

        if not img_path.exists():
            print(f"Warning: Image not found for {dsl_path.name}, skipping")
            continue

        # Read DSL code
        dsl_code = dsl_path.read_text(encoding="utf-8").strip()

        # Create Alpaca+images entry
        entry = {
            "instruction": instruction,
            "input": "",
            "output": dsl_code,
            "images": [str(img_path)]
        }
        dataset.append(entry)

    print(f"Created {len(dataset)} entries from {split} split")
    return dataset


def main():
    parser = argparse.ArgumentParser(
        description="Prepare NetDSL SFT dataset in Alpaca+images format"
    )
    parser.add_argument(
        "--data-root",
        type=str,
        default="data/netdsl_sem",
        help="Root directory of NetDSL dataset (default: data/netdsl_sem)"
    )
    parser.add_argument(
        "--out-dir",
        type=str,
        default="data/llamafactory",
        help="Output directory for JSON files (default: data/llamafactory)"
    )
    parser.add_argument(
        "--split",
        type=str,
        default="train",
        choices=["train", "eval"],
        help="Which split to use (default: train)"
    )

    args = parser.parse_args()

    data_root = Path(args.data_root)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("NetDSL SFT Dataset Preparation")
    print("=" * 60)
    print(f"Data root: {data_root}")
    print(f"Split: {args.split}")
    print(f"Output dir: {out_dir}")
    print()

    # Generate L1 dataset
    print("Processing NetDSL-L1...")
    l1_dataset = prepare_split_dataset(data_root, args.split, "l1")
    l1_output = out_dir / "netdsl_l1_alpaca.json"
    with open(l1_output, "w", encoding="utf-8") as f:
        json.dump(l1_dataset, f, indent=2, ensure_ascii=False)
    print(f"Saved L1 dataset to: {l1_output}")
    print()

    # Generate L0 dataset
    print("Processing PixelDSL-L0...")
    l0_dataset = prepare_split_dataset(data_root, args.split, "l0")
    l0_output = out_dir / "netdsl_l0_alpaca.json"
    with open(l0_output, "w", encoding="utf-8") as f:
        json.dump(l0_dataset, f, indent=2, ensure_ascii=False)
    print(f"Saved L0 dataset to: {l0_output}")
    print()

    print("=" * 60)
    print("Summary:")
    print(f"  NetDSL-L1: {len(l1_dataset)} samples -> {l1_output}")
    print(f"  PixelDSL-L0: {len(l0_dataset)} samples -> {l0_output}")
    print("=" * 60)


if __name__ == "__main__":
    main()
