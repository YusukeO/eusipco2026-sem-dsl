from typing import Optional
from PIL import Image, ImageDraw


class PatternDSLRuntimeError(Exception):
    """DSL 実行時のエラー用例外"""
    pass


def render_program(source: str) -> Image.Image:
    """
    Pattern DSL のソースコードから 2値画像を生成する。
    戻り値は Pillow の Image (mode="1", 1-bit)。
    """
    img: Optional[Image.Image] = None
    draw: Optional[ImageDraw.ImageDraw] = None

    lines = source.splitlines()
    for lineno, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        tokens = line.split()
        cmd = tokens[0].upper()
        args = tokens[1:]

        def need_canvas():
            nonlocal img, draw
            if img is None or draw is None:
                raise PatternDSLRuntimeError(
                    f"Line {lineno}: CANVAS より前に描画コマンドが呼ばれています"
                )

        try:
            if cmd == "CANVAS":
                if len(args) != 2:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: CANVAS には (width height) の 2 引数が必要です"
                    )
                width, height = map(int, args)
                if width <= 0 or height <= 0:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: width/height は正の整数である必要があります"
                    )
                img = Image.new("1", (width, height), 0)
                draw = ImageDraw.Draw(img)

            elif cmd == "RECT":
                need_canvas()
                if len(args) != 4:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: RECT には (x y w h) の 4 引数が必要です"
                    )
                x, y, w, h = map(int, args)
                draw.rectangle((x, y, x + w - 1, y + h - 1), fill=1)

            elif cmd == "LINE":
                need_canvas()
                if len(args) != 5:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: LINE には (x1 y1 x2 y2 width) の 5 引数が必要です"
                    )
                x1, y1, x2, y2, width = map(int, args)
                draw.line((x1, y1, x2, y2), fill=1, width=width)

            elif cmd == "CIRCLE":
                need_canvas()
                if len(args) != 3:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: CIRCLE には (x y r) の 3 引数が必要です"
                    )
                x, y, r = map(int, args)
                draw.ellipse((x - r, y - r, x + r, y + r), fill=1)

            elif cmd == "LINE_ARRAY":
                need_canvas()
                if len(args) != 7:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: LINE_ARRAY には "
                        f"(x y dir length n pitch width) の 7 引数が必要です"
                    )
                x = int(args[0])
                y = int(args[1])
                dir_ = args[2].upper()
                length = int(args[3])
                n = int(args[4])
                pitch = int(args[5])
                width = int(args[6])
                if dir_ == "H":
                    for i in range(n):
                        yy = y + i * pitch
                        draw.line((x, yy, x + length - 1, yy),
                                  fill=1, width=width)
                elif dir_ == "V":
                    for i in range(n):
                        xx = x + i * pitch
                        draw.line((xx, y, xx, y + length - 1),
                                  fill=1, width=width)
                else:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: LINE_ARRAY の dir は 'H' または 'V' である必要があります"
                    )

            elif cmd == "VIA_ARRAY":
                need_canvas()
                if len(args) != 8:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: VIA_ARRAY には "
                        f"(x y nx ny pitchx pitchy size shape) の 8 引数が必要です"
                    )
                x = int(args[0])
                y = int(args[1])
                nx = int(args[2])
                ny = int(args[3])
                pitchx = int(args[4])
                pitchy = int(args[5])
                size = int(args[6])
                shape = args[7].upper()
                for ix in range(nx):
                    for iy in range(ny):
                        cx = x + ix * pitchx
                        cy = y + iy * pitchy
                        if shape == "SQUARE":
                            # size = 一辺の長さ
                            half = size // 2
                            left = cx - half
                            top = cy - half
                            right = left + size - 1
                            bottom = top + size - 1
                            draw.rectangle((left, top, right, bottom), fill=1)
                        elif shape == "CIRCLE":
                            # size = 半径
                            r = size
                            draw.ellipse((cx - r, cy - r, cx + r, cy + r),
                                         fill=1)
                        else:
                            raise PatternDSLRuntimeError(
                                f"Line {lineno}: VIA_ARRAY の shape は 'SQUARE' または 'CIRCLE' です"
                            )

            elif cmd == "BRIDGE":
                need_canvas()
                if len(args) != 5:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: BRIDGE には (x1 y1 x2 y2 width) の 5 引数が必要です"
                    )
                x1, y1, x2, y2, width = map(int, args)
                draw.line((x1, y1, x2, y2), fill=1, width=width)

            elif cmd == "BLOB":
                need_canvas()
                if len(args) != 3:
                    raise PatternDSLRuntimeError(
                        f"Line {lineno}: BLOB には (x y r) の 3 引数が必要です"
                    )
                x, y, r = map(int, args)
                draw.ellipse((x - r, y - r, x + r, y + r), fill=1)

            else:
                raise PatternDSLRuntimeError(
                    f"Line {lineno}: 未知のコマンド '{cmd}' です"
                )

        except ValueError as e:
            raise PatternDSLRuntimeError(
                f"Line {lineno}: 整数引数の解釈に失敗しました"
            ) from e

    if img is None:
        raise PatternDSLRuntimeError("CANVAS コマンドが見つかりませんでした")
    return img


if __name__ == "__main__":
    import argparse, sys
    parser = argparse.ArgumentParser()
    parser.add_argument("src", help="DSL ソースファイルへのパス")
    parser.add_argument("out", help="出力画像 (PNG) のパス")
    args = parser.parse_args()
    with open(args.src, "r", encoding="utf-8") as f:
        source = f.read()
    try:
        image = render_program(source)
    except PatternDSLRuntimeError as e:
        print(f"DSL runtime error: {e}", file=sys.stderr)
        sys.exit(1)
    image.save(args.out)
