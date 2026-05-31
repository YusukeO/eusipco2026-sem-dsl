from typing import List


def scale_width_in_code(code: str, alpha: float, width_max: int = 32) -> str:
    """
    DSL コード文字列中の width パラメータを
    width' = clamp(round(width * alpha), 1, width_max)
    でスケーリングする。

    - 対象コマンド: LINE, LINE_ARRAY, BRIDGE
    """
    out_lines: List[str] = []
    for raw in code.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            out_lines.append(raw)
            continue
        tokens = line.split()
        cmd = tokens[0].upper()
        args = tokens[1:]
        if cmd in ("LINE", "BRIDGE") and len(args) == 5:
            *coords, width = args
            try:
                w = int(width)
            except ValueError:
                out_lines.append(raw)
                continue
            new_w = max(1, min(width_max, round(w * alpha)))
            new_line = " ".join([cmd] + coords + [str(new_w)])
            out_lines.append(new_line)
        elif cmd == "LINE_ARRAY" and len(args) == 7:
            x, y, dir_, length, n, pitch, width = args
            try:
                w = int(width)
            except ValueError:
                out_lines.append(raw)
                continue
            new_w = max(1, min(width_max, round(w * alpha)))
            new_line = " ".join([cmd, x, y, dir_, length, n, pitch, str(new_w)])
            out_lines.append(new_line)
        else:
            out_lines.append(raw)
    return "\n".join(out_lines)
