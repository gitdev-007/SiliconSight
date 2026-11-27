"""Shared visualization helpers for RACKSIGHT."""
from __future__ import annotations

import cv2
import numpy as np


def make_side_by_side(
    left: np.ndarray,
    right: np.ndarray,
    left_label: str = "Reference",
    right_label: str = "Inspection",
) -> np.ndarray:
    """Create a side-by-side comparison canvas with clear labels."""
    h = max(left.shape[0], right.shape[0])
    w_left, w_right = left.shape[1], right.shape[1]
    if left.shape[0] != h:
        left = cv2.resize(left, (w_left, h), interpolation=cv2.INTER_AREA)
    if right.shape[0] != h:
        right = cv2.resize(right, (w_right, h), interpolation=cv2.INTER_AREA)

    gap = 12
    header_h = 38
    canvas = np.full((h + header_h, w_left + w_right + gap, 3), (15, 23, 42), dtype=np.uint8)
    canvas[header_h : header_h + h, 0:w_left] = left
    canvas[header_h : header_h + h, w_left + gap : w_left + gap + w_right] = right

    cv2.putText(canvas, left_label, (12, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (226, 232, 240), 2, cv2.LINE_AA)
    cv2.putText(
        canvas, right_label, (w_left + gap + 12, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (196, 181, 253), 2, cv2.LINE_AA
    )
    return canvas


def blend_heatmap_overlay(base_bgr: np.ndarray, heatmap_bgr: np.ndarray, alpha: float = 0.45) -> np.ndarray:
    """Overlay a difference heatmap onto the base BGR image."""
    if heatmap_bgr.shape[:2] != base_bgr.shape[:2]:
        heatmap_bgr = cv2.resize(heatmap_bgr, (base_bgr.shape[1], base_bgr.shape[0]), interpolation=cv2.INTER_LINEAR)
    return cv2.addWeighted(base_bgr, 1.0 - alpha, heatmap_bgr, alpha, 0)
