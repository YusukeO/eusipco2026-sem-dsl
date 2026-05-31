import numpy as np


def iou_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """
    y_true, y_pred: {0,1} の numpy 配列
    """
    y_true = (y_true > 0).astype(np.uint8)
    y_pred = (y_pred > 0).astype(np.uint8)
    inter = np.logical_and(y_true, y_pred).sum()
    union = np.logical_or(y_true, y_pred).sum()
    if union == 0:
        return 1.0
    return float(inter) / float(union)


def dice_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    y_true = (y_true > 0).astype(np.uint8)
    y_pred = (y_pred > 0).astype(np.uint8)
    inter = np.logical_and(y_true, y_pred).sum()
    s = y_true.sum() + y_pred.sum()
    if s == 0:
        return 1.0
    return 2.0 * float(inter) / float(s)
