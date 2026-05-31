from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

import numpy as np
from src.pattern_dsl import render_program


@dataclass
class GeometryFeatures:
    n_line: int = 0
    n_rect: int = 0
    n_circle: int = 0
    n_line_array: int = 0
    n_via_array: int = 0
    n_bridge: int = 0
    n_blob: int = 0

    line_lengths: List[float] = None
    line_widths: List[float] = None
    line_angles_deg: List[float] = None

    via_pitchx: List[float] = None
    via_pitchy: List[float] = None
    via_sizes: List[float] = None

    foreground_ratio: float = 0.0

    def to_scalar_dict(self) -> Dict[str, float]:
        def mean_or_nan(xs):
            return float(np.mean(xs)) if xs else float("nan")

        return {
            "n_line": self.n_line,
            "n_rect": self.n_rect,
            "n_circle": self.n_circle,
            "n_line_array": self.n_line_array,
            "n_via_array": self.n_via_array,
            "n_bridge": self.n_bridge,
            "n_blob": self.n_blob,
            "line_length_mean": mean_or_nan(self.line_lengths),
            "line_width_mean": mean_or_nan(self.line_widths),
            "via_pitchx_mean": mean_or_nan(self.via_pitchx),
            "via_pitchy_mean": mean_or_nan(self.via_pitchy),
            "via_size_mean": mean_or_nan(self.via_sizes),
            "foreground_ratio": self.foreground_ratio
        }


def parse_dsl_and_render(dsl_path: Path) -> GeometryFeatures:
    """
    DSL ファイルから GeometryFeatures を計算するヘルパー。
    - render_program で 2値画像を描画して foreground_ratio を計算。
    - 各行をパースしてプリミティブ数・パラメータを集計。
    TODO: 実装は研究フェーズで埋める。
    """
    # ここでは skeleton として空の GeometryFeatures を返す。
    img = render_program(dsl_path.read_text(encoding="utf-8"))
    arr = (np.array(img) > 0).astype(np.uint8)
    fg_ratio = float(arr.mean())

    gf = GeometryFeatures(
        line_lengths=[],
        line_widths=[],
        line_angles_deg=[],
        via_pitchx=[],
        via_pitchy=[],
        via_sizes=[],
        foreground_ratio=fg_ratio,
    )
    return gf


def wasserstein_1d(hist1: np.ndarray, hist2: np.ndarray) -> float:
    """
    1D ヒストグラム間のワッサーシュタイン距離（簡易実装）。
    TODO: 実装は研究フェーズで埋める。
    """
    # スケルトン実装（L1 距離の代用）
    hist1 = hist1.astype(float) / (hist1.sum() + 1e-8)
    hist2 = hist2.astype(float) / (hist2.sum() + 1e-8)
    return float(np.abs(hist1 - hist2).sum()) * 0.5
