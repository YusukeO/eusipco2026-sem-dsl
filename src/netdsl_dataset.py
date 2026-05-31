"""
NetDSL Synthetic Dataset Generator

Generates synthetic NetDSL-L1/L0 programs and their corresponding images.

Pattern families:
- F1: Horizontal stripes (real3 style)
- F2: Vertical fins with gaps and end caps (real1,4 style)
- F3: Manhattan routing with end caps (real2,5,6 style)

Author: Claude Code
Date: 2025-11-24
"""

import argparse
import random
from pathlib import Path
from typing import Tuple

from src.netdsl_runtime import lower_netdsl_to_L0, render_program_L0

# Common parameters
CANVAS_W = 256
CANVAS_H = 256
MARGIN = 12
MIN_SEG_LEN = 20


def gen_train_horizontal_stripes(rng: random.Random) -> str:
    """
    F1: Horizontal stripe array (real3 style).

    Regular horizontal stripes extending from edge to edge.
    No DOGBONEs since lines extend to canvas edges.
    """
    base_w = rng.randint(9, 13)
    pitch = rng.randint(base_w + 4, base_w * 3)
    n = rng.randint(4, 9)
    y0 = rng.randint(10, 40)

    return "\n".join([
        f"CANVAS {CANVAS_W} {CANVAS_H}",
        f"SETW {base_w}",
        f"HSTRIPE_ARRAY {y0} {n} {pitch} 0 {CANVAS_W}",
    ])


def gen_train_vertical_fins_with_gaps(rng: random.Random) -> str:
    """
    F2: Vertical fins with gaps and end caps (real1,4 style).

    Multiple vertical stripes with:
    - Some extending full height
    - Some with gaps in the middle
    - Some stopping partway
    - DOGBONE_V on interior endpoints only
    """
    base_w = rng.randint(9, 13)
    thick_w = base_w + rng.randint(2, 4)
    n_fins = rng.randint(5, 9)

    # Determine pitch that fits in canvas
    pitch_min = base_w + 2
    pitch_max = max(pitch_min, base_w * 3)
    pitch = pitch_min
    for _ in range(50):
        p = rng.randint(pitch_min, pitch_max)
        total_span = (n_fins - 1) * p
        if total_span <= CANVAS_W - 40:
            pitch = p
            break

    total_span = (n_fins - 1) * pitch
    x0 = rng.randint(20, CANVAS_W - 20 - total_span)

    lines = [f"CANVAS {CANVAS_W} {CANVAS_H}", f"SETW {base_w}"]
    segments = []  # Store (x, y0, y1) for later dogbone processing

    for i in range(n_fins):
        x = x0 + i * pitch
        r = rng.random()

        if r < 0.3:
            # Full length
            segs = [(0, CANVAS_H)]
        elif r < 0.6:
            # Top edge, bottom interior
            y1 = rng.randint(CANVAS_H // 2, CANVAS_H - 40)
            segs = [(0, y1)]
        elif r < 0.9:
            # Top interior, bottom edge
            y0_seg = rng.randint(40, CANVAS_H // 2)
            segs = [(y0_seg, CANVAS_H)]
        else:
            # Floating segment
            y0_seg = rng.randint(40, CANVAS_H // 2)
            y1_seg = rng.randint(y0_seg + 20, CANVAS_H - 40)
            segs = [(y0_seg, y1_seg)]

        # Sometimes add middle gap
        if rng.random() < 0.2:
            mid1 = rng.randint(40, CANVAS_H // 2)
            mid2 = rng.randint(mid1 + 20, CANVAS_H - 40)
            segs = [(0, mid1), (mid2, CANVAS_H)]

        for y0_seg, y1_seg in segs:
            lines.append(f"VSTRIPE {x} {y0_seg} {y1_seg}")
            segments.append((x, y0_seg, y1_seg))

    # Add DOGBONEs to interior endpoints only
    lines.append(f"SETW {thick_w}")
    for x, y0_seg, y1_seg in segments:
        seg_len = y1_seg - y0_seg
        if seg_len <= 4:
            continue
        cap_len = min(seg_len, max(8, min(seg_len // 3, 60)))

        # Top end cap (if y0 > 0, meaning interior)
        if y0_seg > 0:
            y1_cap = min(y0_seg + cap_len, y1_seg)
            lines.append(f"DOGBONE_V {x} {y0_seg} {y1_cap}")

        # Bottom end cap (if y1 < H-1, meaning interior)
        if y1_seg < CANVAS_H - 1:
            y0_cap = max(y1_seg - cap_len, y0_seg)
            lines.append(f"DOGBONE_V {x} {y0_cap} {y1_seg}")

    lines.append(f"SETW {base_w}")
    return "\n".join(lines)


def gen_manhattan_nets_with_caps(rng: random.Random) -> str:
    """
    F3: Manhattan routing with end caps (real2,5,6 style).

    Multi-segment wires with:
    - Start points often at canvas edges
    - 2-3 segments (H-V-H pattern typical)
    - DOGBONE on interior endpoints with 70-90% probability
    """
    base_w = rng.randint(7, 10)
    thick_w = base_w + rng.randint(2, 4)
    pitch = rng.randint(base_w * 2, base_w * 3)

    # Create y track positions
    y_positions = []
    y = MARGIN
    while y < CANVAS_H - MARGIN:
        y_positions.append(y)
        y += pitch

    def interior(x, y):
        """Check if point is in canvas interior."""
        return 0 < x < CANVAS_W - 1 and 0 < y < CANVAS_H - 1

    def cap_len(x0, y0, x1, y1):
        """Calculate cap length for a segment."""
        length = abs(x1 - x0) + abs(y1 - y0)
        if length < MIN_SEG_LEN:
            return 0
        return min(length, max(10, min(length // 3, 60)))

    lines = [f"CANVAS {CANVAS_W} {CANVAS_H}", f"SETW {base_w}"]
    n_wires = rng.randint(max(3, len(y_positions) // 2),
                          max(4, len(y_positions) * 2))

    for _ in range(n_wires):
        # Starting point: 70% from edge, 30% interior
        if rng.random() < 0.7:
            side = rng.choice(["L", "R"])
            y0 = rng.choice(y_positions) if y_positions else CANVAS_H // 2
            x0 = 0 if side == "L" else CANVAS_W - 1
        else:
            x0 = rng.randint(MARGIN, CANVAS_W - 1 - MARGIN)
            y0 = rng.choice(y_positions) if y_positions else CANVAS_H // 2

        dirs, steps, segs = [], [], []
        x, y_cur = x0, y0

        # Segment 1: Horizontal (always)
        if rng.random() < 0.5:
            h_dir = +1
            max_len = CANVAS_W - MARGIN - x
        else:
            h_dir = -1
            max_len = x - MARGIN

        if max_len < MIN_SEG_LEN:
            continue

        L1 = rng.randint(MIN_SEG_LEN, max_len)
        dirs.append("H")
        steps.append(h_dir * L1)
        x2, y2 = x + h_dir * L1, y_cur
        segs.append((x, y_cur, x2, y2))
        x, y_cur = x2, y2

        # Segment 2: Vertical (optional, 70%)
        if rng.random() < 0.7:
            up_max = y_cur - MARGIN
            down_max = CANVAS_H - MARGIN - y_cur
            choices = []
            if up_max >= MIN_SEG_LEN:
                choices.append((-1, up_max))
            if down_max >= MIN_SEG_LEN:
                choices.append((+1, down_max))

            if choices:
                v_dir, avail = rng.choice(choices)
                L2 = rng.randint(MIN_SEG_LEN, avail)
                dirs.append("V")
                steps.append(v_dir * L2)
                x2, y2 = x, y_cur + v_dir * L2
                segs.append((x, y_cur, x2, y2))
                x, y_cur = x2, y2

        # Segment 3: Horizontal (optional, 70%)
        if rng.random() < 0.7:
            max_right = CANVAS_W - MARGIN - x
            max_left = x - MARGIN
            choices2 = []
            if max_right >= MIN_SEG_LEN:
                choices2.append((+1, max_right))
            if max_left >= MIN_SEG_LEN:
                choices2.append((-1, max_left))

            if choices2:
                h_dir2, avail2 = rng.choice(choices2)
                L3 = rng.randint(MIN_SEG_LEN, avail2)
                dirs.append("H")
                steps.append(h_dir2 * L3)
                x2, y2 = x + h_dir2 * L3, y_cur
                segs.append((x, y_cur, x2, y2))
                x, y_cur = x2, y2

        if not segs:
            continue

        # Write WIRE command
        seg_tokens = " ".join(f"{d} {s}" for d, s in zip(dirs, steps))
        lines.append(f"SETW {base_w}")
        lines.append(f"WIRE {x0} {y0} {seg_tokens}")

        # Add end caps to interior endpoints
        start_x, start_y = segs[0][0], segs[0][1]
        end_x, end_y = segs[-1][2], segs[-1][3]

        lines.append(f"SETW {thick_w}")

        # Start cap (70% probability if interior)
        if interior(start_x, start_y) and rng.random() < 0.7:
            sx0, sy0, sx1, sy1 = segs[0]
            c = cap_len(sx0, sy0, sx1, sy1)
            if c > 0:
                if sy0 == sy1:  # Horizontal segment
                    xa = min(sx0, sx1)
                    xb = xa + c
                    xa = max(xa, min(sx0, sx1))
                    xb = min(xb, max(sx0, sx1))
                    lines.append(f"DOGBONE_H {xa} {xb} {sy0}")
                else:  # Vertical segment
                    ya = min(sy0, sy1)
                    yb = ya + c
                    ya = max(ya, min(sy0, sy1))
                    yb = min(yb, max(sy0, sy1))
                    lines.append(f"DOGBONE_V {sx0} {ya} {yb}")

        # End cap (90% probability if interior)
        if interior(end_x, end_y) and rng.random() < 0.9:
            ex0, ey0, ex1, ey1 = segs[-1]
            c = cap_len(ex0, ey0, ex1, ey1)
            if c > 0:
                if ey0 == ey1:  # Horizontal segment
                    xa = max(ex0, ex1) - c
                    xb = max(ex0, ex1)
                    xa = max(xa, min(ex0, ex1))
                    xb = min(xb, max(ex0, ex1))
                    lines.append(f"DOGBONE_H {xa} {xb} {ey1}")
                else:  # Vertical segment
                    ya = max(ey0, ey1) - c
                    yb = max(ey0, ey1)
                    ya = max(ya, min(ey0, ey1))
                    yb = min(yb, max(ey0, ey1))
                    lines.append(f"DOGBONE_V {ex1} {ya} {yb}")

    lines.append(f"SETW {base_w}")
    return "\n".join(lines)


def gen_random_train_program(rng: random.Random) -> str:
    """
    Generate a random training program by selecting from pattern families.

    Weights: stripes (25%), vertical_fins (35%), manhattan (40%)
    """
    choice = rng.choices(
        population=["stripes", "vertical_fins", "manhattan"],
        weights=[0.25, 0.35, 0.40],
        k=1,
    )[0]

    if choice == "stripes":
        return gen_train_horizontal_stripes(rng)
    elif choice == "vertical_fins":
        return gen_train_vertical_fins_with_gaps(rng)
    else:
        return gen_manhattan_nets_with_caps(rng)


def generate_split(out_root: Path, num_samples: int, seed: int = 0):
    """
    Generate a train or eval split of NetDSL data.

    Args:
        out_root: Root directory for this split (e.g., data/netdsl_sem/train)
        num_samples: Number of samples to generate
        seed: Random seed
    """
    rng = random.Random(seed)

    img_dir = out_root / "img"
    l1_dir = out_root / "l1"
    l0_dir = out_root / "l0"

    img_dir.mkdir(parents=True, exist_ok=True)
    l1_dir.mkdir(parents=True, exist_ok=True)
    l0_dir.mkdir(parents=True, exist_ok=True)

    print(f"Generating {num_samples} samples in {out_root}...")

    for idx in range(num_samples):
        if (idx + 1) % 100 == 0 or idx == 0:
            print(f"  Progress: {idx + 1}/{num_samples}")

        try:
            # Generate L1 program
            src_l1 = gen_random_train_program(rng)

            # Lower to L0
            src_l0 = lower_netdsl_to_L0(src_l1)

            # Render image
            img = render_program_L0(src_l0)

            # Save files
            base = f"sample_{idx:06d}"
            (l1_dir / f"{base}.l1").write_text(src_l1, encoding="utf-8")
            (l0_dir / f"{base}.l0").write_text(src_l0, encoding="utf-8")
            img.save(img_dir / f"{base}.png")

        except Exception as e:
            print(f"  Warning: Failed to generate sample {idx}: {e}")
            continue

    print(f"Done! Generated {num_samples} samples.")


def generate_train_eval(root: Path,
                        n_train: int = 10000,
                        n_eval: int = 1000,
                        seed_train: int = 0,
                        seed_eval: int = 1):
    """
    Generate both train and eval splits.

    Args:
        root: Root directory (e.g., data/netdsl_sem)
        n_train: Number of training samples
        n_eval: Number of evaluation samples
        seed_train: Random seed for training data
        seed_eval: Random seed for evaluation data
    """
    print("=" * 60)
    print("NetDSL Synthetic Dataset Generation")
    print("=" * 60)

    generate_split(root / "train", n_train, seed_train)
    generate_split(root / "eval", n_eval, seed_eval)

    print("\n" + "=" * 60)
    print(f"Generated train: {n_train} samples, eval: {n_eval} samples")
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Generate NetDSL synthetic dataset (L1/L0 + images)"
    )
    parser.add_argument(
        "--out-root",
        type=str,
        default="data/netdsl_sem",
        help="Output root directory (default: data/netdsl_sem)"
    )
    parser.add_argument(
        "--num-train",
        type=int,
        default=10000,
        help="Number of training samples (default: 10000)"
    )
    parser.add_argument(
        "--num-eval",
        type=int,
        default=1000,
        help="Number of evaluation samples (default: 1000)"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=0,
        help="Base random seed (train=seed, eval=seed+1) (default: 0)"
    )

    args = parser.parse_args()

    root = Path(args.out_root)
    generate_train_eval(
        root,
        n_train=args.num_train,
        n_eval=args.num_eval,
        seed_train=args.seed,
        seed_eval=args.seed + 1
    )


if __name__ == "__main__":
    main()
