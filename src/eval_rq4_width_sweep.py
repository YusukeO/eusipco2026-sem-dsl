from pathlib import Path

import cv2
import numpy as np
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt
from tqdm import tqdm

from src.pattern_dsl import render_program
from src.code_edit import scale_width_in_code


def estimate_mean_line_width(mask: np.ndarray) -> float:
    """
    skeletonize + distance transform による平均線幅推定。
    """
    skel = skeletonize(mask > 0)
    dist = distance_transform_edt(mask > 0)
    widths = 2.0 * dist[skel]
    if widths.size == 0:
        return 0.0
    return float(np.mean(widths))


def main():
    """
    RQ4: DSLコードの幅スケーリング一貫性評価。

    Quick test implementation:
    - 合成DSLファイルから少数サンプリング
    - alpha ∈ {0.5, 0.75, 1.25, 1.5} で幅スケーリング
    - 元の幅と推定された幅の比を計算して一貫性を評価
    """
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--num-samples", type=int, default=5,
                        help="Number of DSL samples to test width scaling")
    args = parser.parse_args()

    synth_root = Path("data/synthetic_sem_dataset")

    # LINE, LINE_ARRAY, BRIDGEを含むDSLファイルを収集
    dsl_files = []
    for dsl_path in synth_root.rglob("*/dsl/*.dsl"):
        content = dsl_path.read_text(encoding="utf-8")
        if any(cmd in content for cmd in ["LINE ", "LINE_ARRAY ", "BRIDGE "]):
            dsl_files.append(dsl_path)

    if not dsl_files:
        print("Error: No DSL files with LINE/LINE_ARRAY/BRIDGE found")
        return

    # サンプル数を制限
    sample_files = sorted(dsl_files)[:args.num_samples]

    print(f"RQ4: Testing width scaling on {len(sample_files)} DSL files...")
    print(f"Total available (with width primitives): {len(dsl_files)}")
    print("=" * 60)

    alphas = [0.5, 0.75, 1.25, 1.5]

    results = []

    for dsl_path in tqdm(sample_files, desc="Width scaling test"):
        try:
            # オリジナルコードと画像
            orig_code = dsl_path.read_text(encoding="utf-8")
            orig_img = render_program(orig_code)
            orig_mask = (np.array(orig_img) > 0).astype(np.uint8)
            orig_width = estimate_mean_line_width(orig_mask)

            if orig_width == 0.0:
                continue

            # 各alphaでスケーリング
            alpha_results = []
            for alpha in alphas:
                scaled_code = scale_width_in_code(orig_code, alpha)
                scaled_img = render_program(scaled_code)
                scaled_mask = (np.array(scaled_img) > 0).astype(np.uint8)
                scaled_width = estimate_mean_line_width(scaled_mask)

                if scaled_width > 0:
                    width_ratio = scaled_width / orig_width
                    alpha_results.append({
                        "alpha": alpha,
                        "orig_width": orig_width,
                        "scaled_width": scaled_width,
                        "width_ratio": width_ratio,
                        "error": abs(width_ratio - alpha)
                    })

            if alpha_results:
                results.append({
                    "file": dsl_path.name,
                    "alpha_results": alpha_results
                })

        except Exception as e:
            print(f"Warning: Failed to process {dsl_path.name}: {e}")
            continue

    if not results:
        print("Error: No successful width scaling tests")
        return

    # 結果表示
    print("\n" + "=" * 60)
    print("Width Scaling Consistency Results:")
    print("=" * 60)

    for res in results:
        print(f"\nFile: {res['file']}")
        for ar in res["alpha_results"]:
            print(f"  alpha={ar['alpha']:.2f}: "
                  f"orig_w={ar['orig_width']:.2f}, "
                  f"scaled_w={ar['scaled_width']:.2f}, "
                  f"ratio={ar['width_ratio']:.3f}, "
                  f"error={ar['error']:.3f}")

    # 全体統計
    all_errors = []
    for res in results:
        for ar in res["alpha_results"]:
            all_errors.append(ar["error"])

    print("\n" + "=" * 60)
    print(f"Overall width scaling error: {np.mean(all_errors):.4f} ± {np.std(all_errors):.4f}")
    print(f"Max error: {np.max(all_errors):.4f}")
    print(f"Min error: {np.min(all_errors):.4f}")

    print("\n" + "=" * 60)
    print("Note: This is a quick test implementation.")
    print("Full implementation would evaluate width-scaling consistency more comprehensively.")
    print("=" * 60)

    # Save results to JSON
    import json
    from datetime import datetime

    output_data = {
        "experiment": "RQ4",
        "description": "Width scaling consistency evaluation",
        "timestamp": datetime.now().isoformat(),
        "num_samples_tested": len(results),
        "num_samples_requested": args.num_samples,
        "alphas": alphas,
        "width_scaling_results": results,
        "overall_statistics": {
            "mean_error": float(np.mean(all_errors)),
            "std_error": float(np.std(all_errors)),
            "max_error": float(np.max(all_errors)),
            "min_error": float(np.min(all_errors))
        }
    }

    output_path = Path("results/rq4_results.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
