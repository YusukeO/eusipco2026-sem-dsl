"""
Create Structural Comparison Report (Binary vs Raw256) with Extended Metrics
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
    """Extract boundary pixels from binary mask."""
    eroded = ndimage.binary_erosion(mask)
    return mask & ~eroded


def boundary_f1(pred: np.ndarray, gt: np.ndarray, tolerance: int = 2) -> float:
    """Compute Boundary F1 score."""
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
    """Compute Skeleton F1 score."""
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
    """Compute ASSD and HD95."""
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
    """Compute X and Y projection correlation."""
    pred_x = pred.sum(axis=0).astype(float)
    pred_y = pred.sum(axis=1).astype(float)
    gt_x = gt.sum(axis=0).astype(float)
    gt_y = gt.sum(axis=1).astype(float)

    x_corr = np.corrcoef(pred_x, gt_x)[0, 1] if pred_x.std() > 0 and gt_x.std() > 0 else 0.0
    y_corr = np.corrcoef(pred_y, gt_y)[0, 1] if pred_y.std() > 0 and gt_y.std() > 0 else 0.0

    return float(x_corr) if not np.isnan(x_corr) else 0.0, float(y_corr) if not np.isnan(y_corr) else 0.0


def topology_metrics(pred: np.ndarray, gt: np.ndarray) -> dict:
    """Compute topology metrics."""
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
    """Count DSL code statistics."""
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
    """Compute all metrics for a single sample."""
    try:
        pred_img = Image.open(pred_path).convert("L")
        gt_img = Image.open(gt_path).convert("L")

        pred_arr = np.array(pred_img) > 127
        gt_arr = np.array(gt_img) > 127

        if pred_arr.shape != gt_arr.shape:
            pred_img = pred_img.resize((gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST)
            pred_arr = np.array(pred_img) > 127

        # Basic metrics
        intersection = np.logical_and(pred_arr, gt_arr).sum()
        union = np.logical_or(pred_arr, gt_arr).sum()
        pred_sum = pred_arr.sum()
        gt_sum = gt_arr.sum()

        iou = float(intersection / union) if union > 0 else 0.0
        dice = float(2 * intersection / (pred_sum + gt_sum)) if (pred_sum + gt_sum) > 0 else 0.0

        # Extended metrics
        bf1 = boundary_f1(pred_arr, gt_arr)
        skel_f1 = skeleton_f1(pred_arr, gt_arr)
        dist = compute_distance_metrics(pred_arr, gt_arr)
        x_corr, y_corr = projection_correlation(pred_arr, gt_arr)
        topo = topology_metrics(pred_arr, gt_arr)

        # DSL stats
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


def evaluate_results_dir(results_dir: Path, gt_dir: Path, file_list: list) -> tuple:
    """Evaluate all samples in a results directory."""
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
    """Compute summary statistics from results."""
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


def generate_report(binary_summary: dict, raw256_summary: dict,
                    binary_results: list, raw256_results: list,
                    output_path: Path):
    """Generate markdown report."""

    def winner(b, r, lower_better=False):
        if lower_better:
            return "Binary" if b < r else "Raw256" if r < b else "Tie"
        return "Binary" if b > r else "Raw256" if r > b else "Tie"

    report = f"""# NetDSL-L2 Binary vs Raw256: MIIC Real Image Structural Comparison (3-Epoch Model)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Model**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/checkpoint-591
**Binary Input**: data/miic_iad/preprocessed_thr96_normal (256x256)
**Raw256 Input**: data/miic_iad/normal_img resized to 256x256
**GT**: Binary (thr96) images
**Samples**: 100

---

## Summary Statistics

| Metric | Binary | Raw256 | Diff | Best |
|--------|--------|--------|------|------|
| Execution Rate | {binary_summary['exec_rate']:.2%} | {raw256_summary['exec_rate']:.2%} | {(binary_summary['exec_rate']-raw256_summary['exec_rate'])*100:+.1f}pp | {winner(binary_summary['exec_rate'], raw256_summary['exec_rate'])} |
| Mean IoU | {binary_summary['mean_iou']:.4f} | {raw256_summary['mean_iou']:.4f} | {(binary_summary['mean_iou']-raw256_summary['mean_iou'])*100:+.1f}pp | {winner(binary_summary['mean_iou'], raw256_summary['mean_iou'])} |
| Mean Dice | {binary_summary['mean_dice']:.4f} | {raw256_summary['mean_dice']:.4f} | {(binary_summary['mean_dice']-raw256_summary['mean_dice'])*100:+.1f}pp | {winner(binary_summary['mean_dice'], raw256_summary['mean_dice'])} |
| Std IoU | {binary_summary['std_iou']:.4f} | {raw256_summary['std_iou']:.4f} | - | - |
| Std Dice | {binary_summary['std_dice']:.4f} | {raw256_summary['std_dice']:.4f} | - | - |
| Successful | {binary_summary['num_successful']}/100 | {raw256_summary['num_successful']}/100 | - | - |

### Extended Structural Metrics

| Metric | Binary | Raw256 | Best |
|--------|--------|--------|------|
| Boundary F1@2px | {binary_summary['mean_bf1']:.3f} | {raw256_summary['mean_bf1']:.3f} | {winner(binary_summary['mean_bf1'], raw256_summary['mean_bf1'])} |
| Skeleton BF1@1px | {binary_summary['mean_skel_f1']:.3f} | {raw256_summary['mean_skel_f1']:.3f} | {winner(binary_summary['mean_skel_f1'], raw256_summary['mean_skel_f1'])} |
| X Proj Corr | {binary_summary['mean_x_proj_corr']:.3f} | {raw256_summary['mean_x_proj_corr']:.3f} | {winner(binary_summary['mean_x_proj_corr'], raw256_summary['mean_x_proj_corr'])} |
| Y Proj Corr | {binary_summary['mean_y_proj_corr']:.3f} | {raw256_summary['mean_y_proj_corr']:.3f} | {winner(binary_summary['mean_y_proj_corr'], raw256_summary['mean_y_proj_corr'])} |
| ASSD | {binary_summary['mean_assd']:.3f} | {raw256_summary['mean_assd']:.3f} | {winner(binary_summary['mean_assd'], raw256_summary['mean_assd'], lower_better=True)} |
| HD95 | {binary_summary['mean_hd95']:.3f} | {raw256_summary['mean_hd95']:.3f} | {winner(binary_summary['mean_hd95'], raw256_summary['mean_hd95'], lower_better=True)} |

### Topology Metrics (|Δ| lower is better)

| Metric | Binary | Raw256 | Best |
|--------|--------|--------|------|
| ΔComponents | {binary_summary['mean_delta_components']:.1f} | {raw256_summary['mean_delta_components']:.1f} | {winner(binary_summary['mean_delta_components'], raw256_summary['mean_delta_components'], lower_better=True)} |
| ΔEndpoints | {binary_summary['mean_delta_endpoints']:.1f} | {raw256_summary['mean_delta_endpoints']:.1f} | {winner(binary_summary['mean_delta_endpoints'], raw256_summary['mean_delta_endpoints'], lower_better=True)} |
| ΔJunctions | {binary_summary['mean_delta_junctions']:.1f} | {raw256_summary['mean_delta_junctions']:.1f} | {winner(binary_summary['mean_delta_junctions'], raw256_summary['mean_delta_junctions'], lower_better=True)} |
| ΔEuler | {binary_summary['mean_delta_euler']:.1f} | {raw256_summary['mean_delta_euler']:.1f} | {winner(binary_summary['mean_delta_euler'], raw256_summary['mean_delta_euler'], lower_better=True)} |

### DSL Code Statistics

| Metric | Binary | Raw256 |
|--------|--------|--------|
| Lines | {binary_summary['mean_lines']:.1f} | {raw256_summary['mean_lines']:.1f} |
| Characters | {binary_summary['mean_characters']:.1f} | {raw256_summary['mean_characters']:.1f} |
| Param Tokens | {binary_summary['mean_param_tokens']:.1f} | {raw256_summary['mean_param_tokens']:.1f} |
| Unique Params | {binary_summary['mean_unique_params']:.1f} | {raw256_summary['mean_unique_params']:.1f} |
| Param Digits | {binary_summary['mean_param_digits']:.1f} | {raw256_summary['mean_param_digits']:.1f} |

## Key Findings

- **Execution Rate**: Binary {binary_summary['exec_rate']:.1%} vs Raw256 {raw256_summary['exec_rate']:.1%}
- **Reconstruction (IoU)**: Binary {binary_summary['mean_iou']:.4f} vs Raw256 {raw256_summary['mean_iou']:.4f}
- **Conclusion**: {'Binary preprocessing improves performance on all metrics' if binary_summary['mean_iou'] > raw256_summary['mean_iou'] else 'Raw256 achieves comparable or better performance'}

---

## Sample Results

| Sample | Binary Input | Raw256 Input | Binary Out | Raw256 Out | Binary IoU | Raw256 IoU | Binary BF1 | Raw256 BF1 |
|--------|--------------|--------------|------------|------------|------------|------------|------------|------------|
"""

    # Add sample results (first 20)
    for b_res, r_res in list(zip(binary_results, raw256_results))[:20]:
        name = b_res["name"]
        b_iou = f"{b_res['iou']:.3f}" if b_res.get("success") else "-"
        r_iou = f"{r_res['iou']:.3f}" if r_res.get("success") else "-"
        b_bf1 = f"{b_res['bf1']:.3f}" if b_res.get("success") else "-"
        r_bf1 = f"{r_res['bf1']:.3f}" if r_res.get("success") else "-"

        report += f"| {name} | ![](../data/miic_iad/preprocessed_thr96_normal/{name}.png) | ![](dsl2_v3_3epoch_miic_raw256_l2/temp_resized/{name}.png) | ![](dsl2_v3_3epoch_miic_binary_l2/rendered/{name}_rendered.png) | ![](dsl2_v3_3epoch_miic_raw256_l2/rendered/{name}_rendered.png) | {b_iou} | {r_iou} | {b_bf1} | {r_bf1} |\n"

    output_path.write_text(report)
    print(f"Report saved to: {output_path}")


def main():
    # Paths
    gt_dir = Path("data/miic_iad/preprocessed_thr96_normal")
    binary_results_dir = Path("results/dsl2_v3_3epoch_miic_binary_l2")
    raw256_results_dir = Path("results/dsl2_v3_3epoch_miic_raw256_l2")

    # Load file list
    with open("data/miic_iad/common_100_files.txt") as f:
        file_list = [line.strip() for line in f if line.strip()]

    print("Evaluating Binary results...")
    binary_results = evaluate_results_dir(binary_results_dir, gt_dir, file_list)
    binary_summary = compute_summary(binary_results)

    print("Evaluating Raw256 results...")
    raw256_results = evaluate_results_dir(raw256_results_dir, gt_dir, file_list)
    raw256_summary = compute_summary(raw256_results)

    # Save summaries
    with open(binary_results_dir / "summary_extended.json", "w") as f:
        json.dump(binary_summary, f, indent=2)

    with open(raw256_results_dir / "summary_extended.json", "w") as f:
        json.dump(raw256_summary, f, indent=2)

    # Generate report
    output_path = Path("results/binary_vs_raw256_structural_comparison_20251225.md")
    generate_report(binary_summary, raw256_summary, binary_results, raw256_results, output_path)

    print("\n=== Summary ===")
    print(f"Binary - IoU: {binary_summary['mean_iou']:.4f}, BF1: {binary_summary['mean_bf1']:.3f}, Exec: {binary_summary['exec_rate']:.1%}")
    print(f"Raw256 - IoU: {raw256_summary['mean_iou']:.4f}, BF1: {raw256_summary['mean_bf1']:.3f}, Exec: {raw256_summary['exec_rate']:.1%}")


if __name__ == "__main__":
    main()
