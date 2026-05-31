"""
Post-hoc structural metrics for DSL evaluation.
Image metrics (B-G) as specified in EXTENDED_EVALUATIOM.md.
"""

import numpy as np
from scipy import ndimage
from scipy.ndimage import distance_transform_edt, distance_transform_cdt
from scipy.optimize import linear_sum_assignment
from skimage.morphology import skeletonize
from skimage import measure

EPS = 1e-9


def boundary(mask: np.ndarray) -> np.ndarray:
    """Extract boundary of a binary mask."""
    struct = np.ones((3, 3), dtype=bool)
    eroded = ndimage.binary_erosion(mask, structure=struct)
    return mask & (~eroded)


# ============================================================================
# B: Boundary metrics
# ============================================================================

def boundary_f1(gt: np.ndarray, pred: np.ndarray, tol: int = 2) -> float:
    """
    Boundary F1 (BF1) at given tolerance.
    """
    bg = boundary(gt)
    bp = boundary(pred)

    # Edge cases
    bg_sum = bg.sum()
    bp_sum = bp.sum()
    if bg_sum == 0 and bp_sum == 0:
        return 1.0
    if bg_sum == 0 or bp_sum == 0:
        return 0.0

    dt_bg = distance_transform_edt(~bg)
    dt_bp = distance_transform_edt(~bp)

    tp_p = (bp & (dt_bg <= tol)).sum()
    tp_g = (bg & (dt_bp <= tol)).sum()

    prec = tp_p / (bp_sum + EPS)
    rec = tp_g / (bg_sum + EPS)

    bf1 = 2 * prec * rec / (prec + rec + EPS)
    return float(bf1)


def assd(gt: np.ndarray, pred: np.ndarray) -> float:
    """
    Average Symmetric Surface Distance.
    Returns NaN if one boundary is empty.
    """
    bg = boundary(gt)
    bp = boundary(pred)

    bg_sum = bg.sum()
    bp_sum = bp.sum()
    if bg_sum == 0 and bp_sum == 0:
        return 0.0
    if bg_sum == 0 or bp_sum == 0:
        return float('nan')

    dt_bg = distance_transform_edt(~bg)
    dt_bp = distance_transform_edt(~bp)

    d_p_to_g = dt_bg[bp].mean()
    d_g_to_p = dt_bp[bg].mean()

    return 0.5 * (d_p_to_g + d_g_to_p)


def hd95(gt: np.ndarray, pred: np.ndarray) -> float:
    """
    95% Hausdorff Distance.
    Returns NaN if one boundary is empty.
    """
    bg = boundary(gt)
    bp = boundary(pred)

    bg_sum = bg.sum()
    bp_sum = bp.sum()
    if bg_sum == 0 and bp_sum == 0:
        return 0.0
    if bg_sum == 0 or bp_sum == 0:
        return float('nan')

    dt_bg = distance_transform_edt(~bg)
    dt_bp = distance_transform_edt(~bp)

    d_p = dt_bg[bp]
    d_g = dt_bp[bg]

    return max(np.percentile(d_p, 95), np.percentile(d_g, 95))


# ============================================================================
# C: Skeleton (centerline) metrics
# ============================================================================

def skeleton_bf1(gt: np.ndarray, pred: np.ndarray, tol: int = 1) -> float:
    """
    Skeleton BF1 at given tolerance.
    """
    skg = skeletonize(gt)
    skp = skeletonize(pred)

    skg_sum = skg.sum()
    skp_sum = skp.sum()
    if skg_sum == 0 and skp_sum == 0:
        return 1.0
    if skg_sum == 0 or skp_sum == 0:
        return 0.0

    dt_skg = distance_transform_edt(~skg)
    dt_skp = distance_transform_edt(~skp)

    tp_p = (skp & (dt_skg <= tol)).sum()
    tp_g = (skg & (dt_skp <= tol)).sum()

    prec = tp_p / (skp_sum + EPS)
    rec = tp_g / (skg_sum + EPS)

    return float(2 * prec * rec / (prec + rec + EPS))


def skeleton_chamfer_l1(gt: np.ndarray, pred: np.ndarray) -> float:
    """
    Skeleton Chamfer distance (taxicab/manhattan).
    """
    skg = skeletonize(gt)
    skp = skeletonize(pred)

    skg_sum = skg.sum()
    skp_sum = skp.sum()
    if skg_sum == 0 and skp_sum == 0:
        return 0.0
    if skg_sum == 0 or skp_sum == 0:
        return float('nan')

    dt_to_skp = distance_transform_cdt(~skp, metric='taxicab').astype(np.float32)
    dt_to_skg = distance_transform_cdt(~skg, metric='taxicab').astype(np.float32)

    d_g_to_p = dt_to_skp[skg].mean()
    d_p_to_g = dt_to_skg[skp].mean()

    return 0.5 * (d_g_to_p + d_p_to_g)


# ============================================================================
# D: Topology metrics
# ============================================================================

def delta_components(gt: np.ndarray, pred: np.ndarray) -> int:
    """
    Difference in connected component count.
    """
    struct = np.ones((3, 3), dtype=np.uint8)
    _, ncomp_gt = ndimage.label(gt, structure=struct)
    _, ncomp_pr = ndimage.label(pred, structure=struct)
    return ncomp_pr - ncomp_gt


def _skeleton_topology(skel: np.ndarray) -> tuple:
    """
    Count endpoints (degree=1) and junctions (degree>=3) on skeleton.
    """
    K = np.ones((3, 3), dtype=np.uint8)
    deg = ndimage.convolve(skel.astype(np.uint8), K, mode='constant', cval=0) - skel.astype(np.uint8)

    endpoints = (skel & (deg == 1)).sum()
    junctions = (skel & (deg >= 3)).sum()

    return int(endpoints), int(junctions)


def delta_endpoints_junctions(gt: np.ndarray, pred: np.ndarray) -> tuple:
    """
    Returns (delta_endpoints, delta_junctions).
    """
    skg = skeletonize(gt)
    skp = skeletonize(pred)

    end_gt, jun_gt = _skeleton_topology(skg)
    end_pr, jun_pr = _skeleton_topology(skp)

    return end_pr - end_gt, jun_pr - jun_gt


def delta_euler(gt: np.ndarray, pred: np.ndarray) -> int:
    """
    Difference in Euler number.
    """
    e_gt = measure.euler_number(gt, connectivity=2)
    e_pr = measure.euler_number(pred, connectivity=2)
    return e_pr - e_gt


# ============================================================================
# E: Projection (lane/stripe) metrics
# ============================================================================

def projection_metrics(gt: np.ndarray, pred: np.ndarray) -> dict:
    """
    Compute projection correlation and L1 distance for x and y axes.
    """
    x_gt = gt.sum(axis=0).astype(np.float32)
    x_pr = pred.sum(axis=0).astype(np.float32)
    y_gt = gt.sum(axis=1).astype(np.float32)
    y_pr = pred.sum(axis=1).astype(np.float32)

    # Normalize
    x_gt_n = x_gt / (x_gt.sum() + EPS)
    x_pr_n = x_pr / (x_pr.sum() + EPS)
    y_gt_n = y_gt / (y_gt.sum() + EPS)
    y_pr_n = y_pr / (y_pr.sum() + EPS)

    def corr(a, b):
        sa = a.std()
        sb = b.std()
        if sa < EPS and sb < EPS:
            return 1.0 if np.allclose(a, b) else 0.0
        if sa < EPS or sb < EPS:
            return 0.0
        return float(np.corrcoef(a, b)[0, 1])

    x_corr = corr(x_gt_n, x_pr_n)
    y_corr = corr(y_gt_n, y_pr_n)

    x_l1 = np.abs(x_gt_n - x_pr_n).sum()
    y_l1 = np.abs(y_gt_n - y_pr_n).sum()

    return {
        'x_proj_corr': x_corr,
        'y_proj_corr': y_corr,
        'x_proj_l1': float(x_l1),
        'y_proj_l1': float(y_l1),
    }


# ============================================================================
# F: Line width metrics
# ============================================================================

def width_metrics(gt: np.ndarray, pred: np.ndarray) -> dict:
    """
    Estimate line widths from skeleton and distance transform.
    """
    dt_gt = distance_transform_edt(gt)
    dt_pr = distance_transform_edt(pred)

    skg = skeletonize(gt)
    skp = skeletonize(pred)

    w_gt = 2.0 * dt_gt[skg] if skg.sum() > 0 else np.array([])
    w_pr = 2.0 * dt_pr[skp] if skp.sum() > 0 else np.array([])

    if len(w_gt) == 0 and len(w_pr) == 0:
        return {
            'width_mean_abs_err': 0.0,
            'width_p50_abs_err': 0.0,
            'width_std_abs_err': 0.0,
            'width_gt_mean': 0.0,
            'width_pr_mean': 0.0,
        }
    if len(w_gt) == 0 or len(w_pr) == 0:
        return {
            'width_mean_abs_err': float('nan'),
            'width_p50_abs_err': float('nan'),
            'width_std_abs_err': float('nan'),
            'width_gt_mean': float(w_gt.mean()) if len(w_gt) > 0 else float('nan'),
            'width_pr_mean': float(w_pr.mean()) if len(w_pr) > 0 else float('nan'),
        }

    return {
        'width_mean_abs_err': abs(w_gt.mean() - w_pr.mean()),
        'width_p50_abs_err': abs(np.median(w_gt) - np.median(w_pr)),
        'width_std_abs_err': abs(w_gt.std() - w_pr.std()),
        'width_gt_mean': float(w_gt.mean()),
        'width_pr_mean': float(w_pr.mean()),
    }


# ============================================================================
# G: VIA (circular blob) metrics
# ============================================================================

def via_metrics(gt: np.ndarray, pred: np.ndarray,
                area_min: int = 20, area_max: int = 2000,
                circularity_min: float = 0.6, tol: float = 10.0) -> dict:
    """
    Detect and match circular blobs (VIAs).
    """
    def extract_vias(mask):
        label_img, n = ndimage.label(mask, structure=np.ones((3, 3), dtype=np.uint8))
        if n == 0:
            return np.array([]).reshape(0, 2)

        props = measure.regionprops(label_img)
        centers = []
        for region in props:
            A = region.area
            if not (area_min <= A <= area_max):
                continue
            P = region.perimeter if region.perimeter > 0 else 1
            circ = (4 * np.pi * A) / (P * P + EPS)
            if circ >= circularity_min:
                cy, cx = region.centroid
                centers.append([cx, cy])

        return np.array(centers) if centers else np.array([]).reshape(0, 2)

    gtC = extract_vias(gt)
    prC = extract_vias(pred)

    Ng = len(gtC)
    Np = len(prC)

    if Ng == 0 and Np == 0:
        return {
            'via_f1': 1.0,
            'via_count_abs_err': 0,
            'via_mean_center_dist': 0.0,
            'n_via_gt': 0,
            'n_via_pred': 0,
        }
    if Ng == 0 or Np == 0:
        return {
            'via_f1': 0.0,
            'via_count_abs_err': abs(Np - Ng),
            'via_mean_center_dist': float('nan'),
            'n_via_gt': Ng,
            'n_via_pred': Np,
        }

    # Cost matrix
    D = np.zeros((Ng, Np))
    for i in range(Ng):
        for j in range(Np):
            D[i, j] = np.linalg.norm(gtC[i] - prC[j])

    ri, ci = linear_sum_assignment(D)
    matched = D[ri, ci] <= tol

    TP = matched.sum()
    FP = Np - TP
    FN = Ng - TP

    prec = TP / (TP + FP + EPS)
    rec = TP / (TP + FN + EPS)
    via_f1 = 2 * prec * rec / (prec + rec + EPS)

    if TP > 0:
        via_mean_center_dist = D[ri, ci][matched].mean()
    else:
        via_mean_center_dist = float('nan')

    return {
        'via_f1': float(via_f1),
        'via_count_abs_err': abs(Np - Ng),
        'via_mean_center_dist': float(via_mean_center_dist),
        'n_via_gt': Ng,
        'n_via_pred': Np,
    }


# ============================================================================
# Main compute function
# ============================================================================

def compute_all(gt_u8: np.ndarray, pred_u8: np.ndarray,
                boundary_tol: int = 2, skel_tol: int = 1,
                via_area_min: int = 20, via_area_max: int = 2000,
                via_circularity_min: float = 0.6, via_tol: float = 10.0) -> dict:
    """
    Compute all structural metrics.

    Args:
        gt_u8: Ground truth image (0/255 uint8)
        pred_u8: Prediction image (0/255 uint8)

    Returns:
        Dictionary with all metrics.
    """
    # Binarize
    gt = gt_u8 > 0
    pred = pred_u8 > 0

    # B: Boundary
    bf1_val = boundary_f1(gt, pred, tol=boundary_tol)
    assd_val = assd(gt, pred)
    hd95_val = hd95(gt, pred)

    # C: Skeleton
    skel_bf1_val = skeleton_bf1(gt, pred, tol=skel_tol)
    skel_chamfer_val = skeleton_chamfer_l1(gt, pred)

    # D: Topology
    d_comp = delta_components(gt, pred)
    d_end, d_jun = delta_endpoints_junctions(gt, pred)
    d_euler = delta_euler(gt, pred)

    # E: Projection
    proj = projection_metrics(gt, pred)

    # F: Width
    wmetrics = width_metrics(gt, pred)

    # G: VIA
    vmetrics = via_metrics(gt, pred,
                           area_min=via_area_min, area_max=via_area_max,
                           circularity_min=via_circularity_min, tol=via_tol)

    return {
        # B
        'bf1': bf1_val,
        'assd': assd_val,
        'hd95': hd95_val,
        # C
        'skel_bf1': skel_bf1_val,
        'skel_chamfer_l1': skel_chamfer_val,
        # D
        'delta_components': d_comp,
        'delta_endpoints': d_end,
        'delta_junctions': d_jun,
        'delta_euler': d_euler,
        # E
        'x_proj_corr': proj['x_proj_corr'],
        'y_proj_corr': proj['y_proj_corr'],
        'x_proj_l1': proj['x_proj_l1'],
        'y_proj_l1': proj['y_proj_l1'],
        # F
        'width_mean_abs_err': wmetrics['width_mean_abs_err'],
        'width_p50_abs_err': wmetrics['width_p50_abs_err'],
        'width_std_abs_err': wmetrics['width_std_abs_err'],
        # G
        'via_f1': vmetrics['via_f1'],
        'via_count_abs_err': vmetrics['via_count_abs_err'],
        'via_mean_center_dist': vmetrics['via_mean_center_dist'],
        'n_via_gt': vmetrics['n_via_gt'],
        'n_via_pred': vmetrics['n_via_pred'],
    }
