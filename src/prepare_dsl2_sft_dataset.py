#!/usr/bin/env python3
"""
Generate LLaMA-Factory SFT datasets for DSL2/DSL1/DSL0 from dsl2_sem data.

Outputs:
  - dsl2_alpaca.json (L2 code)
  - dsl2_l1_alpaca.json (L1 code, for same images)
  - dsl2_l0_alpaca.json (L0 code, for same images)

Author: Claude Code
Date: 2025-12-02
Updated: 2025-12-07 - Added DSL syntax to prompts
"""

import argparse
import json
from pathlib import Path

# DSL L2 syntax explanation (NetDSL-L2)
L2_INSTRUCTION = """You are given a binary SEM-like image. Generate the NetDSL-L2 program that reproduces this image.

NetDSL-L2 Syntax:
- CANVAS W H: Set canvas size (256x256)
- WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments: Manhattan wiring with optional dogbone caps
  - x0, y0: start position
  - base_w: line width
  - cap_s_len, cap_s_w: start cap length and width (0 for none)
  - cap_e_len, cap_e_w: end cap length and width (0 for none)
  - segments: H length or V length sequence
- VIA x y r: Circle at (x,y) with radius r

<image>"""

# DSL L1 syntax explanation (NetDSL-L1)
L1_INSTRUCTION = """You are given a binary SEM-like image. Generate the NetDSL-L1 program that reproduces this image.

NetDSL-L1 Syntax:
- CANVAS W H: Set canvas size
- SETW w: Set line width to w pixels
- HSTRIPE x0 x1 y: Horizontal stripe from x0 to x1 at y
- VSTRIPE x y0 y1: Vertical stripe from y0 to y1 at x
- WIRE x0 y0 d1 s1 [d2 s2 ...]: Manhattan wire (H/V segments)
- DOGBONE_H x0 x1 y: Horizontal dogbone cap
- DOGBONE_V x y0 y1: Vertical dogbone cap
- VIA x y r: Circle at (x,y) with radius r

<image>"""

# DSL L0 syntax explanation (PixelDSL-L0)
L0_INSTRUCTION = """You are given a binary SEM-like image. Generate the PixelDSL-L0 program that reproduces this image.

PixelDSL-L0 Syntax:
- CANVAS W H: Set canvas size (256x256)
- RECT x y w h: Draw filled white rectangle at (x,y) with width w and height h
- CIRCLE cx cy r: Draw filled white circle at center (cx,cy) with radius r

<image>"""


def prepare_sft_datasets(data_root: str, out_dir: str):
    """Generate all three SFT datasets from DSL2 data."""
    root = Path(data_root)
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    l2_samples = []
    l1_samples = []
    l0_samples = []

    for pattern in ["vertical_stripe", "horizontal_line", "manhattan"]:
        pattern_dir = root / "train" / pattern
        if not pattern_dir.exists():
            continue

        for png_file in sorted(pattern_dir.glob("*.png")):
            # Derive DSL file names from PNG name
            base_name = png_file.stem  # e.g., "vertical_train_00000"
            l2_file = pattern_dir / f"{base_name}_l2.dsl"
            l1_file = pattern_dir / f"{base_name}_l1.dsl"
            l0_file = pattern_dir / f"{base_name}_l0.dsl"

            if not l2_file.exists() or not l1_file.exists() or not l0_file.exists():
                continue

            l2_code = l2_file.read_text(encoding="utf-8")
            l1_code = l1_file.read_text(encoding="utf-8")
            l0_code = l0_file.read_text(encoding="utf-8")

            img_path = str(png_file)

            # L2 sample
            l2_samples.append({
                "instruction": L2_INSTRUCTION,
                "input": "",
                "output": l2_code,
                "images": [img_path]
            })

            # L1 sample
            l1_samples.append({
                "instruction": L1_INSTRUCTION,
                "input": "",
                "output": l1_code,
                "images": [img_path]
            })

            # L0 sample
            l0_samples.append({
                "instruction": L0_INSTRUCTION,
                "input": "",
                "output": l0_code,
                "images": [img_path]
            })

    # Write L2 dataset
    l2_output = out_path / "dsl2_alpaca.json"
    l2_output.write_text(json.dumps(l2_samples, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Generated {len(l2_samples)} L2 samples -> {l2_output}")

    # Write L1 dataset
    l1_output = out_path / "dsl2_l1_alpaca.json"
    l1_output.write_text(json.dumps(l1_samples, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Generated {len(l1_samples)} L1 samples -> {l1_output}")

    # Write L0 dataset
    l0_output = out_path / "dsl2_l0_alpaca.json"
    l0_output.write_text(json.dumps(l0_samples, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Generated {len(l0_samples)} L0 samples -> {l0_output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate DSL2 SFT datasets")
    parser.add_argument("--data-root", type=str, required=True,
                        help="Path to DSL2 dataset root (e.g., data/dsl2_sem)")
    parser.add_argument("--out-dir", type=str, required=True,
                        help="Output directory for JSON files (e.g., data/llamafactory)")
    args = parser.parse_args()

    prepare_sft_datasets(args.data_root, args.out_dir)
