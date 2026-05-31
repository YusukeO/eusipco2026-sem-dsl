"""
Evaluate DSL2 v3 Models on MIIC Real Images with resized Raw input (256x256)

Key features:
- Resize Raw images to 256x256 before inference
- Support both Binary and Raw input images
- Always use Binary (thr96) images as Ground Truth for fair comparison
- Extended structural metrics (BF1, SkelBF1, ASSD, HD95, Topology)

Author: Claude Code
Date: 2025-12-25
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple
from tqdm import tqdm
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import skeletonize, remove_small_holes
from skimage.measure import label, regionprops

# Import runtime modules
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.dsl2_runtime import render_program_l2
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


def compute_binary_metrics(pred_img: Image.Image, gt_img: Image.Image) -> Dict[str, float]:
    """Compute IoU and Dice between two binary images."""
    if pred_img.mode != "L":
        pred_img = pred_img.convert("L")
    if gt_img.mode != "L":
        gt_img = gt_img.convert("L")

    pred_arr = np.array(pred_img) > 127
    gt_arr = np.array(gt_img) > 127

    if pred_arr.shape != gt_arr.shape:
        pred_img_resized = pred_img.resize((gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST)
        pred_arr = np.array(pred_img_resized) > 127

    intersection = np.logical_and(pred_arr, gt_arr).sum()
    union = np.logical_or(pred_arr, gt_arr).sum()
    pred_sum = pred_arr.sum()
    gt_sum = gt_arr.sum()

    iou = intersection / union if union > 0 else 0.0
    dice = (2 * intersection) / (pred_sum + gt_sum) if (pred_sum + gt_sum) > 0 else 0.0

    return {"iou": float(iou), "dice": float(dice)}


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


def compute_distance_metrics(pred: np.ndarray, gt: np.ndarray) -> Dict[str, float]:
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


def projection_correlation(pred: np.ndarray, gt: np.ndarray) -> Tuple[float, float]:
    """Compute X and Y projection correlation."""
    pred_x = pred.sum(axis=0).astype(float)
    pred_y = pred.sum(axis=1).astype(float)
    gt_x = gt.sum(axis=0).astype(float)
    gt_y = gt.sum(axis=1).astype(float)

    x_corr = np.corrcoef(pred_x, gt_x)[0, 1] if pred_x.std() > 0 and gt_x.std() > 0 else 0.0
    y_corr = np.corrcoef(pred_y, gt_y)[0, 1] if pred_y.std() > 0 and gt_y.std() > 0 else 0.0

    return float(x_corr) if not np.isnan(x_corr) else 0.0, float(y_corr) if not np.isnan(y_corr) else 0.0


def topology_metrics(pred: np.ndarray, gt: np.ndarray) -> Dict[str, float]:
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
        endpoints = np.sum((convolved == 11) & skel)  # 1 neighbor + center
        junctions = np.sum((convolved >= 13) & skel)  # 3+ neighbors + center
        return endpoints, junctions

    pred_endpoints, pred_junctions = count_endpoints_junctions(pred_skel)
    gt_endpoints, gt_junctions = count_endpoints_junctions(gt_skel)

    # Euler number
    pred_euler = pred_components - len([r for r in regionprops(pred_labeled) if r.euler_number < 1])
    gt_euler = gt_components - len([r for r in regionprops(gt_labeled) if r.euler_number < 1])

    return {
        "delta_components": abs(pred_components - gt_components),
        "delta_endpoints": abs(pred_endpoints - gt_endpoints),
        "delta_junctions": abs(pred_junctions - gt_junctions),
        "delta_euler": abs(pred_euler - gt_euler)
    }


def count_dsl_stats(dsl_code: str) -> Dict[str, int]:
    """Count DSL code statistics."""
    lines = [l for l in dsl_code.strip().split('\n') if l.strip() and not l.strip().startswith('#')]
    chars = len(dsl_code)

    import re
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


def compute_extended_metrics(pred_img: Image.Image, gt_img: Image.Image, dsl_code: str) -> Dict:
    """Compute all extended metrics."""
    if pred_img.mode != "L":
        pred_img = pred_img.convert("L")
    if gt_img.mode != "L":
        gt_img = gt_img.convert("L")

    pred_arr = np.array(pred_img) > 127
    gt_arr = np.array(gt_img) > 127

    if pred_arr.shape != gt_arr.shape:
        pred_img_resized = pred_img.resize((gt_arr.shape[1], gt_arr.shape[0]), Image.NEAREST)
        pred_arr = np.array(pred_img_resized) > 127

    metrics = {}

    # Basic metrics
    intersection = np.logical_and(pred_arr, gt_arr).sum()
    union = np.logical_or(pred_arr, gt_arr).sum()
    pred_sum = pred_arr.sum()
    gt_sum = gt_arr.sum()

    metrics["iou"] = float(intersection / union) if union > 0 else 0.0
    metrics["dice"] = float(2 * intersection / (pred_sum + gt_sum)) if (pred_sum + gt_sum) > 0 else 0.0

    # Boundary and Skeleton F1
    metrics["bf1"] = boundary_f1(pred_arr, gt_arr, tolerance=2)
    metrics["skel_f1"] = skeleton_f1(pred_arr, gt_arr, tolerance=1)

    # Distance metrics
    dist_metrics = compute_distance_metrics(pred_arr, gt_arr)
    metrics["assd"] = dist_metrics["assd"]
    metrics["hd95"] = dist_metrics["hd95"]

    # Projection correlation
    x_corr, y_corr = projection_correlation(pred_arr, gt_arr)
    metrics["x_proj_corr"] = x_corr
    metrics["y_proj_corr"] = y_corr

    # Topology
    topo = topology_metrics(pred_arr, gt_arr)
    metrics.update(topo)

    # DSL stats
    dsl_stats = count_dsl_stats(dsl_code)
    metrics.update(dsl_stats)

    return metrics


class DSL2CodeGenerator:
    """Wrapper for DSL2 code generation using LLaMA-Factory ChatModel."""

    def __init__(self, model_dir: str):
        args = dict(
            model_name_or_path=model_dir,
            template="qwen3_vl_nothink",
            finetuning_type="full"
        )
        self.chat_model = ChatModel(args)

    def _collect_text(self, responses: List) -> str:
        parts = []
        for resp in responses:
            text = getattr(resp, "response_text", None)
            if text is None:
                text = str(resp)
            parts.append(text)
        return "".join(parts)

    def generate_dsl(self, image_path: Path) -> str:
        instruction = """You are given a binary SEM-like image. Generate the NetDSL-L2 program that reproduces this image.

NetDSL-L2 Syntax:
- CANVAS W H: Set canvas size (256x256)
- WIRE2 x0 y0 base_w cap_s_len cap_s_w cap_e_len cap_e_w segments: Manhattan wiring with optional dogbone caps
  - x0, y0: start position
  - base_w: line width
  - cap_s_len, cap_s_w: start cap length and width (0 for none)
  - cap_e_len, cap_e_w: end cap length and width (0 for none)
  - segments: H length or V length sequence
- VIA x y r: Circle at (x,y) with radius r"""

        messages = [{"role": "user", "content": instruction}]
        responses = list(self.chat_model.chat(messages, images=[str(image_path)]))
        dsl_code = self._collect_text(responses)
        torch_gc()
        return dsl_code


def resize_image_to_temp(input_path: Path, target_size: Tuple[int, int], temp_dir: Path) -> Path:
    """Resize image and save to temp directory."""
    img = Image.open(input_path)
    if img.size != target_size:
        img = img.resize(target_size, Image.LANCZOS)
    temp_path = temp_dir / f"{input_path.stem}.png"
    img.save(temp_path)
    return temp_path


def evaluate_sample(
    generator: DSL2CodeGenerator,
    input_image_path: Path,
    gt_image_path: Path,
    output_dir: Path = None,
    save_dsl: bool = True
) -> Dict:
    """Evaluate a single sample with extended metrics."""
    result = {
        "input_path": str(input_image_path),
        "gt_path": str(gt_image_path),
        "success": False,
        "error": None
    }

    try:
        dsl_code = generator.generate_dsl(input_image_path)
        result["generated_code"] = dsl_code

        if save_dsl and output_dir:
            dsl_dir = output_dir / "dsl"
            dsl_dir.mkdir(parents=True, exist_ok=True)
            dsl_path = dsl_dir / f"{input_image_path.stem}.dsl"
            with open(dsl_path, "w") as f:
                f.write(dsl_code)

        rendered_img = render_program_l2(dsl_code)

        if output_dir:
            rendered_dir = output_dir / "rendered"
            rendered_dir.mkdir(parents=True, exist_ok=True)
            rendered_path = rendered_dir / f"{input_image_path.stem}_rendered.png"
            rendered_img.save(rendered_path)
            result["rendered_path"] = str(rendered_path)

        gt_img = Image.open(gt_image_path)

        # Compute all extended metrics
        metrics = compute_extended_metrics(rendered_img, gt_img, dsl_code)
        result.update(metrics)
        result["success"] = True

    except Exception as e:
        result["error"] = str(e)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate DSL2 v3 model on MIIC images with resized Raw input (256x256)"
    )
    parser.add_argument("--model-dir", type=str, required=True)
    parser.add_argument("--input-type", type=str, required=True, choices=["binary", "raw"])
    parser.add_argument("--binary-dir", type=str, default="data/miic_iad/preprocessed_thr96_normal")
    parser.add_argument("--raw-dir", type=str, default="data/miic_iad/normal_img")
    parser.add_argument("--file-list", type=str, default="data/miic_iad/common_100_files.txt")
    parser.add_argument("--output-dir", type=str, required=True)
    parser.add_argument("--num-samples", type=int, default=None)
    parser.add_argument("--resize-raw", action="store_true", help="Resize raw images to 256x256")

    args = parser.parse_args()

    binary_dir = Path(args.binary_dir)
    raw_dir = Path(args.raw_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(args.file_list, "r") as f:
        file_names = [line.strip() for line in f if line.strip()]

    if args.num_samples:
        file_names = file_names[:args.num_samples]

    # Prepare temp directory for resized images
    temp_dir = None
    if args.input_type == "raw" and args.resize_raw:
        temp_dir = output_dir / "temp_resized"
        temp_dir.mkdir(parents=True, exist_ok=True)

    input_paths = []
    gt_paths = []

    for name in file_names:
        gt_path = binary_dir / f"{name}.png"
        if not gt_path.exists():
            print(f"Warning: GT not found for {name}, skipping")
            continue

        if args.input_type == "binary":
            input_path = binary_dir / f"{name}.png"
        else:
            input_path = raw_dir / f"{name}.jpg"
            if not input_path.exists():
                input_path = raw_dir / f"{name}.png"

        if not input_path.exists():
            print(f"Warning: Input not found for {name}, skipping")
            continue

        # Resize if needed
        if args.input_type == "raw" and args.resize_raw and temp_dir:
            input_path = resize_image_to_temp(input_path, (256, 256), temp_dir)

        input_paths.append(input_path)
        gt_paths.append(gt_path)

    print("=" * 60)
    print("DSL2 v3 MIIC Evaluation (Extended Metrics)")
    print("=" * 60)
    print(f"Model: {args.model_dir}")
    print(f"Input Type: {args.input_type.upper()}")
    if args.input_type == "raw" and args.resize_raw:
        print(f"Input Resize: 256x256")
    print(f"GT Type: Binary (thr96)")
    print(f"Samples: {len(input_paths)}")
    print()

    print("Loading model...")
    generator = DSL2CodeGenerator(args.model_dir)
    print("Model loaded successfully")
    print()

    results = []
    for input_path, gt_path in tqdm(zip(input_paths, gt_paths), total=len(input_paths), desc="Evaluating"):
        result = evaluate_sample(generator, input_path, gt_path, output_dir)
        results.append(result)

    successful = [r for r in results if r["success"]]
    exec_rate = len(successful) / len(results) if results else 0.0

    # Compute aggregate statistics
    def safe_mean(values):
        finite = [v for v in values if np.isfinite(v)]
        return np.mean(finite) if finite else 0.0

    def safe_std(values):
        finite = [v for v in values if np.isfinite(v)]
        return np.std(finite) if finite else 0.0

    summary = {
        "model_dir": args.model_dir,
        "input_type": args.input_type,
        "resize_raw": args.resize_raw if args.input_type == "raw" else False,
        "gt_type": "binary_thr96",
        "num_samples": len(results),
        "exec_rate": exec_rate,
        "num_successful": len(successful),
        "num_failed": len(results) - len(successful),

        # Basic metrics
        "mean_iou": safe_mean([r.get("iou", 0) for r in successful]),
        "std_iou": safe_std([r.get("iou", 0) for r in successful]),
        "mean_dice": safe_mean([r.get("dice", 0) for r in successful]),
        "std_dice": safe_std([r.get("dice", 0) for r in successful]),

        # Extended structural metrics
        "mean_bf1": safe_mean([r.get("bf1", 0) for r in successful]),
        "mean_skel_f1": safe_mean([r.get("skel_f1", 0) for r in successful]),
        "mean_assd": safe_mean([r.get("assd", 0) for r in successful]),
        "mean_hd95": safe_mean([r.get("hd95", 0) for r in successful]),
        "mean_x_proj_corr": safe_mean([r.get("x_proj_corr", 0) for r in successful]),
        "mean_y_proj_corr": safe_mean([r.get("y_proj_corr", 0) for r in successful]),

        # Topology metrics
        "mean_delta_components": safe_mean([r.get("delta_components", 0) for r in successful]),
        "mean_delta_endpoints": safe_mean([r.get("delta_endpoints", 0) for r in successful]),
        "mean_delta_junctions": safe_mean([r.get("delta_junctions", 0) for r in successful]),
        "mean_delta_euler": safe_mean([r.get("delta_euler", 0) for r in successful]),

        # DSL stats
        "mean_lines": safe_mean([r.get("lines", 0) for r in successful]),
        "mean_characters": safe_mean([r.get("characters", 0) for r in successful]),
        "mean_param_tokens": safe_mean([r.get("param_tokens", 0) for r in successful]),
        "mean_unique_params": safe_mean([r.get("unique_params", 0) for r in successful]),
        "mean_param_digits": safe_mean([r.get("param_digits", 0) for r in successful]),
    }

    with open(output_dir / "results.json", "w") as f:
        json.dump({"summary": summary, "samples": results}, f, indent=2)

    with open(output_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print()
    print("=" * 60)
    print("Results:")
    print(f"  Total samples: {len(results)}")
    print(f"  Execution rate: {exec_rate:.2%} ({len(successful)}/{len(results)})")
    print(f"  Mean IoU: {summary['mean_iou']:.4f} +/- {summary['std_iou']:.4f}")
    print(f"  Mean Dice: {summary['mean_dice']:.4f} +/- {summary['std_dice']:.4f}")
    print(f"  Mean BF1@2px: {summary['mean_bf1']:.4f}")
    print(f"  Mean Skeleton F1: {summary['mean_skel_f1']:.4f}")
    print(f"  Mean ASSD: {summary['mean_assd']:.4f}")
    print(f"  Mean HD95: {summary['mean_hd95']:.4f}")
    print()
    print(f"Results saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
