"""Quantitative evaluation metrics for RACKSIGHT."""
from __future__ import annotations

import time
from typing import Callable, Iterable, TypeVar
import numpy as np

T = TypeVar("T")


def compute_iou(box_a: tuple[int, int, int, int], box_b: tuple[int, int, int, int]) -> float:
    """Compute Intersection over Union for two (x, y, w, h) bounding boxes."""
    ax, ay, aw, ah = box_a
    bx, by, bw, bh = box_b
    ix1 = max(ax, bx)
    iy1 = max(ay, by)
    ix2 = min(ax + aw, bx + bw)
    iy2 = min(ay + ah, by + bh)
    if ix2 <= ix1 or iy2 <= iy1:
        return 0.0
    inter = float((ix2 - ix1) * (iy2 - iy1))
    union = float(aw * ah + bw * bh - inter)
    return inter / union if union > 0.0 else 0.0


def evaluate_region_detection(
    predicted_boxes: list[tuple[int, int, int, int]],
    ground_truth_boxes: list[tuple[int, int, int, int]],
    iou_threshold: float = 0.3,
) -> dict[str, float]:
    """Compute TP, FP, FN, Precision, Recall, and F1 for bounding-box regions."""
    matched_gt: set[int] = set()
    tp = 0
    for pred in predicted_boxes:
        best_iou = 0.0
        best_idx = -1
        for idx, gt in enumerate(ground_truth_boxes):
            if idx in matched_gt:
                continue
            iou = compute_iou(pred, gt)
            if iou >= iou_threshold and iou > best_iou:
                best_iou = iou
                best_idx = idx
        if best_idx >= 0:
            tp += 1
            matched_gt.add(best_idx)

    fp = len(predicted_boxes) - tp
    fn = len(ground_truth_boxes) - tp
    precision = tp / (tp + fp) if (tp + fp) > 0 else (1.0 if not ground_truth_boxes else 0.0)
    recall = tp / (tp + fn) if (tp + fn) > 0 else (1.0 if not predicted_boxes else 0.0)
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
    return {
        "tp": float(tp),
        "fp": float(fp),
        "fn": float(fn),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }


def compute_map(
    per_class_evals: list[dict[str, float]],
) -> float:
    """Compute macro-averaged precision (proxy mAP at fixed IoU) across classes."""
    if not per_class_evals:
        return 0.0
    return round(float(np.mean([e["precision"] for e in per_class_evals])), 4)


def false_positive_rate(fp: int, tn: int) -> float:
    """Compute False Positive Rate = FP / (FP + TN)."""
    denom = fp + tn
    return round(fp / denom, 4) if denom > 0 else 0.0


def character_error_rate(predicted: str, ground_truth: str) -> float:
    """Compute Levenshtein Character Error Rate (CER)."""
    if not ground_truth:
        return 0.0 if not predicted else 1.0
    n, m = len(ground_truth), len(predicted)
    dp = list(range(m + 1))
    for i in range(1, n + 1):
        prev = dp[0]
        dp[0] = i
        for j in range(1, m + 1):
            cur = dp[j]
            cost = 0 if ground_truth[i - 1] == predicted[j - 1] else 1
            dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
            prev = cur
    return round(dp[m] / float(n), 4)


def exact_field_accuracy(predictions: Iterable[str], ground_truths: Iterable[str]) -> float:
    """Fraction of OCR fields matching ground truth exactly (case-insensitive, stripped)."""
    pairs = list(zip(predictions, ground_truths))
    if not pairs:
        return 0.0
    matches = sum(1 for p, g in pairs if p.strip().upper() == g.strip().upper())
    return round(matches / float(len(pairs)), 4)


def measure_latency(fn: Callable[..., T], *args, **kwargs) -> tuple[T, float]:
    """Execute `fn` and return (result, elapsed_milliseconds)."""
    t0 = time.perf_counter()
    res = fn(*args, **kwargs)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return res, round(elapsed_ms, 2)
