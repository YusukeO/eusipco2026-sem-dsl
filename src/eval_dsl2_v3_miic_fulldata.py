"""
Evaluate DSL2 v3 Models on MIIC Real Images - Full Data Evaluation

This script processes ALL images in the specified directories.
- Supports both Binary and Raw input images
- Always uses Binary (thr96) images as Ground Truth for fair comparison
- Extended structural metrics (BF1, SkelBF1, ASSD, HD95, Topology)
- Outputs progress to log file to avoid context overflow

Author: Claude Code
Date: 2025-12-30
"""

import argparse
import json
import logging
from pathlib import Path
from typing import Dict, List, Tuple
from tqdm import tqdm
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import skeletonize
from skimage.measure import label, regionprops

# Import runtime modules
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.dsl2_runtime import render_program_l2
from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


def setup_logging(output_dir: Path):
    """Setup logging to file."""
    log_file = output_dir / "inference.log"
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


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
        endpoints = np.sum((convolved == 11) & skel)
        junctions = np.sum((convolved >= 13) & skel)
        return endpoints, junctions

    pred_endpoints, pred_junctions = count_endpoints_junctions(pred_skel)
    gt_endpoints, gt_junctions = count_endpoints_junctions(gt_skel)

    pred_euler = pred_components - len([r for r in regionprops(pred_labeled) if r.euler_number < 1])
    gt_euler = gt_components - len([r for r in regionprops(gt_labeled) if r.euler_number < 1])

    return {
        "delta_components": int(abs(pred_components - gt_components)),
        "delta_endpoints": int(abs(pred_endpoints - gt_endpoints)),
        "delta_junctions": int(abs(pred_junctions - gt_junctions)),
        "delta_euler": int(abs(pred_euler - gt_euler))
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
    save_dsl: bool = True,
    logger: logging.Logger = None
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
        if logger:
            logger.warning(f"Error processing {input_image_path}: {e}")

    return result


def get_all_image_pairs(binary_dir: Path, raw_dir: Path, input_type: str) -> List[Tuple[Path, Path, str]]:
    """Get all image pairs (input_path, gt_path, base_name) based on input type."""
    pairs = []

    if input_type == "binary":
        # Use binary images as input, GT is same binary image
        for gt_path in sorted(binary_dir.glob("*.png")):
            base_name = gt_path.stem
            pairs.append((gt_path, gt_path, base_name))
    else:
        # Use raw images as input, GT is corresponding binary image
        for raw_path in sorted(raw_dir.glob("*.jpg")):
            base_name = raw_path.stem
            gt_path = binary_dir / f"{base_name}.png"
            if gt_path.exists():
                pairs.append((raw_path, gt_path, base_name))

    return pairs


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate DSL2 v3 model on MIIC images - Full Data"
    )
    parser.add_argument("--model-dir", type=str, required=True)
    parser.add_argument("--input-type", type=str, required=True, choices=["binary", "raw"])
    parser.add_argument("--binary-dir", type=str, default="data/miic_iad/preprocessed_thr96_normal")
    parser.add_argument("--raw-dir", type=str, default="data/miic_iad/normal_img")
    parser.add_argument("--output-dir", type=str, required=True)
    parser.add_argument("--resize-raw", action="store_true", help="Resize raw images to 256x256")
    parser.add_argument("--batch-size", type=int, default=100, help="Save checkpoint every N samples")

    args = parser.parse_args()

    binary_dir = Path(args.binary_dir)
    raw_dir = Path(args.raw_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    logger = setup_logging(output_dir)

    # Get all image pairs
    pairs = get_all_image_pairs(binary_dir, raw_dir, args.input_type)
    logger.info(f"Found {len(pairs)} image pairs")

    # Prepare temp directory for resized images
    temp_dir = None
    if args.input_type == "raw" and args.resize_raw:
        temp_dir = output_dir / "temp_resized"
        temp_dir.mkdir(parents=True, exist_ok=True)

    logger.info("=" * 60)
    logger.info("DSL2 v3 MIIC Full Data Evaluation")
    logger.info("=" * 60)
    logger.info(f"Model: {args.model_dir}")
    logger.info(f"Input Type: {args.input_type.upper()}")
    if args.input_type == "raw" and args.resize_raw:
        logger.info(f"Input Resize: 256x256")
    logger.info(f"GT Type: Binary (thr96)")
    logger.info(f"Samples: {len(pairs)}")

    logger.info("Loading model...")
    generator = DSL2CodeGenerator(args.model_dir)
    logger.info("Model loaded successfully")

    # Check for existing checkpoint
    checkpoint_path = output_dir / "checkpoint.json"
    processed_names = set()
    results = []

    if checkpoint_path.exists():
        with open(checkpoint_path, "r") as f:
            checkpoint_data = json.load(f)
            results = checkpoint_data.get("results", [])
            processed_names = set(checkpoint_data.get("processed_names", []))
        logger.info(f"Resuming from checkpoint: {len(processed_names)} samples already processed")

    # Filter out already processed samples
    pairs_to_process = [(inp, gt, name) for inp, gt, name in pairs if name not in processed_names]
    logger.info(f"Samples to process: {len(pairs_to_process)}")

    for idx, (input_path, gt_path, base_name) in enumerate(tqdm(pairs_to_process, desc="Evaluating")):
        # Resize if needed
        actual_input_path = input_path
        if args.input_type == "raw" and args.resize_raw and temp_dir:
            actual_input_path = resize_image_to_temp(input_path, (256, 256), temp_dir)

        result = evaluate_sample(generator, actual_input_path, gt_path, output_dir, logger=logger)
        result["base_name"] = base_name
        results.append(result)
        processed_names.add(base_name)

        # Save checkpoint periodically
        if (idx + 1) % args.batch_size == 0:
            with open(checkpoint_path, "w") as f:
                json.dump({
                    "results": results,
                    "processed_names": list(processed_names)
                }, f)
            logger.info(f"Checkpoint saved: {len(processed_names)} samples processed")

    # Final save
    successful = [r for r in results if r["success"]]
    exec_rate = len(successful) / len(results) if results else 0.0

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

        "mean_iou": safe_mean([r.get("iou", 0) for r in successful]),
        "std_iou": safe_std([r.get("iou", 0) for r in successful]),
        "mean_dice": safe_mean([r.get("dice", 0) for r in successful]),
        "std_dice": safe_std([r.get("dice", 0) for r in successful]),
        "mean_bf1": safe_mean([r.get("bf1", 0) for r in successful]),
        "mean_skel_f1": safe_mean([r.get("skel_f1", 0) for r in successful]),
        "mean_assd": safe_mean([r.get("assd", 0) for r in successful]),
        "mean_hd95": safe_mean([r.get("hd95", 0) for r in successful]),
        "mean_x_proj_corr": safe_mean([r.get("x_proj_corr", 0) for r in successful]),
        "mean_y_proj_corr": safe_mean([r.get("y_proj_corr", 0) for r in successful]),
        "mean_delta_components": safe_mean([r.get("delta_components", 0) for r in successful]),
        "mean_delta_endpoints": safe_mean([r.get("delta_endpoints", 0) for r in successful]),
        "mean_delta_junctions": safe_mean([r.get("delta_junctions", 0) for r in successful]),
        "mean_delta_euler": safe_mean([r.get("delta_euler", 0) for r in successful]),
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

    # Remove checkpoint after successful completion
    if checkpoint_path.exists():
        checkpoint_path.unlink()

    logger.info("")
    logger.info("=" * 60)
    logger.info("Results:")
    logger.info(f"  Total samples: {len(results)}")
    logger.info(f"  Execution rate: {exec_rate:.2%} ({len(successful)}/{len(results)})")
    logger.info(f"  Mean IoU: {summary['mean_iou']:.4f} +/- {summary['std_iou']:.4f}")
    logger.info(f"  Mean Dice: {summary['mean_dice']:.4f} +/- {summary['std_dice']:.4f}")
    logger.info(f"  Mean BF1@2px: {summary['mean_bf1']:.4f}")
    logger.info(f"  Mean Skeleton F1: {summary['mean_skel_f1']:.4f}")
    logger.info(f"  Mean ASSD: {summary['mean_assd']:.4f}")
    logger.info(f"  Mean HD95: {summary['mean_hd95']:.4f}")
    logger.info("")
    logger.info(f"Results saved to: {output_dir}")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
