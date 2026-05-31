import math
import random
from pathlib import Path

from src.pattern_dsl import render_program


CANVAS_W = 256
CANVAS_H = 256


class Counter:
    def __init__(self):
        self.n = 0

    def next(self) -> int:
        self.n += 1
        return self.n


def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)


# ------------------------
# Chapter 1A: 1D line/space
# ------------------------
def gen_ch1A_line_array_programs(out_root: Path, rng: random.Random):
    """
    1D line/space パターン (LINE_ARRAY) を
    パラメータ格子×ランダム配置で生成する。
    """
    out_dir_img = out_root / "ch1A_line_array" / "img"
    out_dir_dsl = out_root / "ch1A_line_array" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    widths = [2, 4, 6, 8, 10]
    space_factors = [0.5, 1.0, 2.0, 3.0]
    orientations = ["H", "V"]
    n_lines_list = [2, 4, 6]
    length_factors = [0.5, 0.75, 1.0]
    replicates = 5  # 各パラメタセットにつき 5 枚（位置だけ変える）

    for width in widths:
        for sf in space_factors:
            space = max(1, int(round(width * sf)))
            pitch = width + space
            for orient in orientations:
                for n_lines in n_lines_list:
                    total_span = n_lines * pitch
                    if orient == "H":
                        if total_span >= CANVAS_H:
                            continue
                        max_y0 = CANVAS_H - total_span - 1
                        axis_len = CANVAS_W
                    else:
                        if total_span >= CANVAS_W:
                            continue
                        max_y0 = CANVAS_W - total_span - 1
                        axis_len = CANVAS_H

                    for lf in length_factors:
                        length = int(axis_len * lf)
                        length = min(length, axis_len - 20)  # 端に余白 10px
                        if length <= 10:
                            continue

                        for _ in range(replicates):
                            if orient == "H":
                                x0 = rng.randint(0, CANVAS_W - length - 1)
                                y0 = rng.randint(0, max_y0)
                            else:
                                x0 = rng.randint(0, max_y0)
                                y0 = rng.randint(0, CANVAS_H - length - 1)

                            dsl_lines = [
                                f"CANVAS {CANVAS_W} {CANVAS_H}",
                                f"LINE_ARRAY {x0} {y0} {orient} {length} {n_lines} {pitch} {width}",
                            ]
                            dsl_src = "\n".join(dsl_lines)

                            idx = counter.next()
                            base = f"ch1A_{idx:06d}"
                            (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                            img = render_program(dsl_src)
                            img.save(out_dir_img / f"{base}.png")


# ------------------------
# Chapter 1B: H+V グリッド
# ------------------------
def gen_ch1B_grid_programs(out_root: Path, rng: random.Random):
    """
    H + V のクロスハッチグリッド。
    """
    out_dir_img = out_root / "ch1B_grid" / "img"
    out_dir_dsl = out_root / "ch1B_grid" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    widths = [2, 4, 6, 8]
    space_factors_x = [1.0, 2.0, 3.0]
    space_factors_y = [1.0, 2.0, 3.0]
    n_lines_x_list = [2, 4, 6]
    n_lines_y_list = [2, 4, 6]
    length_factors = [0.5, 1.0]
    replicates = 3

    for width in widths:
        for sfx in space_factors_x:
            space_x = max(1, int(round(width * sfx)))
            pitch_x = width + space_x
            for sfy in space_factors_y:
                space_y = max(1, int(round(width * sfy)))
                pitch_y = width + space_y

                for n_lines_x in n_lines_x_list:
                    total_span_x = n_lines_x * pitch_x
                    if total_span_x >= CANVAS_H:
                        continue

                    for n_lines_y in n_lines_y_list:
                        total_span_y = n_lines_y * pitch_y
                        if total_span_y >= CANVAS_W:
                            continue

                        for lf in length_factors:
                            length_h = int(CANVAS_W * lf)
                            length_h = min(length_h, CANVAS_W - 20)
                            length_v = int(CANVAS_H * lf)
                            length_v = min(length_v, CANVAS_H - 20)
                            if length_h <= 10 or length_v <= 10:
                                continue

                            for _ in range(replicates):
                                x0 = rng.randint(0, CANVAS_W - length_h - 1)
                                y0 = rng.randint(0, CANVAS_H - total_span_x - 1)

                                x1 = rng.randint(0, CANVAS_W - total_span_y - 1)
                                y1 = rng.randint(0, CANVAS_H - length_v - 1)

                                dsl_lines = [
                                    f"CANVAS {CANVAS_W} {CANVAS_H}",
                                    f"LINE_ARRAY {x0} {y0} H {length_h} {n_lines_x} {pitch_x} {width}",
                                    f"LINE_ARRAY {x1} {y1} V {length_v} {n_lines_y} {pitch_y} {width}",
                                ]
                                dsl_src = "\n".join(dsl_lines)

                                idx = counter.next()
                                base = f"ch1B_{idx:06d}"
                                (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                                img = render_program(dsl_src)
                                img.save(out_dir_img / f"{base}.png")


# ------------------------
# Chapter 2: VIA / contact 配列
# ------------------------
def gen_ch2_via_array_programs(out_root: Path, rng: random.Random):
    """
    VIA_ARRAY パターン（shape, size, pitch, array size を格子状にサンプル）。
    """
    out_dir_img = out_root / "ch2_via_array" / "img"
    out_dir_dsl = out_root / "ch2_via_array" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    shapes = ["SQUARE", "CIRCLE"]
    sizes = [2, 3, 4, 5, 6, 8, 10]
    pitch_factors_x = [2.0, 3.0, 4.0]
    pitch_factors_y = [2.0, 3.0, 4.0]
    nx_list = [2, 4, 6]
    ny_list = [2, 4, 6]
    replicates = 3

    for shape in shapes:
        for size in sizes:
            for fx in pitch_factors_x:
                pitchx = max(2, int(round(size * fx)))
                for fy in pitch_factors_y:
                    pitchy = max(2, int(round(size * fy)))

                    for nx in nx_list:
                        total_w = (nx - 1) * pitchx + size
                        if total_w >= CANVAS_W - 10:
                            continue

                        for ny in ny_list:
                            total_h = (ny - 1) * pitchy + size
                            if total_h >= CANVAS_H - 10:
                                continue

                            for _ in range(replicates):
                                max_x = CANVAS_W - total_w - 1
                                max_y = CANVAS_H - total_h - 1
                                x0 = rng.randint(0, max_x)
                                y0 = rng.randint(0, max_y)

                                dsl_lines = [
                                    f"CANVAS {CANVAS_W} {CANVAS_H}",
                                    f"VIA_ARRAY {x0} {y0} {nx} {ny} {pitchx} {pitchy} {size} {shape}",
                                ]
                                dsl_src = "\n".join(dsl_lines)

                                idx = counter.next()
                                base = f"ch2_{shape.lower()}_{idx:06d}"
                                (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                                img = render_program(dsl_src)
                                img.save(out_dir_img / f"{base}.png")


# ------------------------
# Chapter 3: 複合パターン
# ------------------------
def gen_ch3A_line_plus_via(out_root: Path, rng: random.Random):
    out_dir_img = out_root / "ch3A_line_plus_via" / "img"
    out_dir_dsl = out_root / "ch3A_line_plus_via" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    line_widths = [2, 4, 6, 8]
    space_factors = [1.0, 2.0]
    n_lines_list = [2, 4]
    via_sizes = [2, 4, 6]
    via_pitch_factors = [2.0, 3.0]
    shapes = ["SQUARE", "CIRCLE"]
    replicates = 3

    for w in line_widths:
        for sf in space_factors:
            space = max(1, int(round(w * sf)))
            pitch = w + space
            for n_lines in n_lines_list:
                total_span = n_lines * pitch
                if total_span >= CANVAS_H - 20:
                    continue

                for via_size in via_sizes:
                    for vpf in via_pitch_factors:
                        pitch_v = max(2, int(round(via_size * vpf)))
                        for shape in shapes:
                            for _ in range(replicates):
                                length_h = CANVAS_W - 40
                                x0 = 20
                                y0 = (CANVAS_H - total_span) // 4

                                length_v = CANVAS_H - 40
                                x1 = (CANVAS_W - total_span) // 4
                                y1 = 20

                                nx = min(4, max(2, (length_h // pitch_v)))
                                ny = min(4, max(2, (length_v // pitch_v)))
                                if nx < 2 or ny < 2:
                                    continue
                                total_w = (nx - 1) * pitch_v + via_size
                                total_h = (ny - 1) * pitch_v + via_size
                                vx0 = rng.randint(0, CANVAS_W - total_w - 1)
                                vy0 = rng.randint(0, CANVAS_H - total_h - 1)

                                dsl_lines = [
                                    f"CANVAS {CANVAS_W} {CANVAS_H}",
                                    f"LINE_ARRAY {x0} {y0} H {length_h} {n_lines} {pitch} {w}",
                                    f"LINE_ARRAY {x1} {y1} V {length_v} {n_lines} {pitch} {w}",
                                    f"VIA_ARRAY {vx0} {vy0} {nx} {ny} {pitch_v} {pitch_v} {via_size} {shape}",
                                ]
                                dsl_src = "\n".join(dsl_lines)
                                idx = counter.next()
                                base = f"ch3A_{idx:06d}"
                                (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                                img = render_program(dsl_src)
                                img.save(out_dir_img / f"{base}.png")


def gen_ch3B_corner(out_root: Path, rng: random.Random):
    out_dir_img = out_root / "ch3B_corner" / "img"
    out_dir_dsl = out_root / "ch3B_corner" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    widths = [2, 4, 6, 8, 10]
    length_f1 = [0.25, 0.5, 0.75, 1.0]
    length_f2 = [0.25, 0.5, 0.75, 1.0]
    orientations = [0, 90, 180, 270]
    replicates = 3

    for w in widths:
        for lf1 in length_f1:
            L1 = max(20, int(CANVAS_W * lf1))
            for lf2 in length_f2:
                L2 = max(20, int(CANVAS_H * lf2))
                for theta in orientations:
                    for _ in range(replicates):
                        cx = CANVAS_W // 2
                        cy = CANVAS_H // 2
                        if theta == 0:
                            x_h1, y_h1 = cx, cy
                            x_h2, y_h2 = cx + L1, cy
                            x_v1, y_v1 = cx, cy
                            x_v2, y_v2 = cx, cy + L2
                        elif theta == 90:
                            x_h1, y_h1 = cx, cy
                            x_h2, y_h2 = cx, cy - L1
                            x_v1, y_v1 = cx, cy
                            x_v2, y_v2 = cx + L2, cy
                        elif theta == 180:
                            x_h1, y_h1 = cx, cy
                            x_h2, y_h2 = cx - L1, cy
                            x_v1, y_v1 = cx, cy
                            x_v2, y_v2 = cx, cy - L2
                        else:  # 270
                            x_h1, y_h1 = cx, cy
                            x_h2, y_h2 = cx, cy + L1
                            x_v1, y_v1 = cx, cy
                            x_v2, y_v2 = cx - L2, cy

                        dsl_lines = [
                            f"CANVAS {CANVAS_W} {CANVAS_H}",
                            f"LINE {x_h1} {y_h1} {x_h2} {y_h2} {w}",
                            f"LINE {x_v1} {y_v1} {x_v2} {y_v2} {w}",
                        ]
                        dsl_src = "\n".join(dsl_lines)
                        idx = counter.next()
                        base = f"ch3B_{idx:06d}"
                        (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                        img = render_program(dsl_src)
                        img.save(out_dir_img / f"{base}.png")


def gen_ch3C_junction(out_root: Path, rng: random.Random):
    out_dir_img = out_root / "ch3C_junction" / "img"
    out_dir_dsl = out_root / "ch3C_junction" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    types = ["T", "CROSS"]
    widths = [2, 4, 6, 8, 10]
    lf_main = [0.5, 0.75, 1.0]
    lf_branch = [0.25, 0.5, 0.75]
    orientations = [0, 90]
    replicates = 3

    for t in types:
        for w in widths:
            for fm in lf_main:
                Lm = max(30, int(CANVAS_W * fm))
                for fb in lf_branch:
                    Lb = max(20, int(CANVAS_H * fb))
                    for theta in orientations:
                        for _ in range(replicates):
                            cx = CANVAS_W // 2
                            cy = CANVAS_H // 2

                            if theta == 0:
                                x1, y1 = cx - Lm // 2, cy
                                x2, y2 = cx + Lm // 2, cy
                                if t == "T":
                                    xb1, yb1 = cx, cy
                                    xb2, yb2 = cx, cy - Lb
                                else:
                                    xb1, yb1 = cx, cy - Lb // 2
                                    xb2, yb2 = cx, cy + Lb // 2
                            else:
                                x1, y1 = cx, cy - Lm // 2
                                x2, y2 = cx, cy + Lm // 2
                                if t == "T":
                                    xb1, yb1 = cx, cy
                                    xb2, yb2 = cx + Lb, cy
                                else:
                                    xb1, yb1 = cx - Lb // 2, cy
                                    xb2, yb2 = cx + Lb // 2, cy

                            dsl_lines = [
                                f"CANVAS {CANVAS_W} {CANVAS_H}",
                                f"LINE {x1} {y1} {x2} {y2} {w}",
                                f"LINE {xb1} {yb1} {xb2} {yb2} {w}",
                            ]
                            dsl_src = "\n".join(dsl_lines)
                            idx = counter.next()
                            base = f"ch3C_{t}_{idx:06d}"
                            (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                            img = render_program(dsl_src)
                            img.save(out_dir_img / f"{base}.png")


def gen_ch3D_slanted_bridge(out_root: Path, rng: random.Random):
    out_dir_img = out_root / "ch3D_slanted_bridge" / "img"
    out_dir_dsl = out_root / "ch3D_slanted_bridge" / "dsl"
    ensure_dir(out_dir_img)
    ensure_dir(out_dir_dsl)

    counter = Counter()

    widths = [2, 4, 6]
    thetas = [-30, -15, 15, 30]  # degrees
    n_lines_list = [3, 5, 7]
    length_factors = [0.5, 0.75, 1.0]
    bridge_flags = [False, True]
    replicates = 4

    for w in widths:
        for deg in thetas:
            theta = math.radians(deg)
            cos_t = math.cos(theta)
            sin_t = math.sin(theta)
            for n_lines in n_lines_list:
                pitch = w * 3
                for lf in length_factors:
                    length = max(40, int(CANVAS_W * lf))
                    for with_bridge in bridge_flags:
                        for _ in range(replicates):
                            cx = CANVAS_W // 2
                            cy = CANVAS_H // 2
                            dsl_lines = [f"CANVAS {CANVAS_W} {CANVAS_H}"]
                            line_endpoints = []

                            for i in range(n_lines):
                                offset = (i - n_lines // 2) * pitch
                                dx = cos_t
                                dy = sin_t
                                x1 = int(cx - dx * length / 2 - dy * offset)
                                y1 = int(cy - dy * length / 2 + dx * offset)
                                x2 = int(cx + dx * length / 2 - dy * offset)
                                y2 = int(cy + dy * length / 2 + dx * offset)
                                dsl_lines.append(f"LINE {x1} {y1} {x2} {y2} {w}")
                                line_endpoints.append(((x1, y1), (x2, y2)))

                            if with_bridge and n_lines >= 2:
                                i = rng.randint(0, n_lines - 2)
                                (p1_start, p1_end) = line_endpoints[i]
                                (p2_start, p2_end) = line_endpoints[i + 1]
                                bx1 = (p1_start[0] + p1_end[0]) // 2
                                by1 = (p1_start[1] + p1_end[1]) // 2
                                bx2 = (p2_start[0] + p2_end[0]) // 2
                                by2 = (p2_start[1] + p2_end[1]) // 2
                                dsl_lines.append(
                                    f"BRIDGE {bx1} {by1} {bx2} {by2} {w}"
                                )

                            dsl_src = "\n".join(dsl_lines)
                            idx = counter.next()
                            base = f"ch3D_{idx:06d}"
                            (out_dir_dsl / f"{base}.dsl").write_text(dsl_src)
                            img = render_program(dsl_src)
                            img.save(out_dir_img / f"{base}.png")


def main():
    rng = random.Random(1234)
    out_root = Path("data/synthetic_sem_dataset")
    ensure_dir(out_root)

    gen_ch1A_line_array_programs(out_root, rng)
    gen_ch1B_grid_programs(out_root, rng)
    gen_ch2_via_array_programs(out_root, rng)
    gen_ch3A_line_plus_via(out_root, rng)
    gen_ch3B_corner(out_root, rng)
    gen_ch3C_junction(out_root, rng)
    gen_ch3D_slanted_bridge(out_root, rng)


if __name__ == "__main__":
    main()
