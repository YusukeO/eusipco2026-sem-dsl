#!/usr/bin/env python3
"""
DSL2 Dataset Generation Script

Generates 3 types of circuit patterns:
- Vertical stripe: 1,000 train + 16 eval
- Horizontal line: 300 train + 5 eval
- Manhattan: 5,000 train + 79 eval

Total: 6,300 train + 100 eval = 6,400 samples

Author: Claude Code
Date: 2025-12-02
"""

from __future__ import annotations
import argparse
import json
import random
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Tuple, Optional, Dict

from PIL import Image, ImageDraw


# ============================================================
# L0 Renderer & L1/L2 Conversion (self-contained)
# ============================================================

def render_program_L0(source: str) -> Image.Image:
    """Render L0 program to 2-bit image"""
    lines = []
    for raw in source.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        lines.append(line)

    canvas_w = canvas_h = None
    rects = []
    circles = []

    for line in lines:
        toks = line.split()
        op = toks[0].upper()
        if op == "CANVAS":
            canvas_w, canvas_h = int(toks[1]), int(toks[2])
        elif op == "RECT":
            x, y, w, h = map(int, toks[1:5])
            rects.append((x, y, w, h))
        elif op == "CIRCLE":
            cx, cy, r = map(int, toks[1:4])
            circles.append((cx, cy, r))
        else:
            raise ValueError(f"Unknown L0 op: {op}")

    if canvas_w is None:
        raise ValueError("L0 program must start with CANVAS")

    img = Image.new("L", (canvas_w, canvas_h), 0)
    draw = ImageDraw.Draw(img)
    for x, y, w, h in rects:
        draw.rectangle((x, y, x + w - 1, y + h - 1), fill=255)
    for cx, cy, r in circles:
        draw.ellipse((cx - r, cy - r, cx + r - 1, cy + r - 1), fill=255)
    return img


def lower_l1_to_l0(source_l1: str) -> str:
    """Convert L1 to L0"""
    out_lines = []
    current_width = 10  # default

    for raw in source_l1.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        toks = line.split()
        cmd = toks[0].upper()

        if cmd == "CANVAS":
            out_lines.append(line)
        elif cmd == "SETW":
            current_width = int(toks[1])
        elif cmd == "HSTRIPE":
            x0, x1, y = map(int, toks[1:4])
            x_min = min(x0, x1)
            width = abs(x1 - x0)
            y_top = y - current_width // 2
            out_lines.append(f"RECT {x_min} {y_top} {width} {current_width}")
        elif cmd == "VSTRIPE":
            x, y0, y1 = map(int, toks[1:4])
            y_min = min(y0, y1)
            height = abs(y1 - y0)
            x_left = x - current_width // 2
            out_lines.append(f"RECT {x_left} {y_min} {current_width} {height}")
        elif cmd == "HSTRIPE_ARRAY":
            y0, n, pitch, x0, length = map(int, toks[1:6])
            for i in range(n):
                y = y0 + i * pitch
                y_top = y - current_width // 2
                out_lines.append(f"RECT {x0} {y_top} {length} {current_width}")
        elif cmd == "VSTRIPE_ARRAY":
            x0, n, pitch, y0, length = map(int, toks[1:6])
            for i in range(n):
                x = x0 + i * pitch
                x_left = x - current_width // 2
                out_lines.append(f"RECT {x_left} {y0} {current_width} {length}")
        elif cmd == "WIRE":
            x = int(toks[1])
            y = int(toks[2])
            seg_tokens = toks[3:]
            for d, s_str in zip(seg_tokens[0::2], seg_tokens[1::2]):
                s = int(s_str)
                if d.upper() == "H":
                    x2, y2 = x + s, y
                    x_min = min(x, x2)
                    width = abs(s)
                    y_top = y - current_width // 2
                    out_lines.append(f"RECT {x_min} {y_top} {width} {current_width}")
                else:
                    x2, y2 = x, y + s
                    y_min = min(y, y2)
                    height = abs(y2 - y)
                    x_left = x - current_width // 2
                    out_lines.append(f"RECT {x_left} {y_min} {current_width} {height}")
                x, y = x2, y2
        elif cmd == "DOGBONE_H":
            x0, x1, y = map(int, toks[1:4])
            x_min = min(x0, x1)
            width = abs(x1 - x0)
            y_top = y - current_width // 2
            out_lines.append(f"RECT {x_min} {y_top} {width} {current_width}")
        elif cmd == "DOGBONE_V":
            x, y0, y1 = map(int, toks[1:4])
            y_min = min(y0, y1)
            height = abs(y1 - y0)
            x_left = x - current_width // 2
            out_lines.append(f"RECT {x_left} {y_min} {current_width} {height}")
        elif cmd == "VIA":
            x, y, r = map(int, toks[1:4])
            out_lines.append(f"CIRCLE {x} {y} {r}")
        else:
            raise ValueError(f"Unknown L1 command: {cmd}")

    return "\n".join(out_lines)


def translate_l2_to_l1(src: str) -> str:
    """Convert L2 to L1"""
    out_lines = []

    for raw in src.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        toks = line.split()
        cmd = toks[0].upper()

        if cmd in ("CANVAS", "VIA"):
            out_lines.append(line)
            continue

        if cmd == "HBUS2":
            y0, n, pitch, x0, length, base_w = map(int, toks[1:7])
            out_lines.append(f"SETW {base_w}")
            out_lines.append(f"HSTRIPE_ARRAY {y0} {n} {pitch} {x0} {length}")
            continue

        if cmd == "WIRE2":
            x0 = int(toks[1])
            y0 = int(toks[2])
            base_w = int(toks[3])
            cap_s_len = int(toks[4])
            cap_s_w = int(toks[5])
            cap_e_len = int(toks[6])
            cap_e_w = int(toks[7])

            seg_tokens = toks[8:]
            segments = []
            i = 0
            while i + 1 < len(seg_tokens):
                d = seg_tokens[i].upper()
                s = int(seg_tokens[i + 1])
                segments.append((d, s))
                i += 2

            if segments:
                out_lines.append(f"SETW {base_w}")
                seg_str = " ".join(f"{d} {s}" for d, s in segments)
                out_lines.append(f"WIRE {x0} {y0} {seg_str}")

            x, y = x0, y0
            for d, s in segments:
                if d == "H":
                    x += s
                else:
                    y += s
            x_end, y_end = x, y

            if cap_s_len > 0 and segments:
                d1, s1 = segments[0]
                out_lines.append(f"SETW {cap_s_w}")
                if d1 == "H":
                    if s1 > 0:
                        x_a, x_b = x0, x0 + cap_s_len
                    else:
                        x_a, x_b = x0 - cap_s_len, x0
                    out_lines.append(f"DOGBONE_H {x_a} {x_b} {y0}")
                else:
                    if s1 > 0:
                        y_a, y_b = y0, y0 + cap_s_len
                    else:
                        y_a, y_b = y0 - cap_s_len, y0
                    out_lines.append(f"DOGBONE_V {x0} {y_a} {y_b}")

            if cap_e_len > 0 and segments:
                dk, sk = segments[-1]
                out_lines.append(f"SETW {cap_e_w}")
                if dk == "H":
                    if sk > 0:
                        x_a, x_b = x_end - cap_e_len, x_end
                    else:
                        x_a, x_b = x_end, x_end + cap_e_len
                    out_lines.append(f"DOGBONE_H {x_a} {x_b} {y_end}")
                else:
                    if sk > 0:
                        y_a, y_b = y_end - cap_e_len, y_end
                    else:
                        y_a, y_b = y_end, y_end + cap_e_len
                    out_lines.append(f"DOGBONE_V {x_end} {y_a} {y_b}")
            continue

        raise ValueError(f"Unknown L2 command: {cmd}")

    return "\n".join(out_lines)


def render_from_l2(src_l2: str) -> Tuple[Image.Image, str, str]:
    """Render L2 to image, returning (img, l1_src, l0_src)"""
    src_l1 = translate_l2_to_l1(src_l2)
    src_l0 = lower_l1_to_l0(src_l1)
    img = render_program_L0(src_l0)
    return img, src_l1, src_l0


# ============================================================
# Pattern 1: Vertical Stripe
# ============================================================

@dataclass
class VerticalStripeParams:
    base_w: int = 11
    cap_w: int = 16
    cap_len: int = 44
    dot_radius: int = 8
    n_regions: int = 12
    prob_wire: float = 0.7
    p_stop: float = 0.25
    p_resume: float = 0.5
    min_wire_columns: int = 4
    W: int = 256
    H: int = 256


def generate_vertical_stripe_l2(
    params: VerticalStripeParams,
    rng: random.Random,
    left_margin: Optional[int] = None,
) -> str:
    W, H = params.W, params.H
    n_regions = params.n_regions

    lines = [f"CANVAS {W} {H}"]

    pitch = W // n_regions
    max_margin = max(0, pitch - params.cap_w - 2)
    if left_margin is None:
        left_margin = rng.randint(0, max_margin) if max_margin > 0 else 0

    expected_wires = int(round(params.prob_wire * n_regions))
    n_wire = max(params.min_wire_columns, expected_wires)
    n_wire = min(n_wire, n_regions)
    wire_indices = set(rng.sample(range(n_regions), n_wire))

    for idx in range(n_regions):
        cx = left_margin + idx * pitch + pitch // 2
        cx = min(cx, W - params.cap_w // 2 - 1)

        if idx in wire_indices:
            # Vertical wire
            base_w = params.base_w
            cap_w = params.cap_w
            cap_len = params.cap_len
            y0 = 0

            if rng.random() >= params.p_stop:
                # Pass-through line (no cap)
                lines.append(f"WIRE2 {cx} {y0} {base_w}  0 0  0 0  V {H}")
            else:
                # Stop midway
                min_end_y = cap_len + 4
                max_end_y = H - (cap_len + base_w + 4)
                if max_end_y <= min_end_y:
                    max_end_y = H - 20
                if max_end_y <= min_end_y:
                    end_y = H // 2
                else:
                    end_y = rng.randint(min_end_y, max_end_y)

                seg_len1 = max(1, end_y - y0)
                lines.append(f"WIRE2 {cx} {y0} {base_w}  0 0  {cap_len} {cap_w}  V {seg_len1}")

                if rng.random() < params.p_resume:
                    gap = base_w
                    start2_y = end_y + gap
                    if start2_y < H - 5:
                        seg_len2 = H - start2_y
                        if seg_len2 > 0:
                            lines.append(f"WIRE2 {cx} {start2_y} {base_w}  {cap_len} {cap_w}  0 0  V {seg_len2}")
        else:
            # Dots (VIA)
            r = params.dot_radius
            y_margin = r + 2
            n = rng.randint(1, 3)
            for _ in range(n):
                y = rng.randint(y_margin, H - y_margin)
                lines.append(f"VIA {cx} {y} {r}")

    return "\n".join(lines)


# ============================================================
# Pattern 2: Horizontal Line
# ============================================================

@dataclass
class HorizontalLineParams:
    line_width: int = 11
    n_bands: int = 11
    p_no_line: float = 0.2
    line_length: int = 256  # Full width
    W: int = 256
    H: int = 256


def generate_horizontal_lines_l2(
    params: HorizontalLineParams,
    rng: random.Random,
) -> str:
    W, H = params.W, params.H
    line_length = params.line_length
    line_width = params.line_width

    pitch = H // (params.n_bands + 1)
    centers = [pitch * (i + 1) for i in range(params.n_bands)]

    lines = [f"CANVAS {W} {H}"]

    for y in centers:
        if rng.random() < params.p_no_line:
            continue
        # Edge to edge, no cap
        lines.append(f"WIRE2 0 {y} {line_width}  0 0  0 0  H {line_length}")

    return "\n".join(lines)


# ============================================================
# Pattern 3: Manhattan
# ============================================================

@dataclass
class ManhattanParams:
    base_width: int = 8
    cap_width: int = 12
    cap_length: int = 24
    num_lanes: int = 16
    lane_spacing: int = 16
    p_bend: float = 2/3
    p_stop_after_first: float = 2/3
    max_jump_lanes: int = 4
    W: int = 256
    H: int = 256


class ManhattanGenerator:
    def __init__(self, params: ManhattanParams, rng: random.Random):
        self.params = params
        self.rng = rng
        self.W = params.W
        self.H = params.H
        self.lane_centers = [12 + params.lane_spacing * i for i in range(params.num_lanes)]
        self.banned: Dict[int, List[Tuple[int, int]]] = {i: [] for i in range(params.num_lanes)}

    def clamp(self, a: int, lo: int, hi: int) -> int:
        return max(lo, min(hi, a))

    def add_ban_interval(self, lane: int, center_x: int, margin: int = 2):
        half = self.params.base_width // 2 + margin
        a = self.clamp(center_x - half, 0, self.W - 1)
        b = self.clamp(center_x + half, 0, self.W - 1)
        self.banned[lane].append((a, b))

    def normalize_intervals(self, intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        if not intervals:
            return []
        intervals = sorted(intervals)
        merged = [list(intervals[0])]
        for a, b in intervals[1:]:
            la, lb = merged[-1]
            if a <= lb + 1:
                merged[-1][1] = max(lb, b)
            else:
                merged.append([a, b])
        return [tuple(x) for x in merged]

    def horizontal_limit(self, x0: int, direction: int, lane: int, margin: int = 2) -> Tuple[int, bool]:
        intervals = self.normalize_intervals(self.banned[lane])
        if direction > 0:
            boundary = self.W - 1
            ban_stop = None
            for a, b in intervals:
                if b <= x0 + margin:
                    continue
                if a > x0 + margin:
                    ban_stop = a
                    break
            if ban_stop is None:
                return boundary, True
            else:
                return max(x0 + 1, ban_stop - margin), False
        else:
            boundary = 0
            ban_stop = None
            for a, b in reversed(intervals):
                if a >= x0 - margin:
                    continue
                if b < x0 - margin:
                    ban_stop = b
                    break
            if ban_stop is None:
                return boundary, True
            else:
                return min(x0 - 1, ban_stop + margin), False

    def generate_wire(self, lane: int, start_side: str) -> Optional[Tuple[Tuple[int, int], List[Tuple[str, int]], int]]:
        params = self.params
        rng = self.rng

        if start_side == "left":
            x0 = 0
            direction = +1
        else:
            x0 = self.W - 1
            direction = -1

        y0 = self.lane_centers[lane]
        segments: List[Tuple[str, int]] = []

        x_limit, can_exit = self.horizontal_limit(x0, direction, lane)
        length_available = abs(x_limit - x0)
        if length_available <= 1:
            return None

        will_bend = rng.random() < params.p_bend

        if not will_bend:
            min_len = 40
            if length_available <= min_len:
                x_end = x_limit
            else:
                step = rng.randint(min_len, length_available)
                x_end = x0 + direction * step
                if can_exit and rng.random() < 0.5:
                    x_end = x_limit
            h_len = x_end - x0
            if h_len != 0:
                segments.append(("H", h_len))
            return (x0, y0), segments, params.base_width

        min_before_bend = 25
        if length_available <= min_before_bend + 5:
            bend_len = length_available
        else:
            max_bend = max(min_before_bend, length_available - 20)
            bend_len = rng.randint(min_before_bend, max_bend)

        x_b = x0 + direction * bend_len
        segments.append(("H", direction * bend_len))

        possible_dirs = []
        if lane > 0:
            possible_dirs.append(-1)
        if lane < params.num_lanes - 1:
            possible_dirs.append(+1)
        if not possible_dirs:
            return (x0, y0), segments, params.base_width

        sign_v = rng.choice(possible_dirs)
        max_possible = lane if sign_v < 0 else params.num_lanes - 1 - lane
        max_possible = min(max_possible, params.max_jump_lanes)
        if max_possible <= 0:
            return (x0, y0), segments, params.base_width

        next_lane = lane + sign_v
        dy = self.lane_centers[next_lane] - self.lane_centers[lane]
        segments.append(("V", dy))
        for l in range(min(lane, next_lane), max(lane, next_lane) + 1):
            self.add_ban_interval(l, x_b)

        current_lane = next_lane

        if rng.random() < params.p_stop_after_first:
            return (x0, y0), segments, params.base_width

        if rng.random() < 0.5:
            x_limit2, can_exit2 = self.horizontal_limit(x_b, direction, current_lane)
            length2 = abs(x_limit2 - x_b)
            if length2 > 10:
                h_len2 = rng.randint(10, length2)
                if can_exit2 and rng.random() < 0.5:
                    h_len2 = length2
                segments.append(("H", direction * h_len2))
        else:
            lanes_moved = 1
            while lanes_moved < params.max_jump_lanes:
                next_lane2 = current_lane + sign_v
                if next_lane2 < 0 or next_lane2 >= params.num_lanes:
                    break
                dy2 = self.lane_centers[next_lane2] - self.lane_centers[current_lane]
                segments.append(("V", dy2))
                for l in range(min(current_lane, next_lane2), max(current_lane, next_lane2) + 1):
                    self.add_ban_interval(l, x_b)
                current_lane = next_lane2
                lanes_moved += 1

                if rng.random() < 0.5:
                    x_limit3, can_exit3 = self.horizontal_limit(x_b, direction, current_lane)
                    length3 = abs(x_limit3 - x_b)
                    if length3 > 10:
                        h_len3 = rng.randint(10, length3)
                        segments.append(("H", direction * h_len3))
                    break

        return (x0, y0), segments, params.base_width

    def generate(self) -> str:
        params = self.params
        rng = self.rng

        lines = [f"CANVAS {self.W} {self.H}"]

        lane_order = list(range(params.num_lanes))
        rng.shuffle(lane_order)

        for lane in lane_order:
            start_side = "left" if rng.random() < 0.5 else "right"
            result = self.generate_wire(lane, start_side)
            if result is None:
                continue

            (x0, y0), segments, base_w = result
            if not segments:
                continue

            x, y = x0, y0
            for d, s in segments:
                if d == "H":
                    x += s
                else:
                    y += s
            x_end, y_end = x, y

            cap_s_len = 0
            cap_s_w = 0

            is_on_border = (x_end <= 0 or x_end >= self.W - 1 or
                            y_end <= 0 or y_end >= self.H - 1)
            if is_on_border:
                cap_e_len = 0
                cap_e_w = 0
            else:
                cap_e_len = params.cap_length
                cap_e_w = params.cap_width

            seg_str = " ".join(f"{d} {s}" for d, s in segments)
            lines.append(
                f"WIRE2 {x0} {y0} {base_w}  {cap_s_len} {cap_s_w}  {cap_e_len} {cap_e_w}  {seg_str}"
            )

        return "\n".join(lines)


def generate_manhattan_l2(params: ManhattanParams, rng: random.Random) -> str:
    generator = ManhattanGenerator(params, rng)
    return generator.generate()


# ============================================================
# Dataset Generation Main
# ============================================================

def save_sample(
    output_dir: Path,
    pattern_name: str,
    split: str,
    idx: int,
    l2_src: str,
):
    """Save one sample (png + l2/l1/l0.dsl)"""
    base = f"{pattern_name}_{split}_{idx:05d}"

    img, l1_src, l0_src = render_from_l2(l2_src)

    img.save(output_dir / f"{base}.png")
    (output_dir / f"{base}_l2.dsl").write_text(l2_src, encoding="utf-8")
    (output_dir / f"{base}_l1.dsl").write_text(l1_src, encoding="utf-8")
    (output_dir / f"{base}_l0.dsl").write_text(l0_src, encoding="utf-8")


def generate_dataset(
    output_root: str = "data/dsl2_sem",
    seed: int = 42,
):
    """Generate full dataset"""
    root = Path(output_root)

    for split in ["train", "eval"]:
        for pattern in ["vertical_stripe", "horizontal_line", "manhattan"]:
            (root / split / pattern).mkdir(parents=True, exist_ok=True)

    rng = random.Random(seed)

    metadata = {
        "seed": seed,
        "patterns": {},
    }

    # === Vertical Stripe ===
    print("Generating vertical stripe pattern...")
    v_params = VerticalStripeParams()
    metadata["patterns"]["vertical_stripe"] = {
        "train": 1000,
        "eval": 16,
        "params": asdict(v_params),
    }

    for i in range(1000):
        left_margin = (i * 10) // 1000
        l2_src = generate_vertical_stripe_l2(v_params, rng, left_margin=left_margin)
        save_sample(root / "train" / "vertical_stripe", "vertical", "train", i, l2_src)
        if (i + 1) % 100 == 0:
            print(f"  vertical train: {i + 1}/1000")

    for i in range(16):
        l2_src = generate_vertical_stripe_l2(v_params, rng)
        save_sample(root / "eval" / "vertical_stripe", "vertical", "eval", i, l2_src)
    print("  vertical eval: 16/16")

    # === Horizontal Line ===
    print("Generating horizontal line pattern...")
    h_params = HorizontalLineParams()
    metadata["patterns"]["horizontal_line"] = {
        "train": 300,
        "eval": 5,
        "params": asdict(h_params),
    }

    for i in range(300):
        l2_src = generate_horizontal_lines_l2(h_params, rng)
        save_sample(root / "train" / "horizontal_line", "horizontal", "train", i, l2_src)
        if (i + 1) % 50 == 0:
            print(f"  horizontal train: {i + 1}/300")

    for i in range(5):
        l2_src = generate_horizontal_lines_l2(h_params, rng)
        save_sample(root / "eval" / "horizontal_line", "horizontal", "eval", i, l2_src)
    print("  horizontal eval: 5/5")

    # === Manhattan ===
    print("Generating manhattan pattern...")
    m_params = ManhattanParams()
    metadata["patterns"]["manhattan"] = {
        "train": 5000,
        "eval": 79,
        "params": asdict(m_params),
    }

    for i in range(5000):
        l2_src = generate_manhattan_l2(m_params, rng)
        save_sample(root / "train" / "manhattan", "manhattan", "train", i, l2_src)
        if (i + 1) % 500 == 0:
            print(f"  manhattan train: {i + 1}/5000")

    for i in range(79):
        l2_src = generate_manhattan_l2(m_params, rng)
        save_sample(root / "eval" / "manhattan", "manhattan", "eval", i, l2_src)
    print("  manhattan eval: 79/79")

    (root / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    print(f"\nDataset generation complete!")
    print(f"Output directory: {root.absolute()}")
    print(f"Total samples: 6,300 (train) + 100 (eval) = 6,400")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate DSL2 dataset")
    parser.add_argument("--out-root", type=str, default="data/dsl2_sem",
                        help="Output root directory")
    parser.add_argument("--seed", type=int, default=42,
                        help="Random seed")
    args = parser.parse_args()

    generate_dataset(output_root=args.out_root, seed=args.seed)
