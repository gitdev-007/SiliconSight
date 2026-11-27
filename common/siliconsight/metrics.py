"""Quantitative AOI and yield evaluation metrics for SiliconSight."""
from __future__ import annotations

import time
from typing import Callable, TypeVar

T = TypeVar("T")


def compute_iou(box_a: tuple[int, int, int, int], box_b: tuple[int, int, int, int]) -> float:
    ax, ay, aw, ah = box_a
    bx, by, bw, bh = box_b
    ix1, iy1 = max(ax, bx), max(ay, by)
    ix2, iy2 = min(ax + aw, bx + bw), min(ay + ah, by + bh)
    if ix2 <= ix1 or iy2 <= iy1:
        return 0.0
    inter = float((ix2 - ix1) * (iy2 - iy1))
    union = float(aw * ah + bw * bh - inter)
    return inter / union if union > 0.0 else 0.0


def evaluate_defect_detection(
    pred_boxes: list[tuple[int, int, int, int]],
    gt_boxes: list[tuple[int, int, int, int]],
    iou_threshold: float = 0.25,
) -> dict[str, float]:
    matched_gt: set[int] = set()
    tp = 0
    for pred in pred_boxes:
        best_iou, best_idx = 0.0, -1
        for idx, gt in enumerate(gt_boxes):
            if idx in matched_gt:
                continue
            iou = compute_iou(pred, gt)
            if iou >= iou_threshold and iou > best_iou:
                best_iou, best_idx = iou, idx
        if best_idx >= 0:
            tp += 1
            matched_gt.add(best_idx)

    fp = len(pred_boxes) - tp
    fn = len(gt_boxes) - tp
    prec = tp / (tp + fp) if (tp + fp) > 0 else (1.0 if not gt_boxes else 0.0)
    rec = tp / (tp + fn) if (tp + fn) > 0 else (1.0 if not pred_boxes else 0.0)
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
    return {"tp": float(tp), "fp": float(fp), "fn": float(fn), "precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4)}


def measure_latency(fn: Callable[..., T], *args, **kwargs) -> tuple[T, float]:
    t0 = time.perf_counter()
    res = fn(*args, **kwargs)
    return res, round((time.perf_counter() - t0) * 1000.0, 2)
