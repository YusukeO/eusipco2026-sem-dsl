"""
Create Full Evaluation Reports with All Metrics for All Samples
Date: 2025-12-26

Reports:
1. Binary vs Raw256 Comparison (100 samples, all metrics)
2. Epoch Comparison 1/2/3 (100 samples, all metrics)
3. Synthetic Evaluation (300 samples, all metrics)
"""

import json
from pathlib import Path
from datetime import datetime
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import skeletonize
from skimage.measure import label, regionprops
from scipy.ndimage import distance_transform_edt
from scipy.signal import convolve2d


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
        "delta_comp": int(abs(pred_components - gt_components)),
        "delta_end": int(abs(pred_endpoints - gt_endpoints)),
        "delta_junc": int(abs(pred_junctions - gt_junctions)),
        "delta_euler": int(abs(pred_euler - gt_euler))
    }


def count_dsl_stats(dsl_path: Path) -> dict:
    import re
    if not dsl_path.exists():
        return {"lines": 0, "chars": 0, "params": 0}
    dsl_code = dsl_path.read_text()
    lines = [l for l in dsl_code.strip().split('\n') if l.strip() and not l.strip().startswith('#')]
    chars = len(dsl_code)
    numbers = re.findall(r'-?\d+\.?\d*', dsl_code)
    return {"lines": len(lines), "chars": chars, "params": len(numbers)}


def compute_all_metrics(pred_path: Path, gt_path: Path, dsl_path: Path = None) -> dict:
    """Compute all metrics for a single sample."""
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
        skf1 = skeleton_f1(pred_arr, gt_arr)
        dist = compute_distance_metrics(pred_arr, gt_arr)
        x_corr, y_corr = projection_correlation(pred_arr, gt_arr)
        topo = topology_metrics(pred_arr, gt_arr)

        dsl_stats = count_dsl_stats(dsl_path) if dsl_path else {"lines": 0, "chars": 0, "params": 0}

        return {
            "success": True,
            "iou": iou, "dice": dice, "bf1": bf1, "skf1": skf1,
            "assd": dist["assd"], "hd95": dist["hd95"],
            "x_corr": x_corr, "y_corr": y_corr,
            **topo, **dsl_stats
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def format_val(val, is_int=False):
    """Format value for table display."""
    if val is None or (isinstance(val, float) and (np.isnan(val) or np.isinf(val))):
        return "-"
    if is_int:
        return str(int(val))
    return f"{val:.3f}"


def create_binary_vs_raw256_report():
    """Create Binary vs Raw256 comparison report with all 100 samples and all metrics."""
    print("Creating Binary vs Raw256 report...")

    gt_dir = Path("data/miic_iad/preprocessed_thr96_normal")
    binary_dir = Path("results/dsl2_v3_3epoch_miic_binary_l2")
    raw_dir = Path("results/dsl2_v3_3epoch_miic_raw256_l2")

    with open("data/miic_iad/common_100_files.txt") as f:
        file_list = [line.strip() for line in f if line.strip()]

    results = []
    for name in file_list:
        gt_path = gt_dir / f"{name}.png"
        binary_pred = binary_dir / "rendered" / f"{name}_rendered.png"
        raw_pred = raw_dir / "rendered" / f"{name}_rendered.png"
        binary_dsl = binary_dir / "dsl" / f"{name}.dsl"
        raw_dsl = raw_dir / "dsl" / f"{name}.dsl"

        binary_metrics = compute_all_metrics(binary_pred, gt_path, binary_dsl) if binary_pred.exists() else {"success": False}
        raw_metrics = compute_all_metrics(raw_pred, gt_path, raw_dsl) if raw_pred.exists() else {"success": False}

        results.append({
            "name": name,
            "binary": binary_metrics,
            "raw": raw_metrics
        })

    # Generate report
    report = f"""# Binary vs Raw256 Full Comparison Report (3-Epoch Model)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Model**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/checkpoint-591
**GT**: data/miic_iad/preprocessed_thr96_normal (Binary thr96)
**Total Samples**: {len(file_list)}

---

## Summary Statistics

"""
    # Calculate summary
    binary_success = [r for r in results if r["binary"].get("success", False)]
    raw_success = [r for r in results if r["raw"].get("success", False)]

    def calc_mean(data, key):
        vals = [d[key] for d in data if d.get("success") and np.isfinite(d.get(key, float('inf')))]
        return np.mean(vals) if vals else 0

    metrics_to_compare = [
        ("Execution Rate", len(binary_success)/len(results), len(raw_success)/len(results), True),
        ("Mean IoU", calc_mean([r["binary"] for r in results], "iou"), calc_mean([r["raw"] for r in results], "iou"), True),
        ("Mean Dice", calc_mean([r["binary"] for r in results], "dice"), calc_mean([r["raw"] for r in results], "dice"), True),
        ("Mean BF1@2px", calc_mean([r["binary"] for r in results], "bf1"), calc_mean([r["raw"] for r in results], "bf1"), True),
        ("Mean SkF1@1px", calc_mean([r["binary"] for r in results], "skf1"), calc_mean([r["raw"] for r in results], "skf1"), True),
        ("Mean ASSD", calc_mean([r["binary"] for r in results], "assd"), calc_mean([r["raw"] for r in results], "assd"), False),
        ("Mean HD95", calc_mean([r["binary"] for r in results], "hd95"), calc_mean([r["raw"] for r in results], "hd95"), False),
        ("Mean X-Corr", calc_mean([r["binary"] for r in results], "x_corr"), calc_mean([r["raw"] for r in results], "x_corr"), True),
        ("Mean Y-Corr", calc_mean([r["binary"] for r in results], "y_corr"), calc_mean([r["raw"] for r in results], "y_corr"), True),
        ("Mean ΔComp", calc_mean([r["binary"] for r in results], "delta_comp"), calc_mean([r["raw"] for r in results], "delta_comp"), False),
        ("Mean ΔEnd", calc_mean([r["binary"] for r in results], "delta_end"), calc_mean([r["raw"] for r in results], "delta_end"), False),
        ("Mean ΔJunc", calc_mean([r["binary"] for r in results], "delta_junc"), calc_mean([r["raw"] for r in results], "delta_junc"), False),
        ("Mean ΔEuler", calc_mean([r["binary"] for r in results], "delta_euler"), calc_mean([r["raw"] for r in results], "delta_euler"), False),
    ]

    report += "| Metric | Binary | Raw256 | Diff | Winner |\n"
    report += "|--------|--------|--------|------|--------|\n"
    for name, binary_val, raw_val, higher_better in metrics_to_compare:
        diff = binary_val - raw_val
        if "Rate" in name:
            winner = "Binary" if binary_val >= raw_val else "Raw256"
            report += f"| {name} | {binary_val:.1%} | {raw_val:.1%} | {diff:+.1%} | {winner} |\n"
        else:
            if higher_better:
                winner = "Binary" if binary_val >= raw_val else "Raw256"
            else:
                winner = "Binary" if binary_val <= raw_val else "Raw256"
            report += f"| {name} | {binary_val:.3f} | {raw_val:.3f} | {diff:+.3f} | {winner} |\n"

    report += "\n---\n\n## Per-Sample Results (All 100 Samples)\n\n"

    for i, r in enumerate(results, 1):
        name = r['name']
        b = r["binary"]
        raw = r["raw"]

        # Image paths
        input_binary = f"../data/miic_iad/preprocessed_thr96_normal/{name}.png"
        input_raw = f"dsl2_v3_3epoch_miic_raw256_l2/temp_resized/{name}.png"
        output_binary = f"dsl2_v3_3epoch_miic_binary_l2/rendered/{name}_rendered.png"
        output_raw = f"dsl2_v3_3epoch_miic_raw256_l2/rendered/{name}_rendered.png"

        report += f"### Sample {i}: {name}\n\n"
        report += "| Input (Binary) | Input (Raw256) | Output (Binary) | Output (Raw256) |\n"
        report += "|----------------|----------------|-----------------|------------------|\n"
        report += f"| ![B-In]({input_binary}) | ![R-In]({input_raw}) | ![B-Out]({output_binary}) | ![R-Out]({output_raw}) |\n\n"

        report += "| Metric | Binary | Raw256 | Winner |\n"
        report += "|--------|--------|--------|--------|\n"

        metrics_list = [
            ("IoU", b.get('iou'), raw.get('iou'), True),
            ("Dice", b.get('dice'), raw.get('dice'), True),
            ("BF1@2px", b.get('bf1'), raw.get('bf1'), True),
            ("SkF1@1px", b.get('skf1'), raw.get('skf1'), True),
            ("ASSD", b.get('assd'), raw.get('assd'), False),
            ("HD95", b.get('hd95'), raw.get('hd95'), False),
            ("X-Corr", b.get('x_corr'), raw.get('x_corr'), True),
            ("Y-Corr", b.get('y_corr'), raw.get('y_corr'), True),
            ("ΔComp", b.get('delta_comp'), raw.get('delta_comp'), False),
            ("ΔEnd", b.get('delta_end'), raw.get('delta_end'), False),
            ("ΔJunc", b.get('delta_junc'), raw.get('delta_junc'), False),
            ("ΔEuler", b.get('delta_euler'), raw.get('delta_euler'), False),
            ("Lines", b.get('lines'), raw.get('lines'), False),
        ]

        for metric_name, b_val, r_val, higher_better in metrics_list:
            b_str = format_val(b_val, metric_name in ["ΔComp", "ΔEnd", "ΔJunc", "ΔEuler", "Lines"])
            r_str = format_val(r_val, metric_name in ["ΔComp", "ΔEnd", "ΔJunc", "ΔEuler", "Lines"])
            if b_val is not None and r_val is not None and np.isfinite(b_val) and np.isfinite(r_val):
                if higher_better:
                    winner = "**Binary**" if b_val >= r_val else "Raw256"
                else:
                    winner = "**Binary**" if b_val <= r_val else "Raw256"
            else:
                winner = "-"
            report += f"| {metric_name} | {b_str} | {r_str} | {winner} |\n"

        report += "\n---\n\n"

    output_path = Path("results/binary_vs_raw256_full_report_20251226.md")
    output_path.write_text(report)
    print(f"Saved: {output_path}")
    return results


def create_epoch_comparison_report():
    """Create epoch comparison report with all 100 samples and all metrics."""
    print("Creating Epoch comparison report...")

    gt_dir = Path("data/miic_iad/preprocessed_thr96_normal")
    epoch_dirs = {
        "1ep": Path("results/dsl2_v3_1epoch_miic_binary_l2"),
        "2ep": Path("results/dsl2_v3_2epoch_miic_binary_l2"),
        "3ep": Path("results/dsl2_v3_3epoch_miic_binary_l2")
    }

    with open("data/miic_iad/common_100_files.txt") as f:
        file_list = [line.strip() for line in f if line.strip()]

    results = []
    for name in file_list:
        gt_path = gt_dir / f"{name}.png"
        sample_results = {"name": name}
        for epoch_name, epoch_dir in epoch_dirs.items():
            pred_path = epoch_dir / "rendered" / f"{name}_rendered.png"
            dsl_path = epoch_dir / "dsl" / f"{name}.dsl"
            if pred_path.exists():
                sample_results[epoch_name] = compute_all_metrics(pred_path, gt_path, dsl_path)
            else:
                sample_results[epoch_name] = {"success": False}
        results.append(sample_results)

    # Generate report
    report = f"""# Epoch Comparison Full Report (1-Epoch vs 2-Epoch vs 3-Epoch)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Model Base**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/
**Checkpoints**: checkpoint-197 (1-ep), checkpoint-394 (2-ep), checkpoint-591 (3-ep)
**Input**: Binary (thr96, 256x256)
**Total Samples**: {len(file_list)}

---

## Summary Statistics

"""
    def calc_mean(epoch_name, key):
        vals = [r[epoch_name].get(key, 0) for r in results if r[epoch_name].get("success") and np.isfinite(r[epoch_name].get(key, float('inf')))]
        return np.mean(vals) if vals else 0

    def calc_exec(epoch_name):
        return len([r for r in results if r[epoch_name].get("success", False)]) / len(results)

    report += "| Metric | 1-Epoch | 2-Epoch | 3-Epoch | Best |\n"
    report += "|--------|---------|---------|---------|------|\n"

    metrics = [
        ("Exec Rate", True, True),
        ("IoU", "iou", True),
        ("Dice", "dice", True),
        ("BF1@2px", "bf1", True),
        ("SkF1@1px", "skf1", True),
        ("ASSD", "assd", False),
        ("HD95", "hd95", False),
        ("X-Corr", "x_corr", True),
        ("Y-Corr", "y_corr", True),
        ("ΔComp", "delta_comp", False),
        ("ΔEnd", "delta_end", False),
        ("ΔJunc", "delta_junc", False),
        ("ΔEuler", "delta_euler", False),
    ]

    for metric_name, key, higher_better in metrics:
        if key is True:  # Exec rate
            vals = [calc_exec(ep) for ep in ["1ep", "2ep", "3ep"]]
            best_idx = np.argmax(vals)
        else:
            vals = [calc_mean(ep, key) for ep in ["1ep", "2ep", "3ep"]]
            best_idx = np.argmax(vals) if higher_better else np.argmin(vals)

        best_name = ["1-Epoch", "2-Epoch", "3-Epoch"][best_idx]

        if key is True:
            report += f"| {metric_name} | {vals[0]:.1%} | {vals[1]:.1%} | {vals[2]:.1%} | {best_name} |\n"
        else:
            report += f"| {metric_name} | {vals[0]:.3f} | {vals[1]:.3f} | {vals[2]:.3f} | {best_name} |\n"

    report += "\n---\n\n## Per-Sample Results (All 100 Samples)\n\n"

    for i, r in enumerate(results, 1):
        name = r['name']
        e1, e2, e3 = r["1ep"], r["2ep"], r["3ep"]

        # Image paths
        input_img = f"../data/miic_iad/preprocessed_thr96_normal/{name}.png"
        output_1ep = f"dsl2_v3_1epoch_miic_binary_l2/rendered/{name}_rendered.png"
        output_2ep = f"dsl2_v3_2epoch_miic_binary_l2/rendered/{name}_rendered.png"
        output_3ep = f"dsl2_v3_3epoch_miic_binary_l2/rendered/{name}_rendered.png"

        report += f"### Sample {i}: {name}\n\n"
        report += "| Input (Binary) | Output (1-Epoch) | Output (2-Epoch) | Output (3-Epoch) |\n"
        report += "|----------------|------------------|------------------|------------------|\n"
        report += f"| ![In]({input_img}) | ![1ep]({output_1ep}) | ![2ep]({output_2ep}) | ![3ep]({output_3ep}) |\n\n"

        report += "| Metric | 1-Epoch | 2-Epoch | 3-Epoch | Best |\n"
        report += "|--------|---------|---------|---------|------|\n"

        metrics_list = [
            ("IoU", e1.get('iou'), e2.get('iou'), e3.get('iou'), True),
            ("Dice", e1.get('dice'), e2.get('dice'), e3.get('dice'), True),
            ("BF1@2px", e1.get('bf1'), e2.get('bf1'), e3.get('bf1'), True),
            ("SkF1@1px", e1.get('skf1'), e2.get('skf1'), e3.get('skf1'), True),
            ("ASSD", e1.get('assd'), e2.get('assd'), e3.get('assd'), False),
            ("HD95", e1.get('hd95'), e2.get('hd95'), e3.get('hd95'), False),
            ("X-Corr", e1.get('x_corr'), e2.get('x_corr'), e3.get('x_corr'), True),
            ("Y-Corr", e1.get('y_corr'), e2.get('y_corr'), e3.get('y_corr'), True),
            ("ΔComp", e1.get('delta_comp'), e2.get('delta_comp'), e3.get('delta_comp'), False),
            ("ΔEnd", e1.get('delta_end'), e2.get('delta_end'), e3.get('delta_end'), False),
            ("ΔJunc", e1.get('delta_junc'), e2.get('delta_junc'), e3.get('delta_junc'), False),
            ("ΔEuler", e1.get('delta_euler'), e2.get('delta_euler'), e3.get('delta_euler'), False),
        ]

        for metric_name, v1, v2, v3, higher_better in metrics_list:
            is_int = metric_name in ["ΔComp", "ΔEnd", "ΔJunc", "ΔEuler"]
            s1 = format_val(v1, is_int)
            s2 = format_val(v2, is_int)
            s3 = format_val(v3, is_int)

            vals = [v1, v2, v3]
            valid_vals = [(i, v) for i, v in enumerate(vals) if v is not None and np.isfinite(v)]
            if valid_vals:
                if higher_better:
                    best_idx = max(valid_vals, key=lambda x: x[1])[0]
                else:
                    best_idx = min(valid_vals, key=lambda x: x[1])[0]
                best_name = ["**1-Epoch**", "**2-Epoch**", "**3-Epoch**"][best_idx]
            else:
                best_name = "-"

            report += f"| {metric_name} | {s1} | {s2} | {s3} | {best_name} |\n"

        report += "\n---\n\n"

    output_path = Path("results/epoch_comparison_full_report_20251226.md")
    output_path.write_text(report)
    print(f"Saved: {output_path}")
    return results


def create_synthetic_report():
    """Create synthetic evaluation report with all samples and all metrics."""
    print("Creating Synthetic evaluation report...")

    results_dir = Path("results/dsl2_v3_synth_l2")
    data_dir = Path("data/dsl2_sem_v3/eval")

    # Load from results.json and compute full metrics from rendered images
    results_json_path = results_dir / "results.json"
    if not results_json_path.exists():
        print("results.json not found!")
        return []

    with open(results_json_path) as f:
        json_data = json.load(f)

    samples_data = json_data.get("samples", [])
    print(f"Found {len(samples_data)} samples in results.json")

    results = []
    for item in samples_data:
        if not isinstance(item, dict):
            continue

        image_path = item.get("image_path", "")
        name = Path(image_path).stem if image_path else ""

        # Determine pattern
        if "vertical" in name:
            pattern = "vertical_stripe"
        elif "horizontal" in name:
            pattern = "horizontal_line"
        elif "manhattan" in name:
            pattern = "manhattan"
        else:
            pattern = "unknown"

        # GT path - directly use image_path from results.json
        gt_path = Path(image_path)
        if not gt_path.exists():
            # Try pattern directory directly (no /img/ subdir)
            gt_path = data_dir / pattern / f"{name}.png"

        # Rendered path
        rendered_path = results_dir / "rendered" / f"{name}_rendered.png"

        if rendered_path.exists() and gt_path.exists():
            metrics = compute_all_metrics(rendered_path, gt_path)
            metrics["pattern"] = pattern
            metrics["name"] = name
            results.append(metrics)
        else:
            # Use data from JSON (basic metrics only)
            results.append({
                "success": item.get("success", False),
                "iou": item.get("iou", 0),
                "dice": item.get("dice", 0),
                "bf1": 0, "skf1": 0, "assd": 0, "hd95": 0,
                "x_corr": 0, "y_corr": 0,
                "delta_comp": 0, "delta_end": 0, "delta_junc": 0, "delta_euler": 0,
                "lines": 0, "chars": 0, "params": 0,
                "pattern": pattern,
                "name": name
            })

    # Generate report
    total = len(results)
    successful = [r for r in results if r.get("success", False)]

    report = f"""# Synthetic Data Full Evaluation Report (3-Epoch Model)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Model**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch/checkpoint-591
**Data**: data/dsl2_sem_v3/eval/
**Total Samples**: {total}
**Successful**: {len(successful)}

---

## Summary Statistics

"""
    def calc_mean(key):
        vals = [r.get(key, 0) for r in successful if np.isfinite(r.get(key, float('inf')))]
        return np.mean(vals) if vals else 0

    report += "| Metric | Value |\n"
    report += "|--------|-------|\n"
    report += f"| Execution Rate | {len(successful)/total:.1%} |\n"
    report += f"| Mean IoU | {calc_mean('iou'):.4f} |\n"
    report += f"| Mean Dice | {calc_mean('dice'):.4f} |\n"
    report += f"| Mean BF1@2px | {calc_mean('bf1'):.4f} |\n"
    report += f"| Mean SkF1@1px | {calc_mean('skf1'):.4f} |\n"
    report += f"| Mean ASSD | {calc_mean('assd'):.4f} |\n"
    report += f"| Mean HD95 | {calc_mean('hd95'):.4f} |\n"
    report += f"| Mean X-Corr | {calc_mean('x_corr'):.4f} |\n"
    report += f"| Mean Y-Corr | {calc_mean('y_corr'):.4f} |\n"
    report += f"| Mean ΔComponents | {calc_mean('delta_comp'):.2f} |\n"
    report += f"| Mean ΔEndpoints | {calc_mean('delta_end'):.2f} |\n"
    report += f"| Mean ΔJunctions | {calc_mean('delta_junc'):.2f} |\n"
    report += f"| Mean ΔEuler | {calc_mean('delta_euler'):.2f} |\n"

    # Per-pattern statistics
    report += "\n### Per-Pattern Statistics\n\n"
    patterns = ["vertical_stripe", "horizontal_line", "manhattan"]
    report += "| Pattern | Count | Exec% | IoU | Dice | BF1 | SkF1 | ASSD | HD95 |\n"
    report += "|---------|-------|-------|-----|------|-----|------|------|------|\n"

    for pattern in patterns:
        pattern_results = [r for r in results if r.get("pattern") == pattern]
        pattern_success = [r for r in pattern_results if r.get("success")]
        if pattern_results:
            def pm(key):
                vals = [r.get(key, 0) for r in pattern_success if np.isfinite(r.get(key, float('inf')))]
                return np.mean(vals) if vals else 0
            exec_rate = len(pattern_success) / len(pattern_results) if pattern_results else 0
            report += f"| {pattern} | {len(pattern_results)} | {exec_rate:.1%} | {pm('iou'):.3f} | {pm('dice'):.3f} | {pm('bf1'):.3f} | {pm('skf1'):.3f} | {pm('assd'):.2f} | {pm('hd95'):.2f} |\n"

    report += f"\n---\n\n## Per-Sample Results (All {total} Samples)\n\n"

    for i, r in enumerate(results, 1):
        name = r.get('name', '')
        pattern = r.get('pattern', '')
        pattern_short = {"vertical_stripe": "VS", "horizontal_line": "HL", "manhattan": "MH"}.get(pattern, "?")

        # Image paths
        input_img = f"../data/dsl2_sem_v3/eval/{pattern}/{name}.png"
        output_img = f"dsl2_v3_synth_l2/rendered/{name}_rendered.png"

        report += f"### Sample {i}: {name} ({pattern_short})\n\n"
        report += "| Input (GT) | Output (Rendered) |\n"
        report += "|------------|-------------------|\n"
        report += f"| ![In]({input_img}) | ![Out]({output_img}) |\n\n"

        report += "| Metric | Value |\n"
        report += "|--------|-------|\n"
        report += f"| IoU | {format_val(r.get('iou'))} |\n"
        report += f"| Dice | {format_val(r.get('dice'))} |\n"
        report += f"| BF1@2px | {format_val(r.get('bf1'))} |\n"
        report += f"| SkF1@1px | {format_val(r.get('skf1'))} |\n"
        report += f"| ASSD | {format_val(r.get('assd'))} |\n"
        report += f"| HD95 | {format_val(r.get('hd95'))} |\n"
        report += f"| X-Corr | {format_val(r.get('x_corr'))} |\n"
        report += f"| Y-Corr | {format_val(r.get('y_corr'))} |\n"
        report += f"| ΔComp | {format_val(r.get('delta_comp'), True)} |\n"
        report += f"| ΔEnd | {format_val(r.get('delta_end'), True)} |\n"
        report += f"| ΔJunc | {format_val(r.get('delta_junc'), True)} |\n"
        report += f"| ΔEuler | {format_val(r.get('delta_euler'), True)} |\n"

        report += "\n---\n\n"

    output_path = Path("results/synthetic_full_report_20251226.md")
    output_path.write_text(report)
    print(f"Saved: {output_path}")
    return results


if __name__ == "__main__":
    print("=" * 60)
    print("Creating Full Evaluation Reports")
    print("=" * 60)

    create_binary_vs_raw256_report()
    print()
    create_epoch_comparison_report()
    print()
    create_synthetic_report()

    print("\nAll reports generated!")
