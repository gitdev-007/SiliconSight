"""Shared image I/O and preprocessing utilities for RACKSIGHT."""
from __future__ import annotations

from pathlib import Path
import cv2
import numpy as np


def load_bgr_image(path: str | Path) -> np.ndarray:
    """Load an image from disk as a BGR uint8 NumPy array."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Image file not found: {p}")
    img = cv2.imread(str(p), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Could not decode image: {p}")
    return img


def save_bgr_image(image: np.ndarray, path: str | Path) -> Path:
    """Save a BGR image to disk, creating parent directories if needed."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    ok = cv2.imwrite(str(p), image)
    if not ok:
        raise ValueError(f"Failed to write image to {p}")
    return p


def bgr_to_rgb(image: np.ndarray) -> np.ndarray:
    """Convert BGR image to RGB."""
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def normalize_illumination_clahe(image: np.ndarray, clip_limit: float = 2.0) -> np.ndarray:
    """Apply CLAHE on the L channel in LAB color space to reduce mild lighting variations."""
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l_chan, a_chan, b_chan = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))
    l_eq = clahe.apply(l_chan)
    merged = cv2.merge((l_eq, a_chan, b_chan))
    return cv2.cvtColor(merged, cv2.COLOR_LAB2BGR)


def resize_with_aspect(image: np.ndarray, max_width: int = 1280) -> np.ndarray:
    """Resize image proportionally if width exceeds max_width."""
    h, w = image.shape[:2]
    if w <= max_width:
        return image.copy()
    scale = max_width / float(w)
    new_h = max(1, int(round(h * scale)))
    return cv2.resize(image, (max_width, new_h), interpolation=cv2.INTER_AREA)
