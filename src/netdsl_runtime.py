"""
NetDSL Runtime: PixelDSL-L0 and NetDSL-L1 rendering and lowering.

PixelDSL-L0: Minimal primitives (CANVAS, RECT, CIRCLE)
NetDSL-L1: High-level wiring DSL with SETW, HSTRIPE, VSTRIPE, WIRE, DOGBONE, VIA

Author: Claude Code
Date: 2025-11-24
"""

from PIL import Image, ImageDraw
from typing import Tuple, List
import re


def render_program_L0(source: str) -> Image.Image:
    """
    Render a PixelDSL-L0 program (CANVAS, RECT, CIRCLE) to a 1-bit image.

    Syntax:
        CANVAS W H        # Create canvas (W x H pixels)
        RECT x y w h      # Rectangle at (x, y) with size (w, h), filled white
        CIRCLE x y r      # Circle at center (x, y) with radius r, filled white

    Coordinate system: (0, 0) is top-left, x increases right, y increases down.
    Image mode: "1" (1-bit), 0=black, 1=white.

    Args:
        source: L0 program text

    Returns:
        PIL Image in mode "1"
    """
    img = None
    draw = None

    lines = source.strip().split('\n')
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue

        # Remove inline comments
        if '#' in line:
            line = line[:line.index('#')].strip()

        parts = line.split()
        if not parts:
            continue

        cmd = parts[0].upper()

        if cmd == 'CANVAS':
            w, h = int(parts[1]), int(parts[2])
            img = Image.new("1", (w, h), 0)  # 0 = black background
            draw = ImageDraw.Draw(img)

        elif cmd == 'RECT':
            if img is None:
                raise ValueError("RECT before CANVAS")
            x, y, w, h = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
            # PIL rectangle uses (x0, y0, x1, y1) format
            draw.rectangle((x, y, x + w, y + h), fill=1)

        elif cmd == 'CIRCLE':
            if img is None:
                raise ValueError("CIRCLE before CANVAS")
            cx, cy, r = int(parts[1]), int(parts[2]), int(parts[3])
            # PIL ellipse uses bounding box (x0, y0, x1, y1)
            draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=1)

    if img is None:
        raise ValueError("No CANVAS command found")

    return img


def lower_netdsl_to_L0(source: str) -> str:
    """
    Convert NetDSL-L1 program to PixelDSL-L0 (CANVAS/RECT/CIRCLE).

    NetDSL-L1 commands:
        CANVAS W H
        SETW width           # Set current line width
        HSTRIPE x0 x1 y      # Horizontal stripe from (x0, y) to (x1, y)
        VSTRIPE x y0 y1      # Vertical stripe from (x, y0) to (x, y1)
        HSTRIPE_ARRAY y0 n pitch x0 length
        VSTRIPE_ARRAY x0 n pitch y0 length
        WIRE x0 y0 d1 s1 [d2 s2 ...]  # Manhattan routing
        DOGBONE_H x0 x1 y    # Thick horizontal segment (same as HSTRIPE but semantic)
        DOGBONE_V x y0 y1    # Thick vertical segment
        VIA x y r            # Via (circle)

    Args:
        source: NetDSL-L1 program text

    Returns:
        PixelDSL-L0 program text
    """
    output_lines = []
    cur_w = 10  # Default line width
    canvas_set = False

    lines = source.strip().split('\n')
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue

        # Remove inline comments
        if '#' in line:
            line = line[:line.index('#')].strip()

        parts = line.split()
        if not parts:
            continue

        cmd = parts[0].upper()

        if cmd == 'CANVAS':
            w, h = int(parts[1]), int(parts[2])
            output_lines.append(f"CANVAS {w} {h}")
            canvas_set = True

        elif cmd == 'SETW':
            cur_w = int(parts[1])

        elif cmd == 'HSTRIPE' or cmd == 'DOGBONE_H':
            # HSTRIPE x0 x1 y
            x0, x1, y = int(parts[1]), int(parts[2]), int(parts[3])
            x_min = min(x0, x1)
            x_max = max(x0, x1)
            width_px = x_max - x_min
            y_top = y - cur_w // 2
            output_lines.append(f"RECT {x_min} {y_top} {width_px} {cur_w}")

        elif cmd == 'VSTRIPE' or cmd == 'DOGBONE_V':
            # VSTRIPE x y0 y1
            x, y0, y1 = int(parts[1]), int(parts[2]), int(parts[3])
            y_min = min(y0, y1)
            y_max = max(y0, y1)
            height_px = y_max - y_min
            x_left = x - cur_w // 2
            output_lines.append(f"RECT {x_left} {y_min} {cur_w} {height_px}")

        elif cmd == 'HSTRIPE_ARRAY':
            # HSTRIPE_ARRAY y0 n pitch x0 length
            y0, n, pitch, x0, length = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])
            for i in range(n):
                y = y0 + i * pitch
                x_min = x0
                width_px = length
                y_top = y - cur_w // 2
                output_lines.append(f"RECT {x_min} {y_top} {width_px} {cur_w}")

        elif cmd == 'VSTRIPE_ARRAY':
            # VSTRIPE_ARRAY x0 n pitch y0 length
            x0, n, pitch, y0, length = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])
            for i in range(n):
                x = x0 + i * pitch
                y_min = y0
                height_px = length
                x_left = x - cur_w // 2
                output_lines.append(f"RECT {x_left} {y_min} {cur_w} {height_px}")

        elif cmd == 'WIRE':
            # WIRE x0 y0 d1 s1 [d2 s2 ...]
            x0, y0 = int(parts[1]), int(parts[2])
            x, y = x0, y0

            # Parse direction-step pairs
            i = 3
            while i < len(parts):
                d = parts[i].upper()
                s = int(parts[i + 1])

                if d == 'H':
                    x2 = x + s
                    x_min = min(x, x2)
                    width_px = abs(s)
                    y_top = y - cur_w // 2
                    output_lines.append(f"RECT {x_min} {y_top} {width_px} {cur_w}")
                    x = x2

                elif d == 'V':
                    y2 = y + s
                    y_min = min(y, y2)
                    height_px = abs(s)
                    x_left = x - cur_w // 2
                    output_lines.append(f"RECT {x_left} {y_min} {cur_w} {height_px}")
                    y = y2

                i += 2

        elif cmd == 'VIA':
            # VIA x y r
            x, y, r = int(parts[1]), int(parts[2]), int(parts[3])
            output_lines.append(f"CIRCLE {x} {y} {r}")

    return '\n'.join(output_lines)


def render_program_netdsl(source: str) -> Image.Image:
    """
    Render a NetDSL-L1 program by lowering to L0 and then rendering.

    Args:
        source: NetDSL-L1 program text

    Returns:
        PIL Image in mode "1"
    """
    l0_source = lower_netdsl_to_L0(source)
    return render_program_L0(l0_source)


# Test functions for debugging
def test_l0():
    """Test PixelDSL-L0 rendering."""
    prog = """
CANVAS 256 256
RECT 50 50 100 20
CIRCLE 128 128 30
"""
    img = render_program_L0(prog)
    print(f"L0 test: Image size={img.size}, mode={img.mode}")
    return img


def test_netdsl():
    """Test NetDSL-L1 rendering."""
    prog = """
CANVAS 256 256
SETW 10
HSTRIPE 0 256 64
VSTRIPE 128 0 256
VIA 128 64 5
"""
    img = render_program_netdsl(prog)
    print(f"NetDSL test: Image size={img.size}, mode={img.mode}")

    l0 = lower_netdsl_to_L0(prog)
    print(f"Lowered L0:\n{l0}")
    return img


if __name__ == "__main__":
    print("Testing PixelDSL-L0...")
    test_l0()

    print("\nTesting NetDSL-L1...")
    test_netdsl()

    print("\nNetDSL runtime implementation complete.")
