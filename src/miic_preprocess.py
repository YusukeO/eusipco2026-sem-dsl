from pathlib import Path
from typing import Callable, Dict

import cv2
import numpy as np
from skimage.filters import threshold_otsu
from skimage.morphology import skeletonize
from tqdm import tqdm


CANVAS_SIZE = 256


def load_and_resize_gray(path: Path) -> np.ndarray:
    img = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise RuntimeError(f"Failed to load image: {path}")
    img = cv2.resize(img, (CANVAS_SIZE, CANVAS_SIZE), interpolation=cv2.INTER_AREA)
    return img


def binarize_otsu(img: np.ndarray) -> np.ndarray:
    thr = threshold_otsu(img)
    return (img >= thr).astype(np.uint8)


def binarize_global_mean_std(img: np.ndarray, alpha: float = 0.0) -> np.ndarray:
    mean = float(img.mean())
    std = float(img.std())
    thr = mean + alpha * std
    return (img >= thr).astype(np.uint8)


def binarize_adaptive(img: np.ndarray, block_size: int = 31, C: int = 5) -> np.ndarray:
    thr = cv2.adaptiveThreshold(
        img, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        block_size, C
    )
    return (thr > 0).astype(np.uint8)


def binarize_canny_skeleton(img: np.ndarray) -> np.ndarray:
    edges = cv2.Canny(img, 50, 150)
    skel = skeletonize(edges > 0)
    return skel.astype(np.uint8)


def save_binary(mask: np.ndarray, out_path: Path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), mask * 255)


def preprocess_all(
    src_dir: Path,
    out_root: Path,
):
    """
    src_dir: 例) data/miic_iad/raw_anomaly_test
             以下のすべての画像ファイルを対象にする（normal/anomaly の区別はしない）。
    """
    gray_dir = out_root / "gray"
    methods: Dict[str, Callable[[np.ndarray], np.ndarray]] = {
        "b1_otsu": binarize_otsu,
        "b2_global": lambda img: binarize_global_mean_std(img, alpha=0.0),
        "b3_adaptive": binarize_adaptive,
        "b4_canny_skeleton": binarize_canny_skeleton,
    }

    img_paths = sorted(
        p for p in src_dir.rglob("*")
        if p.suffix.lower() in [".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"]
    )

    for path in tqdm(img_paths, desc="MIIC preprocess"):
        try:
            rel = path.relative_to(src_dir)
            gray_img = load_and_resize_gray(path)

            gray_out = gray_dir / rel.with_suffix(".png")
            gray_out.parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(gray_out), gray_img)

            for name, func in methods.items():
                mask = func(gray_img)
                out_dir = out_root / name
                out_path = out_dir / rel.with_suffix(".png")
                save_binary(mask, out_path)
        except Exception as e:
            # Skip corrupted or unreadable files
            continue


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--src_dir", type=str, required=True,
                        help="MIIC 画像のルートディレクトリ（Anomaly_test 展開先など）")
    parser.add_argument("--out_root", type=str, default="data/miic_iad/preprocessed",
                        help="出力ルート")
    args = parser.parse_args()

    preprocess_all(Path(args.src_dir), Path(args.out_root))
