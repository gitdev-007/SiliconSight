"""Shared image I/O and preprocessing utilities for SiliconSight."""
from __future__ import annotations

from pathlib import Path
import cv2
import numpy as np


def load_bgr_image(path: str | Path) -> np.ndarray:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Image file not found: {p}")
    img = cv2.imread(str(p), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Could not decode image: {p}")
    return img


def save_bgr_image(image: np.ndarray, path: str | Path) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    ok = cv2.imwrite(str(p), image)
    if not ok:
        raise ValueError(f"Failed to write image to {p}")
    return p


def normalize_illumination_clahe(image: np.ndarray, clip_limit: float = 2.0) -> np.ndarray:
    """Apply CLAHE on L channel in LAB color space to suppress microscope lighting drift."""
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l_chan, a_chan, b_chan = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))
    l_eq = clahe.apply(l_chan)
    return cv2.cvtColor(cv2.merge((l_eq, a_chan, b_chan)), cv2.COLOR_LAB2BGR)


def make_side_by_side(
    left: np.ndarray,
    right: np.ndarray,
    left_label: str = "Golden Reference Die",
    right_label: str = "Inspected Die (Flagged)",
) -> np.ndarray:
    h = max(left.shape[0], right.shape[0])
    w_left, w_right = left.shape[1], right.shape[1]
    if left.shape[0] != h:
        left = cv2.resize(left, (w_left, h), interpolation=cv2.INTER_AREA)
    if right.shape[0] != h:
        right = cv2.resize(right, (w_right, h), interpolation=cv2.INTER_AREA)
    gap = 12
    header_h = 36
    canvas = np.full((h + header_h, w_left + w_right + gap, 3), (12, 17, 34), dtype=np.uint8)
    canvas[header_h : header_h + h, 0:w_left] = left
    canvas[header_h : header_h + h, w_left + gap : w_left + gap + w_right] = right
    cv2.putText(canvas, left_label, (10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (226, 232, 240), 2, cv2.LINE_AA)
    cv2.putText(canvas, right_label, (w_left + gap + 10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (196, 181, 253), 2, cv2.LINE_AA)
    return canvas
