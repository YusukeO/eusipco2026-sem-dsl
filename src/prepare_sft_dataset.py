import json
import csv
from pathlib import Path
from typing import List, Dict, Set

from tqdm import tqdm


def load_train_split() -> Set[str]:
    """Load train split DSL paths from synthetic_sem_split.csv."""
    split_csv = Path("data/synthetic_sem_split.csv")
    if not split_csv.exists():
        raise FileNotFoundError(
            f"{split_csv} not found. Please run 'python -m src.create_data_split' first."
        )

    train_dsl_paths = set()
    with open(split_csv, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["split"] == "train":
                train_dsl_paths.add(row["dsl_path"])

    return train_dsl_paths


def collect_pairs(root: Path, train_only: bool = True) -> List[Dict]:
    """
    synthetic_sem_dataset 以下の各 chapter ディレクトリから
    dsl/img ペアを収集し、Alpaca+images 形式にする。

    Args:
        root: synthetic_sem_dataset のルートディレクトリ
        train_only: Trueの場合、trainスプリットのサンプルのみを使用
    """
    # Load train split if train_only is True
    train_dsl_paths = load_train_split() if train_only else None

    items = []
    for chapter in root.iterdir():
        dsl_dir = chapter / "dsl"
        img_dir = chapter / "img"
        if not dsl_dir.is_dir() or not img_dir.is_dir():
            continue

        for dsl_path in tqdm(sorted(dsl_dir.glob("*.dsl")),
                             desc=f"collect {chapter.name}"):
            # Filter by train split
            if train_only and str(dsl_path) not in train_dsl_paths:
                continue

            base = dsl_path.stem
            img_path = img_dir / f"{base}.png"
            if not img_path.exists():
                continue

            code = dsl_path.read_text(encoding="utf-8")
            # リポジトリルートからの相対パスを images に格納
            rel_img = Path("data") / img_path.relative_to(root.parent)
            item = {
                "instruction": "<image>You are given this binary SEM-like image. "
                               "Generate the DSL v0.1 program that recreates this image. "
                               "Output only the DSL code.",
                "input": "",
                "output": code,
                "images": [str(rel_img)],
            }
            items.append(item)
    return items


def main():
    root = Path("data/synthetic_sem_dataset")
    out_dir = Path("data/llamafactory")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "synthetic_sem_alpaca.json"

    # Collect train split only (no test/val leakage)
    items = collect_pairs(root, train_only=True)

    # Use all train samples (no truncation)
    N = len(items)
    print(f"Collected {N} train samples")

    with out_path.open("w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

    print(f"Saved {N} samples to {out_path}")
    print(f"Note: Only 'train' split is included. Test split will be used for RQ0 evaluation.")


if __name__ == "__main__":
    main()
