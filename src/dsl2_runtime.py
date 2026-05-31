"""
DSL2 (NetDSL-L2) Runtime: L2 → L1 → L0 → Image pipeline.

DSL2 commands:
    CANVAS W H           - Canvas size (256×256 default)
    WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments...
                         - Manhattan wiring with optional caps
    VIA x y r            - Via (circular point)
    HBUS2 y0 n pitch x0 length base_w - Horizontal bus array (optional)

Author: Claude Code
Date: 2025-12-02
"""

from typing import Tuple
from PIL import Image

from .netdsl_runtime import lower_netdsl_to_L0, render_program_L0


def translate_l2_to_l1(src: str) -> str:
    """
    Translate DSL2 (L2) source to NetDSL-L1.

    WIRE2 is expanded to:
    - SETW base_w + WIRE for the main body
    - SETW cap_s_w + DOGBONE_H/V for start cap (if cap_s_len > 0)
    - SETW cap_e_w + DOGBONE_H/V for end cap (if cap_e_len > 0)

    Args:
        src: L2 source code

    Returns:
        L1 source code
    """
    out_lines = []

    for raw in src.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue

        # Remove inline comments
        if '#' in line:
            line = line[:line.index('#')].strip()

        toks = line.split()
        if not toks:
            continue

        cmd = toks[0].upper()

        if cmd in ("CANVAS", "VIA"):
            out_lines.append(line)
            continue

        if cmd == "HBUS2":
            # HBUS2 y0 n pitch x0 length base_w
            y0, n, pitch, x0, length, base_w = map(int, toks[1:7])
            out_lines.append(f"SETW {base_w}")
            out_lines.append(f"HSTRIPE_ARRAY {y0} {n} {pitch} {x0} {length}")
            continue

        if cmd == "WIRE2":
            # WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments...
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

            # Main body WIRE
            if segments:
                out_lines.append(f"SETW {base_w}")
                seg_str = " ".join(f"{d} {s}" for d, s in segments)
                out_lines.append(f"WIRE {x0} {y0} {seg_str}")

            # Calculate end position
            x, y = x0, y0
            for d, s in segments:
                if d == "H":
                    x += s
                else:
                    y += s
            x_end, y_end = x, y

            # Start cap (if cap_s_len > 0)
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

            # End cap (if cap_e_len > 0)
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
    """
    Render L2 source to image, also returning intermediate L1 and L0 code.

    Pipeline: L2 → L1 → L0 → Image

    Args:
        src_l2: L2 source code

    Returns:
        Tuple of (image, L1 source, L0 source)
    """
    src_l1 = translate_l2_to_l1(src_l2)
    src_l0 = lower_netdsl_to_L0(src_l1)
    img = render_program_L0(src_l0)
    return img, src_l1, src_l0


def render_program_l2(src_l2: str) -> Image.Image:
    """
    Render L2 source to image (convenience function).

    Args:
        src_l2: L2 source code

    Returns:
        PIL Image
    """
    img, _, _ = render_from_l2(src_l2)
    return img


if __name__ == "__main__":
    # Test
    test_l2 = """
CANVAS 256 256
WIRE2 10 0 11  0 0  44 16  V 156
WIRE2 10 167 11  44 16  0 0  V 89
VIA 165 75 8
"""
    print("Testing L2 → L1 → L0 → Image...")
    img, l1, l0 = render_from_l2(test_l2)
    print(f"Image size: {img.size}")
    print(f"\nL1 code:\n{l1}")
    print(f"\nL0 code:\n{l0}")
