"""
Calculate IoU/Dice for MIIC evaluations from existing rendered images.

This script calculates IoU/Dice metrics by comparing:
- Input image (GT): The original MIIC preprocessed image
- Rendered image: The generated DSL code rendered to an image

Since we already have both images, no model inference is needed.

Author: Claude Code
Date: 2025-12-03
"""

import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image
from tqdm import tqdm


def iou_score(gt: np.ndarray, pred: np.ndarray, threshold: int = 128) -> float:
    """Calculate Intersection over Union between two binary images."""
    gt_bin = (gt > threshold).astype(bool)
    pred_bin = (pred > threshold).astype(bool)

    intersection = np.logical_and(gt_bin, pred_bin).sum()
    union = np.logical_or(gt_bin, pred_bin).sum()

    if union == 0:
        return 1.0 if intersection == 0 else 0.0
    return float(intersection / union)


def dice_score(gt: np.ndarray, pred: np.ndarray, threshold: int = 128) -> float:
    """Calculate Dice coefficient between two binary images."""
    gt_bin = (gt > threshold).astype(bool)
    pred_bin = (pred > threshold).astype(bool)

    intersection = np.logical_and(gt_bin, pred_bin).sum()
    total = gt_bin.sum() + pred_bin.sum()

    if total == 0:
        return 1.0 if intersection == 0 else 0.0
    return float(2 * intersection / total)


def calculate_metrics_for_result_dir(result_dir: Path) -> dict:
    """
    Calculate IoU/Dice for all samples in a result directory.

    Args:
        result_dir: Path to the result directory (e.g., results/dsl2_8b_l2_miic/)

    Returns:
        Updated results with IoU/Dice values
    """
    results_json = result_dir / "results.json"
    if not results_json.exists():
        raise FileNotFoundError(f"results.json not found in {result_dir}")

    with open(results_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    samples = data["samples"]
    ious = []
    dices = []

    for sample in tqdm(samples, desc="Calculating metrics"):
        image_path = Path(sample["image_path"])
        rendered_path = sample.get("rendered_path")

        # Skip failed samples
        if not sample["success"] or not rendered_path:
            sample["iou"] = None
            sample["dice"] = None
            continue

        rendered_path = Path(rendered_path)

        # Check if files exist
        if not image_path.exists():
            print(f"Warning: Input image not found: {image_path}")
            sample["iou"] = None
            sample["dice"] = None
            continue

        if not rendered_path.exists():
            print(f"Warning: Rendered image not found: {rendered_path}")
            sample["iou"] = None
            sample["dice"] = None
            continue

        # Load images
        gt_img = Image.open(image_path).convert("L")
        rendered_img = Image.open(rendered_path).convert("L")

        gt_arr = np.array(gt_img)
        rendered_arr = np.array(rendered_img)

        # Resize if needed
        if gt_arr.shape != rendered_arr.shape:
            rendered_img_resized = rendered_img.resize(
                (gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST
            )
            rendered_arr = np.array(rendered_img_resized)

        # Calculate metrics
        iou = iou_score(gt_arr, rendered_arr)
        dice = dice_score(gt_arr, rendered_arr)

        sample["iou"] = iou
        sample["dice"] = dice
        ious.append(iou)
        dices.append(dice)

    # Update summary
    if ious:
        data["summary"]["iou_mean"] = float(np.mean(ious))
        data["summary"]["iou_std"] = float(np.std(ious))
        data["summary"]["dice_mean"] = float(np.mean(dices))
        data["summary"]["dice_std"] = float(np.std(dices))
    else:
        data["summary"]["iou_mean"] = 0.0
        data["summary"]["iou_std"] = 0.0
        data["summary"]["dice_mean"] = 0.0
        data["summary"]["dice_std"] = 0.0

    return data


def main():
    parser = argparse.ArgumentParser(
        description="Calculate IoU/Dice for MIIC evaluations from existing rendered images"
    )
    parser.add_argument(
        "--result-dir",
        type=str,
        required=True,
        help="Path to the result directory containing results.json and rendered/"
    )
    parser.add_argument(
        "--output-suffix",
        type=str,
        default="_with_metrics",
        help="Suffix to add to output files (default: _with_metrics)"
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite the original results.json and summary.json"
    )

    args = parser.parse_args()

    result_dir = Path(args.result_dir)

    print("=" * 60)
    print("MIIC Metrics Calculator (No Re-inference)")
    print("=" * 60)
    print(f"Result directory: {result_dir}")
    print()

    # Calculate metrics
    data = calculate_metrics_for_result_dir(result_dir)

    # Save results
    if args.overwrite:
        results_out = result_dir / "results.json"
        summary_out = result_dir / "summary.json"
    else:
        results_out = result_dir / f"results{args.output_suffix}.json"
        summary_out = result_dir / f"summary{args.output_suffix}.json"

    with open(results_out, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    with open(summary_out, "w", encoding="utf-8") as f:
        json.dump(data["summary"], f, indent=2)

    # Print summary
    print()
    print("=" * 60)
    print("Results:")
    print(f"  Total samples: {data['summary']['num_samples']}")
    print(f"  Execution rate: {data['summary']['exec_rate']:.2%}")
    print(f"  Mean IoU: {data['summary']['iou_mean']:.4f} ± {data['summary']['iou_std']:.4f}")
    print(f"  Mean Dice: {data['summary']['dice_mean']:.4f} ± {data['summary']['dice_std']:.4f}")
    print()
    print(f"Results saved to: {results_out}")
    print(f"Summary saved to: {summary_out}")
    print("=" * 60)


if __name__ == "__main__":
    main()
