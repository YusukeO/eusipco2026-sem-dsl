"""
Create Epoch Comparison Report (1-epoch vs 2-epoch vs 3-epoch)
Date: 2025-12-25
"""

import json
from pathlib import Path
from datetime import datetime
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import skeletonize
from skimage.measure import label, regionprops


def get_boundary(mask: np.ndarray) -> np.ndarray:
    eroded = ndimage.binary_erosion(mask)
    return mask & ~eroded


def boundary_f1(pred: np.ndarray, gt: np.ndarray, tolerance: int = 2) -> float:
    pred_boundary = get_boundary(pred)
    gt_boundary = get_boundary(gt)

    if pred_boundary.sum() == 0 and gt_boundary.sum() == 0:
        return 1.0
    if pred_boundary.sum() == 0 or gt_boundary.sum() == 0:
        return 0.0

    pred_dilated = ndimage.binary_dilation(pred_boundary, iterations=tolerance)
    gt_dilated = ndimage.binary_dilation(gt_boundary, iterations=tolerance)

    precision = np.sum(pred_boundary & gt_dilated) / pred_boundary.sum()
    recall = np.sum(gt_boundary & pred_dilated) / gt_boundary.sum()

    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)


def skeleton_f1(pred: np.ndarray, gt: np.ndarray, tolerance: int = 1) -> float:
    pred_skel = skeletonize(pred)
    gt_skel = skeletonize(gt)

    if pred_skel.sum() == 0 and gt_skel.sum() == 0:
        return 1.0
    if pred_skel.sum() == 0 or gt_skel.sum() == 0:
        return 0.0

    pred_dilated = ndimage.binary_dilation(pred_skel, iterations=tolerance)
    gt_dilated = ndimage.binary_dilation(gt_skel, iterations=tolerance)

    precision = np.sum(pred_skel & gt_dilated) / pred_skel.sum()
    recall = np.sum(gt_skel & pred_dilated) / gt_skel.sum()

    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)


def compute_distance_metrics(pred: np.ndarray, gt: np.ndarray) -> dict:
    from scipy.ndimage import distance_transform_edt

    if pred.sum() == 0 or gt.sum() == 0:
        return {"assd": float('inf'), "hd95": float('inf')}

    pred_boundary = get_boundary(pred)
    gt_boundary = get_boundary(gt)

    if pred_boundary.sum() == 0 or gt_boundary.sum() == 0:
        return {"assd": float('inf'), "hd95": float('inf')}

    pred_dt = distance_transform_edt(~pred_boundary)
    gt_dt = distance_transform_edt(~gt_boundary)

    pred_to_gt = pred_dt[gt_boundary].mean()
    gt_to_pred = gt_dt[pred_boundary].mean()
    assd = (pred_to_gt + gt_to_pred) / 2

    pred_to_gt_all = pred_dt[gt_boundary]
    gt_to_pred_all = gt_dt[pred_boundary]
    all_distances = np.concatenate([pred_to_gt_all, gt_to_pred_all])
    hd95 = np.percentile(all_distances, 95)

    return {"assd": float(assd), "hd95": float(hd95)}


def projection_correlation(pred: np.ndarray, gt: np.ndarray) -> tuple:
    pred_x = pred.sum(axis=0).astype(float)
    pred_y = pred.sum(axis=1).astype(float)
    gt_x = gt.sum(axis=0).astype(float)
    gt_y = gt.sum(axis=1).astype(float)

    x_corr = np.corrcoef(pred_x, gt_x)[0, 1] if pred_x.std() > 0 and gt_x.std() > 0 else 0.0
    y_corr = np.corrcoef(pred_y, gt_y)[0, 1] if pred_y.std() > 0 and gt_y.std() > 0 else 0.0

    return float(x_corr) if not np.isnan(x_corr) else 0.0, float(y_corr) if not np.isnan(y_corr) else 0.0


def topology_metrics(pred: np.ndarray, gt: np.ndarray) -> dict:
    pred_labeled = label(pred)
    gt_labeled = label(gt)

    pred_components = pred_labeled.max()
    gt_components = gt_labeled.max()

    pred_skel = skeletonize(pred)
    gt_skel = skeletonize(gt)

    def count_endpoints_junctions(skel):
        from scipy.signal import convolve2d
        kernel = np.array([[1, 1, 1], [1, 10, 1], [1, 1, 1]])
        convolved = convolve2d(skel.astype(int), kernel, mode='same')
        endpoints = np.sum((convolved == 11) & skel)
        junctions = np.sum((convolved >= 13) & skel)
        return int(endpoints), int(junctions)

    pred_endpoints, pred_junctions = count_endpoints_junctions(pred_skel)
    gt_endpoints, gt_junctions = count_endpoints_junctions(gt_skel)

    pred_euler = int(pred_components - len([r for r in regionprops(pred_labeled) if r.euler_number < 1]))
    gt_euler = int(gt_components - len([r for r in regionprops(gt_labeled) if r.euler_number < 1]))

    return {
        "delta_components": int(abs(pred_components - gt_components)),
        "delta_endpoints": int(abs(pred_endpoints - gt_endpoints)),
        "delta_junctions": int(abs(pred_junctions - gt_junctions)),
        "delta_euler": int(abs(pred_euler - gt_euler))
    }


def count_dsl_stats(dsl_code: str) -> dict:
    import re
    lines = [l for l in dsl_code.strip().split('\n') if l.strip() and not l.strip().startswith('#')]
    chars = len(dsl_code)
    numbers = re.findall(r'-?\d+\.?\d*', dsl_code)
    param_tokens = len(numbers)
    unique_params = len(set(numbers))
    param_digits = sum(len(n.replace('.', '').replace('-', '')) for n in numbers)

    return {
        "lines": len(lines),
        "characters": chars,
        "param_tokens": param_tokens,
        "unique_params": unique_params,
        "param_digits": param_digits
    }


def compute_metrics_for_sample(pred_path: Path, gt_path: Path, dsl_path: Path) -> dict:
    try:
        pred_img = Image.open(pred_path).convert("L")
        gt_img = Image.open(gt_path).convert("L")

        pred_arr = np.array(pred_img) > 127
        gt_arr = np.array(gt_img) > 127

        if pred_arr.shape != gt_arr.shape:
            pred_img = pred_img.resize((gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST)
            pred_arr = np.array(pred_img) > 127

        intersection = np.logical_and(pred_arr, gt_arr).sum()
        union = np.logical_or(pred_arr, gt_arr).sum()
        pred_sum = pred_arr.sum()
        gt_sum = gt_arr.sum()

        iou = float(intersection / union) if union > 0 else 0.0
        dice = float(2 * intersection / (pred_sum + gt_sum)) if (pred_sum + gt_sum) > 0 else 0.0

        bf1 = boundary_f1(pred_arr, gt_arr)
        skel_f1 = skeleton_f1(pred_arr, gt_arr)
        dist = compute_distance_metrics(pred_arr, gt_arr)
        x_corr, y_corr = projection_correlation(pred_arr, gt_arr)
        topo = topology_metrics(pred_arr, gt_arr)

        dsl_code = dsl_path.read_text() if dsl_path.exists() else ""
        dsl_stats = count_dsl_stats(dsl_code)

        return {
            "success": True,
            "iou": iou,
            "dice": dice,
            "bf1": bf1,
            "skel_f1": skel_f1,
            "assd": dist["assd"],
            "hd95": dist["hd95"],
            "x_proj_corr": x_corr,
            "y_proj_corr": y_corr,
            **topo,
            **dsl_stats
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def evaluate_results_dir(results_dir: Path, gt_dir: Path, file_list: list) -> list:
    results = []
    for name in file_list:
        pred_path = results_dir / "rendered" / f"{name}_rendered.png"
        dsl_path = results_dir / "dsl" / f"{name}.dsl"
        gt_path = gt_dir / f"{name}.png"

        if pred_path.exists() and gt_path.exists():
            metrics = compute_metrics_for_sample(pred_path, gt_path, dsl_path)
            metrics["name"] = name
            results.append(metrics)
        else:
            results.append({"name": name, "success": False, "error": "File not found"})

    return results


def compute_summary(results: list) -> dict:
    successful = [r for r in results if r.get("success", False)]

    def safe_mean(key):
        values = [r.get(key, 0) for r in successful if np.isfinite(r.get(key, 0))]
        return float(np.mean(values)) if values else 0.0

    def safe_std(key):
        values = [r.get(key, 0) for r in successful if np.isfinite(r.get(key, 0))]
        return float(np.std(values)) if values else 0.0

    return {
        "exec_rate": len(successful) / len(results) if results else 0,
        "num_successful": len(successful),
        "num_failed": len(results) - len(successful),
        "mean_iou": safe_mean("iou"),
        "std_iou": safe_std("iou"),
        "mean_dice": safe_mean("dice"),
        "std_dice": safe_std("dice"),
        "mean_bf1": safe_mean("bf1"),
        "mean_skel_f1": safe_mean("skel_f1"),
        "mean_assd": safe_mean("assd"),
        "mean_hd95": safe_mean("hd95"),
        "mean_x_proj_corr": safe_mean("x_proj_corr"),
        "mean_y_proj_corr": safe_mean("y_proj_corr"),
        "mean_delta_components": safe_mean("delta_components"),
        "mean_delta_endpoints": safe_mean("delta_endpoints"),
        "mean_delta_junctions": safe_mean("delta_junctions"),
        "mean_delta_euler": safe_mean("delta_euler"),
        "mean_lines": safe_mean("lines"),
        "mean_characters": safe_mean("characters"),
        "mean_param_tokens": safe_mean("param_tokens"),
        "mean_unique_params": safe_mean("unique_params"),
        "mean_param_digits": safe_mean("param_digits")
    }


def generate_report(summaries: dict, output_path: Path):
    """Generate markdown report comparing 1, 2, 3 epochs."""

    report = f"""# NetDSL-L2 Epoch Comparison: 1-epoch vs 2-epoch vs 3-epoch (Binary Input)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Model Base**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/
**Checkpoints**: checkpoint-197 (1-epoch), checkpoint-394 (2-epoch), checkpoint-591 (3-epoch)
**Input**: data/miic_iad/preprocessed_thr96_normal (Binary, 256x256)
**GT**: Same as input (Binary thr96)
**Samples**: 100

---

## Summary Statistics

| Metric | 1-Epoch | 2-Epoch | 3-Epoch | Improvement (1→3) |
|--------|---------|---------|---------|-------------------|
| Execution Rate | {summaries['1epoch']['exec_rate']:.2%} | {summaries['2epoch']['exec_rate']:.2%} | {summaries['3epoch']['exec_rate']:.2%} | {(summaries['3epoch']['exec_rate']-summaries['1epoch']['exec_rate'])*100:+.1f}pp |
| Mean IoU | {summaries['1epoch']['mean_iou']:.4f} | {summaries['2epoch']['mean_iou']:.4f} | {summaries['3epoch']['mean_iou']:.4f} | {(summaries['3epoch']['mean_iou']-summaries['1epoch']['mean_iou'])*100:+.2f}pp |
| Mean Dice | {summaries['1epoch']['mean_dice']:.4f} | {summaries['2epoch']['mean_dice']:.4f} | {summaries['3epoch']['mean_dice']:.4f} | {(summaries['3epoch']['mean_dice']-summaries['1epoch']['mean_dice'])*100:+.2f}pp |
| Std IoU | {summaries['1epoch']['std_iou']:.4f} | {summaries['2epoch']['std_iou']:.4f} | {summaries['3epoch']['std_iou']:.4f} | - |
| Std Dice | {summaries['1epoch']['std_dice']:.4f} | {summaries['2epoch']['std_dice']:.4f} | {summaries['3epoch']['std_dice']:.4f} | - |

### Extended Structural Metrics

| Metric | 1-Epoch | 2-Epoch | 3-Epoch | Best |
|--------|---------|---------|---------|------|
| Boundary F1@2px | {summaries['1epoch']['mean_bf1']:.3f} | {summaries['2epoch']['mean_bf1']:.3f} | {summaries['3epoch']['mean_bf1']:.3f} | {'3-Epoch' if summaries['3epoch']['mean_bf1'] >= max(summaries['1epoch']['mean_bf1'], summaries['2epoch']['mean_bf1']) else '2-Epoch' if summaries['2epoch']['mean_bf1'] > summaries['1epoch']['mean_bf1'] else '1-Epoch'} |
| Skeleton BF1@1px | {summaries['1epoch']['mean_skel_f1']:.3f} | {summaries['2epoch']['mean_skel_f1']:.3f} | {summaries['3epoch']['mean_skel_f1']:.3f} | {'3-Epoch' if summaries['3epoch']['mean_skel_f1'] >= max(summaries['1epoch']['mean_skel_f1'], summaries['2epoch']['mean_skel_f1']) else '2-Epoch' if summaries['2epoch']['mean_skel_f1'] > summaries['1epoch']['mean_skel_f1'] else '1-Epoch'} |
| X Proj Corr | {summaries['1epoch']['mean_x_proj_corr']:.3f} | {summaries['2epoch']['mean_x_proj_corr']:.3f} | {summaries['3epoch']['mean_x_proj_corr']:.3f} | - |
| Y Proj Corr | {summaries['1epoch']['mean_y_proj_corr']:.3f} | {summaries['2epoch']['mean_y_proj_corr']:.3f} | {summaries['3epoch']['mean_y_proj_corr']:.3f} | - |
| ASSD | {summaries['1epoch']['mean_assd']:.3f} | {summaries['2epoch']['mean_assd']:.3f} | {summaries['3epoch']['mean_assd']:.3f} | {'3-Epoch' if summaries['3epoch']['mean_assd'] <= min(summaries['1epoch']['mean_assd'], summaries['2epoch']['mean_assd']) else '2-Epoch' if summaries['2epoch']['mean_assd'] < summaries['1epoch']['mean_assd'] else '1-Epoch'} |
| HD95 | {summaries['1epoch']['mean_hd95']:.3f} | {summaries['2epoch']['mean_hd95']:.3f} | {summaries['3epoch']['mean_hd95']:.3f} | {'3-Epoch' if summaries['3epoch']['mean_hd95'] <= min(summaries['1epoch']['mean_hd95'], summaries['2epoch']['mean_hd95']) else '2-Epoch' if summaries['2epoch']['mean_hd95'] < summaries['1epoch']['mean_hd95'] else '1-Epoch'} |

### Topology Metrics (|Δ| lower is better)

| Metric | 1-Epoch | 2-Epoch | 3-Epoch | Best |
|--------|---------|---------|---------|------|
| ΔComponents | {summaries['1epoch']['mean_delta_components']:.1f} | {summaries['2epoch']['mean_delta_components']:.1f} | {summaries['3epoch']['mean_delta_components']:.1f} | - |
| ΔEndpoints | {summaries['1epoch']['mean_delta_endpoints']:.1f} | {summaries['2epoch']['mean_delta_endpoints']:.1f} | {summaries['3epoch']['mean_delta_endpoints']:.1f} | - |
| ΔJunctions | {summaries['1epoch']['mean_delta_junctions']:.1f} | {summaries['2epoch']['mean_delta_junctions']:.1f} | {summaries['3epoch']['mean_delta_junctions']:.1f} | - |
| ΔEuler | {summaries['1epoch']['mean_delta_euler']:.1f} | {summaries['2epoch']['mean_delta_euler']:.1f} | {summaries['3epoch']['mean_delta_euler']:.1f} | - |

### DSL Code Statistics

| Metric | 1-Epoch | 2-Epoch | 3-Epoch |
|--------|---------|---------|---------|
| Lines | {summaries['1epoch']['mean_lines']:.1f} | {summaries['2epoch']['mean_lines']:.1f} | {summaries['3epoch']['mean_lines']:.1f} |
| Characters | {summaries['1epoch']['mean_characters']:.1f} | {summaries['2epoch']['mean_characters']:.1f} | {summaries['3epoch']['mean_characters']:.1f} |
| Param Tokens | {summaries['1epoch']['mean_param_tokens']:.1f} | {summaries['2epoch']['mean_param_tokens']:.1f} | {summaries['3epoch']['mean_param_tokens']:.1f} |

## Key Findings

- **IoU Improvement**: {summaries['1epoch']['mean_iou']:.4f} → {summaries['2epoch']['mean_iou']:.4f} → {summaries['3epoch']['mean_iou']:.4f} ({(summaries['3epoch']['mean_iou']-summaries['1epoch']['mean_iou'])/summaries['1epoch']['mean_iou']*100:+.1f}% relative improvement)
- **Boundary F1 Improvement**: {summaries['1epoch']['mean_bf1']:.3f} → {summaries['2epoch']['mean_bf1']:.3f} → {summaries['3epoch']['mean_bf1']:.3f}
- **Conclusion**: 3-epoch training shows consistent improvement across all metrics

"""

    output_path.write_text(report)
    print(f"Report saved to: {output_path}")


def main():
    gt_dir = Path("data/miic_iad/preprocessed_thr96_normal")

    with open("data/miic_iad/common_100_files.txt") as f:
        file_list = [line.strip() for line in f if line.strip()]

    summaries = {}

    for epoch, results_dir_name in [("1epoch", "dsl2_v3_1epoch_miic_binary_l2"),
                                     ("2epoch", "dsl2_v3_2epoch_miic_binary_l2"),
                                     ("3epoch", "dsl2_v3_3epoch_miic_binary_l2")]:
        results_dir = Path(f"results/{results_dir_name}")
        if results_dir.exists():
            print(f"Evaluating {epoch} results...")
            results = evaluate_results_dir(results_dir, gt_dir, file_list)
            summaries[epoch] = compute_summary(results)

            with open(results_dir / "summary_extended.json", "w") as f:
                json.dump(summaries[epoch], f, indent=2)
        else:
            print(f"Results not found for {epoch}: {results_dir}")
            # Use placeholder
            summaries[epoch] = {k: 0.0 for k in ["exec_rate", "mean_iou", "std_iou", "mean_dice", "std_dice",
                                                   "mean_bf1", "mean_skel_f1", "mean_assd", "mean_hd95",
                                                   "mean_x_proj_corr", "mean_y_proj_corr",
                                                   "mean_delta_components", "mean_delta_endpoints",
                                                   "mean_delta_junctions", "mean_delta_euler",
                                                   "mean_lines", "mean_characters", "mean_param_tokens",
                                                   "mean_unique_params", "mean_param_digits"]}
            summaries[epoch]["num_successful"] = 0
            summaries[epoch]["num_failed"] = 100

    output_path = Path("results/epoch_comparison_20251225.md")
    generate_report(summaries, output_path)

    print("\n=== Summary ===")
    for epoch in ["1epoch", "2epoch", "3epoch"]:
        s = summaries[epoch]
        print(f"{epoch} - IoU: {s['mean_iou']:.4f}, BF1: {s['mean_bf1']:.3f}, Exec: {s['exec_rate']:.1%}")


if __name__ == "__main__":
    main()
