"""
Create train/val/test split for synthetic_sem_dataset.
This ensures no data leakage between training and evaluation.

Split ratio: train=0.8, val=0.1, test=0.1
Random seed: 42 (fixed for reproducibility)
"""

from pathlib import Path
import random
import csv

def create_split():
    """Create data/synthetic_sem_split.csv with train/val/test split."""

    # Set random seed for reproducibility
    random.seed(42)

    # Collect all DSL files from synthetic_sem_dataset
    root = Path("data/synthetic_sem_dataset")

    all_samples = []
    sample_id = 0

    # Iterate through all chapters
    for chapter_dir in sorted(root.iterdir()):
        if not chapter_dir.is_dir():
            continue

        dsl_dir = chapter_dir / "dsl"
        img_dir = chapter_dir / "img"

        if not dsl_dir.exists() or not img_dir.exists():
            continue

        # Get all DSL files
        dsl_files = sorted(dsl_dir.glob("*.dsl"))

        for dsl_path in dsl_files:
            # Corresponding image file
            img_path = img_dir / dsl_path.with_suffix(".png").name

            if not img_path.exists():
                print(f"Warning: Image not found for {dsl_path}")
                continue

            pattern_id = dsl_path.stem  # e.g., "ch1A_000001"

            all_samples.append({
                "id": sample_id,
                "pattern_id": pattern_id,
                "img_path": str(img_path),
                "dsl_path": str(dsl_path),
            })

            sample_id += 1

    print(f"Total samples collected: {len(all_samples)}")

    # Shuffle samples
    random.shuffle(all_samples)

    # Split into train/val/test (0.8/0.1/0.1)
    n_total = len(all_samples)
    n_train = int(n_total * 0.8)
    n_val = int(n_total * 0.1)

    train_samples = all_samples[:n_train]
    val_samples = all_samples[n_train:n_train + n_val]
    test_samples = all_samples[n_train + n_val:]

    print(f"Split: train={len(train_samples)}, val={len(val_samples)}, test={len(test_samples)}")

    # Assign split labels
    for sample in train_samples:
        sample["split"] = "train"
    for sample in val_samples:
        sample["split"] = "val"
    for sample in test_samples:
        sample["split"] = "test"

    # Combine all samples
    all_samples_with_split = train_samples + val_samples + test_samples

    # Write to CSV
    output_path = Path("data/synthetic_sem_split.csv")
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["id", "pattern_id", "img_path", "dsl_path", "split"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_samples_with_split)

    print(f"Created: {output_path}")
    print(f"  train: {len(train_samples)} samples")
    print(f"  val: {len(val_samples)} samples")
    print(f"  test: {len(test_samples)} samples")

    return output_path


if __name__ == "__main__":
    create_split()
