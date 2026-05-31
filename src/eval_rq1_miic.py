import random
import shutil
from pathlib import Path
from typing import Dict, List

import cv2
import numpy as np
from PIL import Image
from tqdm import tqdm

from src.pattern_dsl import render_program, PatternDSLRuntimeError
from src.metrics import iou_score, dice_score
from src.qwen3_vl_infer import Qwen3VLCodeGenerator


BIN_METHODS = ["b1_otsu", "b2_global", "b3_adaptive", "b4_canny_skeleton"]


def collect_miic_masks(pre_root: Path, method: str) -> List[Path]:
    mask_dir = pre_root / method
    return sorted(
        p for p in mask_dir.rglob("*.png")
        if p.is_file()
    )


def main():
    import argparse
    import json
    from datetime import datetime

    parser = argparse.ArgumentParser()
    parser.add_argument("--num-samples", type=int, default=10, help="Number of samples to evaluate")
    parser.add_argument("--model-dir", type=str, default="checkpoints/qwen3_vl_quick_test/checkpoint-1")
    parser.add_argument("--output-json", type=str, default="results/rq1_results.json", help="Output JSON file path")
    args = parser.parse_args()

    pre_root = Path("data/miic_iad/preprocessed")
    # 基準として b1_otsu のパス一覧からサンプリングし、同じ相対パスを各手法で参照
    all_paths_b1 = collect_miic_masks(pre_root, "b1_otsu")
    random.seed(0)
    random.shuffle(all_paths_b1)
    all_paths_b1 = all_paths_b1[:args.num_samples]
    print(f"Evaluating {len(all_paths_b1)} samples across {len(BIN_METHODS)} methods.")

    method_to_paths: Dict[str, List[Path]] = {}
    for m in BIN_METHODS:
        method_to_paths[m] = []
        for p in all_paths_b1:
            rel = p.relative_to(pre_root / "b1_otsu")
            cand = pre_root / m / rel
            if cand.exists():
                method_to_paths[m].append(cand)

    gen = Qwen3VLCodeGenerator(args.model_dir)

    lambda_ = 0.3
    results = {}

    for method in BIN_METHODS:
        masks = method_to_paths[method]
        exec_success = 0
        ious = []
        dices = []

        for mask_path in tqdm(masks, desc=f"RQ1-{method}"):
            mask = cv2.imread(str(mask_path), cv2.IMREAD_GRAYSCALE)
            if mask is None:
                continue
            mask_bin = (mask > 0).astype(np.uint8)

            pred_code = gen.generate_dsl(mask_path)

            try:
                img_pred = render_program(pred_code)
            except PatternDSLRuntimeError:
                continue

            exec_success += 1
            arr_pred = (np.array(img_pred) > 0).astype(np.uint8)

            # Resize arr_pred to match mask_bin size if different
            if arr_pred.shape != mask_bin.shape:
                arr_pred = cv2.resize(arr_pred, (mask_bin.shape[1], mask_bin.shape[0]),
                                     interpolation=cv2.INTER_NEAREST)

            ious.append(iou_score(mask_bin, arr_pred))
            dices.append(dice_score(mask_bin, arr_pred))

        n = len(masks)
        exec_rate = exec_success / n if n > 0 else 0.0
        mean_iou = float(np.mean(ious)) if ious else 0.0
        mean_dice = float(np.mean(dices)) if dices else 0.0
        score = mean_iou + lambda_ * exec_rate
        results[method] = {
            "exec_rate": exec_rate,
            "exec_success": exec_success,
            "num_samples": n,
            "mean_iou": mean_iou,
            "mean_dice": mean_dice,
            "iou_std": float(np.std(ious)) if ious else 0.0,
            "dice_std": float(np.std(dices)) if dices else 0.0,
            "score": score
        }
        print(f"{method}: ExecRate={exec_rate:.4f}, IoU={mean_iou:.4f}, "
              f"Dice={mean_dice:.4f}, S={score:.4f}")

    best_method = max(results.items(), key=lambda kv: kv[1]["score"])[0]
    print(f"Best binarization method (B*): {best_method}")

    # Save results to JSON
    output_data = {
        "experiment": "RQ1",
        "description": "MIIC domain evaluation with 4 binarization methods",
        "timestamp": datetime.now().isoformat(),
        "model_dir": args.model_dir,
        "num_samples_requested": args.num_samples,
        "lambda": lambda_,
        "binarization_methods": results,
        "best_method": best_method,
        "best_score": results[best_method]["score"]
    }

    output_path = Path(args.output_json)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
