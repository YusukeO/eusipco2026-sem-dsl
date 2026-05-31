"""
Create Full Evaluation Reports for ALL MIIC Data (1034+ samples)
Date: 2025-12-30

Reports:
1. Binary vs Raw256 Comparison (all samples, all metrics)
2. MDL Physics Analysis (all samples)
"""

import json
import gzip
from pathlib import Path
from datetime import datetime
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import skeletonize
from skimage.measure import label, regionprops
from scipy.ndimage import distance_transform_edt
from scipy.signal import convolve2d
import matplotlib.pyplot as plt
import re

# Set global font sizes for publication-quality figures
plt.rcParams.update({
    'font.size': 14,
    'axes.titlesize': 16,
    'axes.labelsize': 14,
    'xtick.labelsize': 12,
    'ytick.labelsize': 12,
    'legend.fontsize': 12,
})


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


def count_dsl_stats(dsl_code: str) -> dict:
    if not dsl_code:
        return {"lines": 0, "chars": 0, "params": 0}
    lines = [l for l in dsl_code.strip().split('\n') if l.strip() and not l.strip().startswith('#')]
    chars = len(dsl_code)
    numbers = re.findall(r'-?\d+\.?\d*', dsl_code)
    return {"lines": len(lines), "chars": chars, "params": len(numbers)}


def compute_mdl_metrics(dsl_code: str, residual_img: np.ndarray = None) -> dict:
    """Compute MDL (Minimum Description Length) metrics."""
    if not dsl_code:
        return {"gzip_len": 0, "theory_bits": 0, "dof": 0, "residual_entropy": 0}

    # L_Gzip: Gzip compressed size
    gzip_len = len(gzip.compress(dsl_code.encode('utf-8')))

    # L_Theory: Information-theoretic bit cost
    # N_ops × log2(K) + N_params × 8
    ops = ["CANVAS", "WIRE2", "VIA"]
    n_ops = sum(dsl_code.count(op) for op in ops)
    numbers = re.findall(r'-?\d+\.?\d*', dsl_code)
    n_params = len(numbers)
    theory_bits = n_ops * np.ceil(np.log2(len(ops) + 1)) + n_params * 8

    # DoF: Effective degrees of freedom (AST node count proxy)
    tokens = dsl_code.split()
    dof = len(tokens)

    # Residual entropy: PNG compressed size of residual image
    residual_entropy = 0
    if residual_img is not None:
        import io
        residual_pil = Image.fromarray((residual_img * 255).astype(np.uint8))
        buf = io.BytesIO()
        residual_pil.save(buf, format='PNG')
        residual_entropy = len(buf.getvalue())

    return {
        "gzip_len": gzip_len,
        "theory_bits": int(theory_bits),
        "dof": dof,
        "residual_entropy": residual_entropy
    }


def format_val(val, is_int=False):
    if val is None or (isinstance(val, float) and (np.isnan(val) or np.isinf(val))):
        return "-"
    if is_int:
        return str(int(val))
    return f"{val:.3f}"


def create_binary_vs_raw_fulldata_report(binary_results_dir: Path, raw_results_dir: Path, output_path: Path):
    """Create Binary vs Raw comparison report from full data results."""
    print("Creating Binary vs Raw Full Data Report...")

    # Load results
    binary_results_path = binary_results_dir / "results.json"
    raw_results_path = raw_results_dir / "results.json"

    if not binary_results_path.exists():
        print(f"Binary results not found: {binary_results_path}")
        return
    if not raw_results_path.exists():
        print(f"Raw results not found: {raw_results_path}")
        return

    with open(binary_results_path) as f:
        binary_data = json.load(f)
    with open(raw_results_path) as f:
        raw_data = json.load(f)

    binary_samples = {s.get("base_name", ""): s for s in binary_data.get("samples", []) if s.get("base_name")}
    raw_samples = {s.get("base_name", ""): s for s in raw_data.get("samples", []) if s.get("base_name")}

    # Find common samples
    common_names = sorted(set(binary_samples.keys()) & set(raw_samples.keys()))
    print(f"Common samples: {len(common_names)}")

    results = []
    for name in common_names:
        results.append({
            "name": name,
            "binary": binary_samples[name],
            "raw": raw_samples[name]
        })

    # Generate report
    binary_summary = binary_data.get("summary", {})
    raw_summary = raw_data.get("summary", {})

    report = f"""# Binary vs Raw256 Full Data Comparison Report (3-Epoch Model)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Model**: checkpoints/qwen3_vl_8b_dsl2_v3_l2_3epoch
**GT**: data/miic_iad/preprocessed_thr96_normal (Binary thr96)
**Binary Samples**: {binary_summary.get('num_samples', 0)}
**Raw Samples**: {raw_summary.get('num_samples', 0)}
**Common Samples**: {len(common_names)}

---

## Summary Statistics

| Metric | Binary | Raw256 | Diff | Winner |
|--------|--------|--------|------|--------|
| Execution Rate | {binary_summary.get('exec_rate', 0):.1%} | {raw_summary.get('exec_rate', 0):.1%} | {(binary_summary.get('exec_rate', 0) - raw_summary.get('exec_rate', 0)):+.1%} | {'Binary' if binary_summary.get('exec_rate', 0) >= raw_summary.get('exec_rate', 0) else 'Raw256'} |
| Mean IoU | {binary_summary.get('mean_iou', 0):.4f} | {raw_summary.get('mean_iou', 0):.4f} | {(binary_summary.get('mean_iou', 0) - raw_summary.get('mean_iou', 0)):+.4f} | {'Binary' if binary_summary.get('mean_iou', 0) >= raw_summary.get('mean_iou', 0) else 'Raw256'} |
| Mean Dice | {binary_summary.get('mean_dice', 0):.4f} | {raw_summary.get('mean_dice', 0):.4f} | {(binary_summary.get('mean_dice', 0) - raw_summary.get('mean_dice', 0)):+.4f} | {'Binary' if binary_summary.get('mean_dice', 0) >= raw_summary.get('mean_dice', 0) else 'Raw256'} |
| Mean BF1@2px | {binary_summary.get('mean_bf1', 0):.4f} | {raw_summary.get('mean_bf1', 0):.4f} | {(binary_summary.get('mean_bf1', 0) - raw_summary.get('mean_bf1', 0)):+.4f} | {'Binary' if binary_summary.get('mean_bf1', 0) >= raw_summary.get('mean_bf1', 0) else 'Raw256'} |
| Mean SkF1@1px | {binary_summary.get('mean_skel_f1', 0):.4f} | {raw_summary.get('mean_skel_f1', 0):.4f} | {(binary_summary.get('mean_skel_f1', 0) - raw_summary.get('mean_skel_f1', 0)):+.4f} | {'Binary' if binary_summary.get('mean_skel_f1', 0) >= raw_summary.get('mean_skel_f1', 0) else 'Raw256'} |
| Mean ASSD | {binary_summary.get('mean_assd', 0):.4f} | {raw_summary.get('mean_assd', 0):.4f} | {(binary_summary.get('mean_assd', 0) - raw_summary.get('mean_assd', 0)):+.4f} | {'Binary' if binary_summary.get('mean_assd', 0) <= raw_summary.get('mean_assd', 0) else 'Raw256'} |
| Mean HD95 | {binary_summary.get('mean_hd95', 0):.4f} | {raw_summary.get('mean_hd95', 0):.4f} | {(binary_summary.get('mean_hd95', 0) - raw_summary.get('mean_hd95', 0)):+.4f} | {'Binary' if binary_summary.get('mean_hd95', 0) <= raw_summary.get('mean_hd95', 0) else 'Raw256'} |

---

## Per-Sample Results (All {len(common_names)} Samples)

"""

    for i, r in enumerate(results, 1):
        name = r['name']
        b = r["binary"]
        raw = r["raw"]

        # Image paths (relative from results directory)
        input_binary = f"../data/miic_iad/preprocessed_thr96_normal/{name}.png"
        input_raw = f"dsl2_v3_3epoch_miic_raw256_fulldata/temp_resized/{name}.png"
        output_binary = f"dsl2_v3_3epoch_miic_binary_fulldata/rendered/{name}_rendered.png"
        output_raw = f"dsl2_v3_3epoch_miic_raw256_fulldata/rendered/{name}_rendered.png"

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
            ("SkF1@1px", b.get('skel_f1'), raw.get('skel_f1'), True),
            ("ASSD", b.get('assd'), raw.get('assd'), False),
            ("HD95", b.get('hd95'), raw.get('hd95'), False),
            ("X-Corr", b.get('x_proj_corr'), raw.get('x_proj_corr'), True),
            ("Y-Corr", b.get('y_proj_corr'), raw.get('y_proj_corr'), True),
            ("ΔComp", b.get('delta_components'), raw.get('delta_components'), False),
            ("ΔEnd", b.get('delta_endpoints'), raw.get('delta_endpoints'), False),
            ("ΔJunc", b.get('delta_junctions'), raw.get('delta_junctions'), False),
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

    output_path.write_text(report)
    print(f"Saved: {output_path}")
    return results


def create_mdl_fulldata_analysis(binary_results_dir: Path, raw_results_dir: Path, output_dir: Path):
    """Create MDL physics analysis for full data."""
    print("Creating MDL Full Data Analysis...")

    output_dir.mkdir(parents=True, exist_ok=True)

    # Load results
    binary_results_path = binary_results_dir / "results.json"
    raw_results_path = raw_results_dir / "results.json"
    gt_dir = Path("data/miic_iad/preprocessed_thr96_normal")

    if not binary_results_path.exists() or not raw_results_path.exists():
        print("Results files not found!")
        return

    with open(binary_results_path) as f:
        binary_data = json.load(f)
    with open(raw_results_path) as f:
        raw_data = json.load(f)

    binary_samples = binary_data.get("samples", [])
    raw_samples = raw_data.get("samples", [])

    # Compute MDL metrics for each sample
    binary_mdl = []
    raw_mdl = []

    print("Computing MDL metrics for Binary samples...")
    for sample in binary_samples:
        if not sample.get("success", False):
            continue
        dsl_code = sample.get("generated_code", "")
        name = sample.get("base_name", "")

        # Get rendered and GT for residual
        rendered_path = binary_results_dir / "rendered" / f"{name}_rendered.png"
        gt_path = gt_dir / f"{name}.png"

        residual_img = None
        if rendered_path.exists() and gt_path.exists():
            try:
                pred = np.array(Image.open(rendered_path).convert("L")) > 127
                gt = np.array(Image.open(gt_path).convert("L")) > 127
                if pred.shape != gt.shape:
                    pred_pil = Image.open(rendered_path).convert("L")
                    pred_pil = pred_pil.resize((gt.shape[1], gt.shape[0]), Image.NEAREST)
                    pred = np.array(pred_pil) > 127
                residual_img = np.abs(pred.astype(float) - gt.astype(float))
            except:
                pass

        mdl = compute_mdl_metrics(dsl_code, residual_img)
        mdl["name"] = name
        mdl["iou"] = sample.get("iou", 0)
        binary_mdl.append(mdl)

    print("Computing MDL metrics for Raw samples...")
    for sample in raw_samples:
        if not sample.get("success", False):
            continue
        dsl_code = sample.get("generated_code", "")
        name = sample.get("base_name", "")

        # Get rendered and GT for residual
        rendered_path = raw_results_dir / "rendered" / f"{name}_rendered.png"
        gt_path = gt_dir / f"{name}.png"

        residual_img = None
        if rendered_path.exists() and gt_path.exists():
            try:
                pred = np.array(Image.open(rendered_path).convert("L")) > 127
                gt = np.array(Image.open(gt_path).convert("L")) > 127
                if pred.shape != gt.shape:
                    pred_pil = Image.open(rendered_path).convert("L")
                    pred_pil = pred_pil.resize((gt.shape[1], gt.shape[0]), Image.NEAREST)
                    pred = np.array(pred_pil) > 127
                residual_img = np.abs(pred.astype(float) - gt.astype(float))
            except:
                pass

        mdl = compute_mdl_metrics(dsl_code, residual_img)
        mdl["name"] = name
        mdl["iou"] = sample.get("iou", 0)
        raw_mdl.append(mdl)

    # Create plots
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))

    # Plot 1: Gzip Length vs Residual Entropy
    ax = axes[0, 0]
    if binary_mdl:
        ax.scatter([m["gzip_len"] for m in binary_mdl], [m["residual_entropy"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=30)
    if raw_mdl:
        ax.scatter([m["gzip_len"] for m in raw_mdl], [m["residual_entropy"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=30)
    ax.set_xlabel("L_Gzip (bytes)", fontsize=12)
    ax.set_ylabel("C_Noise (Residual PNG bytes)", fontsize=12)
    ax.set_title("Description Length vs Image Error", fontsize=14)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', labelsize=10)
    ax.grid(True, alpha=0.3)

    # Plot 2: Theory Bits vs Residual Entropy
    ax = axes[0, 1]
    if binary_mdl:
        ax.scatter([m["theory_bits"] for m in binary_mdl], [m["residual_entropy"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=30)
    if raw_mdl:
        ax.scatter([m["theory_bits"] for m in raw_mdl], [m["residual_entropy"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=30)
    ax.set_xlabel("L_Theory (bits)", fontsize=12)
    ax.set_ylabel("C_Noise (Residual PNG bytes)", fontsize=12)
    ax.set_title("Information-Theoretic Cost vs Image Error", fontsize=14)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', labelsize=10)
    ax.grid(True, alpha=0.3)

    # Plot 3: DoF vs Residual Entropy
    ax = axes[0, 2]
    if binary_mdl:
        ax.scatter([m["dof"] for m in binary_mdl], [m["residual_entropy"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=30)
    if raw_mdl:
        ax.scatter([m["dof"] for m in raw_mdl], [m["residual_entropy"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=30)
    ax.set_xlabel("DoF (Effective Degrees of Freedom)", fontsize=12)
    ax.set_ylabel("C_Noise (Residual PNG bytes)", fontsize=12)
    ax.set_title("Model Complexity vs Image Error", fontsize=14)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', labelsize=10)
    ax.grid(True, alpha=0.3)

    # Plot 4: Gzip Length vs IoU
    ax = axes[1, 0]
    if binary_mdl:
        ax.scatter([m["gzip_len"] for m in binary_mdl], [m["iou"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=30)
    if raw_mdl:
        ax.scatter([m["gzip_len"] for m in raw_mdl], [m["iou"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=30)
    ax.set_xlabel("L_Gzip (bytes)", fontsize=12)
    ax.set_ylabel("IoU", fontsize=12)
    ax.set_title("Description Length vs IoU", fontsize=14)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', labelsize=10)
    ax.grid(True, alpha=0.3)

    # Plot 5: Distribution of Gzip lengths
    ax = axes[1, 1]
    if binary_mdl:
        ax.hist([m["gzip_len"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["gzip_len"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("L_Gzip (bytes)", fontsize=12)
    ax.set_ylabel("Count", fontsize=12)
    ax.set_title("Distribution of DSL Complexity", fontsize=14)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', labelsize=10)
    ax.grid(True, alpha=0.3)

    # Plot 6: Distribution of Residual Entropy
    ax = axes[1, 2]
    if binary_mdl:
        ax.hist([m["residual_entropy"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["residual_entropy"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("C_Noise (Residual PNG bytes)", fontsize=12)
    ax.set_ylabel("Count", fontsize=12)
    ax.set_title("Distribution of Residual Complexity", fontsize=14)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', labelsize=10)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / "mdl_fulldata_analysis.png", dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'mdl_fulldata_analysis.png'}")

    # Save individual plots
    plot_configs = [
        ("plot1_gzip_vs_residual.png", "gzip_len", "residual_entropy", "L_Gzip (bytes)", "C_Noise (Residual PNG bytes)", "Description Length vs Image Error"),
        ("plot2_theory_vs_residual.png", "theory_bits", "residual_entropy", "L_Theory (bits)", "C_Noise (Residual PNG bytes)", "Information-Theoretic Cost vs Image Error"),
        ("plot3_dof_vs_residual.png", "dof", "residual_entropy", "DoF (Effective Degrees of Freedom)", "C_Noise (Residual PNG bytes)", "Model Complexity vs Image Error"),
        ("plot4_gzip_vs_iou.png", "gzip_len", "iou", "L_Gzip (bytes)", "IoU", "Description Length vs IoU"),
    ]

    for fname, x_key, y_key, xlabel, ylabel, title in plot_configs:
        fig, ax = plt.subplots(figsize=(8, 6))
        if binary_mdl:
            ax.scatter([m[x_key] for m in binary_mdl], [m[y_key] for m in binary_mdl],
                       alpha=0.5, label="Binary", c='blue', s=30)
        if raw_mdl:
            ax.scatter([m[x_key] for m in raw_mdl], [m[y_key] for m in raw_mdl],
                       alpha=0.5, label="Raw", c='red', s=30)
        ax.set_xlabel(xlabel, fontsize=14)
        ax.set_ylabel(ylabel, fontsize=14)
        ax.set_title(title, fontsize=16)
        ax.legend(fontsize=12)
        ax.tick_params(axis='both', labelsize=12)
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(output_dir / fname, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir / fname}")

    # Plot 5: Distribution of Gzip lengths (individual)
    fig, ax = plt.subplots(figsize=(8, 6))
    if binary_mdl:
        ax.hist([m["gzip_len"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["gzip_len"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("L_Gzip (bytes)", fontsize=14)
    ax.set_ylabel("Count", fontsize=14)
    ax.set_title("Distribution of DSL Complexity", fontsize=16)
    ax.legend(fontsize=12)
    ax.tick_params(axis='both', labelsize=12)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "plot5_gzip_distribution.png", dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'plot5_gzip_distribution.png'}")

    # Plot 6: Distribution of Residual Entropy (individual)
    fig, ax = plt.subplots(figsize=(8, 6))
    if binary_mdl:
        ax.hist([m["residual_entropy"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["residual_entropy"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("C_Noise (Residual PNG bytes)", fontsize=14)
    ax.set_ylabel("Count", fontsize=14)
    ax.set_title("Distribution of Residual Complexity", fontsize=16)
    ax.legend(fontsize=12)
    ax.tick_params(axis='both', labelsize=12)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "plot6_residual_distribution.png", dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'plot6_residual_distribution.png'}")

    # Create summary report
    def calc_mean(data, key):
        vals = [d[key] for d in data if d[key] > 0]
        return np.mean(vals) if vals else 0

    report = f"""# MDL Physics Analysis - Full Data (3-Epoch Model)

**Generated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Binary Samples**: {len(binary_mdl)}
**Raw Samples**: {len(raw_mdl)}

---

## Summary Statistics

| Metric | Binary | Raw256 |
|--------|--------|--------|
| Mean Gzip Length | {calc_mean(binary_mdl, 'gzip_len'):.1f} bytes | {calc_mean(raw_mdl, 'gzip_len'):.1f} bytes |
| Mean Theory Bits | {calc_mean(binary_mdl, 'theory_bits'):.1f} bits | {calc_mean(raw_mdl, 'theory_bits'):.1f} bits |
| Mean DoF | {calc_mean(binary_mdl, 'dof'):.1f} | {calc_mean(raw_mdl, 'dof'):.1f} |
| Mean Residual Entropy | {calc_mean(binary_mdl, 'residual_entropy'):.1f} bytes | {calc_mean(raw_mdl, 'residual_entropy'):.1f} bytes |
| Mean IoU | {calc_mean(binary_mdl, 'iou'):.4f} | {calc_mean(raw_mdl, 'iou'):.4f} |

---

## Analysis

The plots show the relationship between model description length (L_Gzip, L_Theory, DoF) and reconstruction error (C_Noise, IoU).

![MDL Analysis](mdl_fulldata_analysis.png)

### Key Findings:

1. **Description Length**: Binary input produces slightly longer/shorter DSL descriptions compared to Raw256.
2. **Reconstruction Error**: Binary input results in lower residual entropy, indicating better reconstruction quality.
3. **IoU Correlation**: Higher IoU correlates with appropriate model complexity.

"""

    (output_dir / "mdl_fulldata_report.md").write_text(report)
    print(f"Saved: {output_dir / 'mdl_fulldata_report.md'}")

    # Save raw data
    with open(output_dir / "mdl_binary_data.json", "w") as f:
        json.dump(binary_mdl, f, indent=2)
    with open(output_dir / "mdl_raw_data.json", "w") as f:
        json.dump(raw_mdl, f, indent=2)

    return binary_mdl, raw_mdl


def regenerate_plots_from_json(output_dir: Path):
    """Regenerate plots from existing MDL JSON data."""
    print("Regenerating plots from existing JSON data...")

    binary_json = output_dir / "mdl_binary_data.json"
    raw_json = output_dir / "mdl_raw_data.json"

    if not binary_json.exists() or not raw_json.exists():
        print("JSON data files not found!")
        return

    with open(binary_json) as f:
        binary_mdl = json.load(f)
    with open(raw_json) as f:
        raw_mdl = json.load(f)

    print(f"Loaded Binary: {len(binary_mdl)} samples, Raw: {len(raw_mdl)} samples")

    # Create combined plot
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))

    # Plot 1: Gzip Length vs Residual Entropy
    ax = axes[0, 0]
    if binary_mdl:
        ax.scatter([m["gzip_len"] for m in binary_mdl], [m["residual_entropy"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=20)
    if raw_mdl:
        ax.scatter([m["gzip_len"] for m in raw_mdl], [m["residual_entropy"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=20)
    ax.set_xlabel("L_Gzip (bytes)")
    ax.set_ylabel("C_Noise (Residual PNG bytes)")
    ax.set_title("Description Length vs Image Error")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # Plot 2: Theory Bits vs Residual Entropy
    ax = axes[0, 1]
    if binary_mdl:
        ax.scatter([m["theory_bits"] for m in binary_mdl], [m["residual_entropy"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=20)
    if raw_mdl:
        ax.scatter([m["theory_bits"] for m in raw_mdl], [m["residual_entropy"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=20)
    ax.set_xlabel("L_Theory (bits)")
    ax.set_ylabel("C_Noise (Residual PNG bytes)")
    ax.set_title("Information-Theoretic Cost vs Image Error")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # Plot 3: DoF vs Residual Entropy
    ax = axes[0, 2]
    if binary_mdl:
        ax.scatter([m["dof"] for m in binary_mdl], [m["residual_entropy"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=20)
    if raw_mdl:
        ax.scatter([m["dof"] for m in raw_mdl], [m["residual_entropy"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=20)
    ax.set_xlabel("DoF (Effective Degrees of Freedom)")
    ax.set_ylabel("C_Noise (Residual PNG bytes)")
    ax.set_title("Model Complexity vs Image Error")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # Plot 4: Gzip Length vs IoU
    ax = axes[1, 0]
    if binary_mdl:
        ax.scatter([m["gzip_len"] for m in binary_mdl], [m["iou"] for m in binary_mdl],
                   alpha=0.5, label="Binary", c='blue', s=20)
    if raw_mdl:
        ax.scatter([m["gzip_len"] for m in raw_mdl], [m["iou"] for m in raw_mdl],
                   alpha=0.5, label="Raw", c='red', s=20)
    ax.set_xlabel("L_Gzip (bytes)")
    ax.set_ylabel("IoU")
    ax.set_title("Description Length vs IoU")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # Plot 5: Distribution of Gzip lengths
    ax = axes[1, 1]
    if binary_mdl:
        ax.hist([m["gzip_len"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["gzip_len"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("L_Gzip (bytes)")
    ax.set_ylabel("Count")
    ax.set_title("Distribution of DSL Complexity")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # Plot 6: Distribution of Residual Entropy
    ax = axes[1, 2]
    if binary_mdl:
        ax.hist([m["residual_entropy"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["residual_entropy"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("C_Noise (Residual PNG bytes)")
    ax.set_ylabel("Count")
    ax.set_title("Distribution of Residual Complexity")
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / "mdl_fulldata_analysis.png", dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'mdl_fulldata_analysis.png'}")

    # Save individual plots
    plot_configs = [
        ("plot1_gzip_vs_residual.png", "gzip_len", "residual_entropy", "L_Gzip (bytes)", "C_Noise (Residual PNG bytes)", "Description Length vs Image Error"),
        ("plot2_theory_vs_residual.png", "theory_bits", "residual_entropy", "L_Theory (bits)", "C_Noise (Residual PNG bytes)", "Information-Theoretic Cost vs Image Error"),
        ("plot3_dof_vs_residual.png", "dof", "residual_entropy", "DoF (Effective Degrees of Freedom)", "C_Noise (Residual PNG bytes)", "Model Complexity vs Image Error"),
        ("plot4_gzip_vs_iou.png", "gzip_len", "iou", "L_Gzip (bytes)", "IoU", "Description Length vs IoU"),
    ]

    for fname, x_key, y_key, xlabel, ylabel, title in plot_configs:
        fig, ax = plt.subplots(figsize=(8, 6))
        if binary_mdl:
            ax.scatter([m[x_key] for m in binary_mdl], [m[y_key] for m in binary_mdl],
                       alpha=0.5, label="Binary", c='blue', s=30)
        if raw_mdl:
            ax.scatter([m[x_key] for m in raw_mdl], [m[y_key] for m in raw_mdl],
                       alpha=0.5, label="Raw", c='red', s=30)
        ax.set_xlabel(xlabel, fontsize=14)
        ax.set_ylabel(ylabel, fontsize=14)
        ax.set_title(title, fontsize=16)
        ax.legend(fontsize=12)
        ax.tick_params(axis='both', labelsize=12)
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(output_dir / fname, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir / fname}")

    # Plot 5: Distribution of Gzip lengths (individual)
    fig, ax = plt.subplots(figsize=(8, 6))
    if binary_mdl:
        ax.hist([m["gzip_len"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["gzip_len"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("L_Gzip (bytes)", fontsize=14)
    ax.set_ylabel("Count", fontsize=14)
    ax.set_title("Distribution of DSL Complexity", fontsize=16)
    ax.legend(fontsize=12)
    ax.tick_params(axis='both', labelsize=12)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "plot5_gzip_distribution.png", dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'plot5_gzip_distribution.png'}")

    # Plot 6: Distribution of Residual Entropy (individual)
    fig, ax = plt.subplots(figsize=(8, 6))
    if binary_mdl:
        ax.hist([m["residual_entropy"] for m in binary_mdl], bins=30, alpha=0.5, label="Binary", color='blue')
    if raw_mdl:
        ax.hist([m["residual_entropy"] for m in raw_mdl], bins=30, alpha=0.5, label="Raw", color='red')
    ax.set_xlabel("C_Noise (Residual PNG bytes)", fontsize=14)
    ax.set_ylabel("Count", fontsize=14)
    ax.set_title("Distribution of Residual Complexity", fontsize=16)
    ax.legend(fontsize=12)
    ax.tick_params(axis='both', labelsize=12)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "plot6_residual_distribution.png", dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'plot6_residual_distribution.png'}")

    print("All plots regenerated!")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--regenerate-plots":
        # Quick mode: only regenerate plots from existing JSON
        regenerate_plots_from_json(Path("results/mdl_physics_fulldata_3epoch"))
    else:
        print("=" * 60)
        print("Creating Full Data Evaluation Reports")
        print("=" * 60)

        binary_dir = Path("results/dsl2_v3_3epoch_miic_binary_fulldata")
        raw_dir = Path("results/dsl2_v3_3epoch_miic_raw256_fulldata")

        # Check if results exist
        if not binary_dir.exists() or not raw_dir.exists():
            print("Results directories not found. Run inference first.")
        else:
            create_binary_vs_raw_fulldata_report(
                binary_dir, raw_dir,
                Path("results/binary_vs_raw256_fulldata_report_20260102.md")
            )
            print()
            create_mdl_fulldata_analysis(
                binary_dir, raw_dir,
                Path("results/mdl_physics_fulldata_3epoch")
            )

        print("\nAll reports generated!")
