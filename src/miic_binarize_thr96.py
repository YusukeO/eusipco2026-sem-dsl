"""
MIIC Anomaly Test Image Binarization (Threshold 96)

Simple thresholding binarization for NetDSL experiments.
Converts grayscale images to binary using threshold 96.

Author: Claude Code
Date: 2025-11-24
"""

import argparse
from pathlib import Path
from PIL import Image
import numpy as np


def binarize_image_thr96(img_path: Path, output_path: Path):
    """
    Binarize image using threshold 96.

    Args:
        img_path: Input image path
        output_path: Output binary image path
    """
    # Read image
    img = Image.open(img_path)

    # Convert to grayscale if needed
    if img.mode != 'L':
        img = img.convert('L')

    # Resize to 256x256
    img = img.resize((256, 256), Image.LANCZOS)

    # Convert to numpy array
    img_array = np.array(img)

    # Apply threshold: > 96 -> 255, else 0
    binary_array = np.where(img_array > 96, 255, 0).astype(np.uint8)

    # Convert back to PIL Image
    binary_img = Image.fromarray(binary_array, mode='L')

    # Save
    output_path.parent.mkdir(parents=True, exist_ok=True)
    binary_img.save(output_path)


def process_directory(in_root: Path, out_root: Path):
    """
    Recursively process all PNG/JPG images in input directory.

    Args:
        in_root: Input root directory
        out_root: Output root directory
    """
    # Find all PNG and JPG files
    png_files = list(in_root.rglob("*.png")) + list(in_root.rglob("*.PNG"))
    jpg_files = list(in_root.rglob("*.jpg")) + list(in_root.rglob("*.JPG")) + \
                list(in_root.rglob("*.jpeg")) + list(in_root.rglob("*.JPEG"))
    all_files = png_files + jpg_files

    if not all_files:
        print(f"Warning: No PNG/JPG files found in {in_root}")
        return

    print(f"Found {len(all_files)} image files (PNG: {len(png_files)}, JPG: {len(jpg_files)})")
    print(f"Processing with threshold 96...")

    processed = 0
    for img_path in all_files:
        try:
            # Calculate relative path
            rel_path = img_path.relative_to(in_root)
            # Change extension to .png for output
            output_path = out_root / rel_path.with_suffix('.png')

            # Process image
            binarize_image_thr96(img_path, output_path)

            processed += 1
            if processed % 100 == 0:
                print(f"  Processed {processed}/{len(all_files)}")

        except Exception as e:
            print(f"  Error processing {img_path}: {e}")
            continue

    print(f"Done! Processed {processed}/{len(all_files)} images")


def main():
    parser = argparse.ArgumentParser(
        description="Binarize MIIC images using threshold 96"
    )
    parser.add_argument(
        "--in-root",
        type=str,
        required=True,
        help="Input root directory (e.g., data/miic_iad/raw_anomaly_test/Anomaly_test)"
    )
    parser.add_argument(
        "--out-root",
        type=str,
        required=True,
        help="Output root directory (e.g., data/miic_iad/preprocessed_thr96/Anomaly_test)"
    )

    args = parser.parse_args()

    in_root = Path(args.in_root)
    out_root = Path(args.out_root)

    if not in_root.exists():
        print(f"Error: Input directory does not exist: {in_root}")
        return

    print("=" * 60)
    print("MIIC Image Binarization (Threshold 96)")
    print("=" * 60)
    print(f"Input:  {in_root}")
    print(f"Output: {out_root}")
    print()

    process_directory(in_root, out_root)

    print("\n" + "=" * 60)
    print("Binarization complete")
    print("=" * 60)


if __name__ == "__main__":
    main()
