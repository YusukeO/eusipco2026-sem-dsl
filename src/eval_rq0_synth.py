import random
import shutil
from pathlib import Path
from typing import List, Tuple

import cv2
import numpy as np
from PIL import Image
from tqdm import tqdm

from src.pattern_dsl import render_program, PatternDSLRuntimeError
from src.metrics import iou_score, dice_score
from src.qwen3_vl_infer import Qwen3VLCodeGenerator


def load_synth_pairs(root: Path) -> List[Tuple[Path, Path]]:
    pairs = []
    for chapter in root.iterdir():
        dsl_dir = chapter / "dsl"
        img_dir = chapter / "img"
        if not dsl_dir.is_dir() or not img_dir.is_dir():
            continue
        for dsl_path in dsl_dir.glob("*.dsl"):
            base = dsl_path.stem
            img_path = img_dir / f"{base}.png"
            if img_path.exists():
                pairs.append((img_path, dsl_path))
    return pairs


def main():
    import argparse
    import json
    from datetime import datetime

    parser = argparse.ArgumentParser()
    parser.add_argument("--num-samples", type=int, default=10, help="Number of samples to evaluate")
    parser.add_argument("--model-dir", type=str, default="checkpoints/qwen3_vl_quick_test/checkpoint-1")
    parser.add_argument("--output-json", type=str, default="results/rq0_results.json", help="Output JSON file path")
    parser.add_argument("--save-pairs", type=int, default=10, help="Number of input-output pairs to save")
    args = parser.parse_args()

    root = Path("data/synthetic_sem_dataset")
    pairs = load_synth_pairs(root)
    print(f"Found {len(pairs)} synthetic pairs.")

    random.seed(0)
    random.shuffle(pairs)
    pairs = pairs[:args.num_samples]
    print(f"Evaluating {len(pairs)} samples.")

    gen = Qwen3VLCodeGenerator(args.model_dir)

    exec_success = 0
    ious = []
    dices = []

    # Directory to save input-output pairs
    pairs_dir = Path("results/rq0_pairs")
    pairs_dir.mkdir(parents=True, exist_ok=True)
    saved_pairs = []
    saved_count = 0

    for img_path, _dsl_gt_path in tqdm(pairs, desc="RQ0"):
        img_bin = cv2.imread(str(img_path), cv2.IMREAD_GRAYSCALE)
        if img_bin is None:
            continue
        img_bin = (img_bin > 0).astype(np.uint8)

        pred_code = gen.generate_dsl(img_path)

        try:
            img_pred = render_program(pred_code)
        except PatternDSLRuntimeError:
            continue
        exec_success += 1

        arr_pred = (np.array(img_pred) > 0).astype(np.uint8)
        iou = iou_score(img_bin, arr_pred)
        dice = dice_score(img_bin, arr_pred)
        ious.append(iou)
        dices.append(dice)

        # Save input-output pairs
        if saved_count < args.save_pairs:
            sample_name = img_path.stem
            input_save_path = pairs_dir / f"{sample_name}_input.png"
            output_save_path = pairs_dir / f"{sample_name}_output.png"

            # Copy input image
            shutil.copy(img_path, input_save_path)

            # Save output image
            img_pred.save(output_save_path)

            saved_pairs.append({
                "sample_name": sample_name,
                "input_path": str(input_save_path),
                "output_path": str(output_save_path),
                "iou": iou,
                "dice": dice,
                "pred_code": pred_code
            })
            saved_count += 1

    n = len(pairs)
    exec_rate = exec_success / n if n > 0 else 0.0
    mean_iou = float(np.mean(ious)) if ious else 0.0
    mean_dice = float(np.mean(dices)) if dices else 0.0

    print(f"RQ0 ExecRate: {exec_rate:.4f}  ( {exec_success} / {n} )")
    print(f"RQ0 mean IoU: {mean_iou:.4f}")
    print(f"RQ0 mean Dice: {mean_dice:.4f}")
    print(f"Saved {len(saved_pairs)} input-output pairs to {pairs_dir}")

    # Save results to JSON
    results = {
        "experiment": "RQ0",
        "description": "Synthetic domain evaluation (image→code→image)",
        "timestamp": datetime.now().isoformat(),
        "model_dir": args.model_dir,
        "num_samples_evaluated": n,
        "num_samples_requested": args.num_samples,
        "metrics": {
            "exec_rate": exec_rate,
            "exec_success": exec_success,
            "mean_iou": mean_iou,
            "mean_dice": mean_dice,
            "iou_std": float(np.std(ious)) if ious else 0.0,
            "dice_std": float(np.std(dices)) if dices else 0.0
        },
        "saved_pairs": saved_pairs
    }

    output_path = Path(args.output_json)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
