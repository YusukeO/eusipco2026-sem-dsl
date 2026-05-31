from pathlib import Path
import numpy as np
from tqdm import tqdm

from src.geometry_stats import parse_dsl_and_render, wasserstein_1d


def main():
    """
    RQ2: 合成 DSL と MIIC 由来コードの幾何統計ドメインギャップ評価。

    Quick test implementation:
    - 合成側: data/synthetic_sem_dataset/**/dsl/*.dsl から少数サンプリング
    - 現在はMIIC由来コードがないため、合成データのみで動作確認
    - 各DSLファイルから GeometryFeatures を抽出し、基本統計を表示
    """
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--num-samples", type=int, default=10,
                        help="Number of synthetic DSL samples to analyze")
    args = parser.parse_args()

    synth_root = Path("data/synthetic_sem_dataset")

    # 合成DSLファイルを収集
    dsl_files = sorted(synth_root.rglob("*/dsl/*.dsl"))

    if not dsl_files:
        print("Error: No DSL files found in data/synthetic_sem_dataset")
        return

    # サンプル数を制限 (0以下は全サンプル)
    if args.num_samples > 0:
        sample_files = dsl_files[:args.num_samples]
    else:
        sample_files = dsl_files

    print(f"RQ2: Analyzing {len(sample_files)} synthetic DSL files...")
    print(f"Total available: {len(dsl_files)}")
    print("=" * 60)

    # 各DSLファイルから幾何特徴を抽出
    features_list = []
    for dsl_path in tqdm(sample_files, desc="Extracting features"):
        try:
            gf = parse_dsl_and_render(dsl_path)
            features_list.append(gf)
        except Exception as e:
            print(f"Warning: Failed to process {dsl_path.name}: {e}")
            continue

    if not features_list:
        print("Error: No features extracted successfully")
        return

    # 基本統計を表示
    print("\n" + "=" * 60)
    print("Geometry Statistics Summary:")
    print("=" * 60)

    # プリミティブカウントの平均
    n_line = np.mean([f.n_line for f in features_list])
    n_rect = np.mean([f.n_rect for f in features_list])
    n_circle = np.mean([f.n_circle for f in features_list])
    n_line_array = np.mean([f.n_line_array for f in features_list])
    n_via_array = np.mean([f.n_via_array for f in features_list])
    n_bridge = np.mean([f.n_bridge for f in features_list])
    n_blob = np.mean([f.n_blob for f in features_list])

    print(f"Average primitive counts:")
    print(f"  LINE: {n_line:.2f}")
    print(f"  RECT: {n_rect:.2f}")
    print(f"  CIRCLE: {n_circle:.2f}")
    print(f"  LINE_ARRAY: {n_line_array:.2f}")
    print(f"  VIA_ARRAY: {n_via_array:.2f}")
    print(f"  BRIDGE: {n_bridge:.2f}")
    print(f"  BLOB: {n_blob:.2f}")

    # Foreground ratioの平均
    fg_ratios = [f.foreground_ratio for f in features_list]
    print(f"\nForeground ratio: {np.mean(fg_ratios):.4f} ± {np.std(fg_ratios):.4f}")

    print("\n" + "=" * 60)
    print("Note: This is a quick test implementation.")
    print("Full implementation would compare synthetic vs MIIC-derived DSL distributions.")
    print("=" * 60)

    # Save results to JSON
    import json
    from datetime import datetime

    output_data = {
        "experiment": "RQ2",
        "description": "Domain gap analysis between synthetic and MIIC DSL codes",
        "timestamp": datetime.now().isoformat(),
        "num_samples_analyzed": len(features_list),
        "num_samples_requested": args.num_samples,
        "geometry_statistics": {
            "primitive_counts": {
                "LINE": float(n_line),
                "RECT": float(n_rect),
                "CIRCLE": float(n_circle),
                "LINE_ARRAY": float(n_line_array),
                "VIA_ARRAY": float(n_via_array),
                "BRIDGE": float(n_bridge),
                "BLOB": float(n_blob)
            },
            "foreground_ratio": {
                "mean": float(np.mean(fg_ratios)),
                "std": float(np.std(fg_ratios)),
                "min": float(np.min(fg_ratios)),
                "max": float(np.max(fg_ratios))
            }
        }
    }

    output_path = Path("results/rq2_results.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
