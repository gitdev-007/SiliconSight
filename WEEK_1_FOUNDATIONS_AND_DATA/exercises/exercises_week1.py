"""Week 1 Exercises: Image Preprocessing, SSIM, and Alignment.

Run this file directly to verify your answers:
    python WEEK_1_FOUNDATIONS_AND_DATA/exercises/exercises_week1.py
"""
from __future__ import annotations

from pathlib import Path
import sys
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from racksight.inspection import inspect_pair  # noqa: E402


def exercise_1_color_and_shape(image_path: Path) -> tuple[tuple[int, ...], float]:
    """Load an image, convert to grayscale, and return (gray_shape, mean_intensity)."""
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(image_path)
    # TODO: convert img to grayscale and compute mean intensity
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gray.shape, float(np.mean(gray))


def exercise_2_threshold_sensitivity(ref: np.ndarray, obs: np.ndarray) -> dict[int, int]:
    """Run inspect_pair at thresholds [20, 38, 65] and return {threshold: region_count}."""
    counts: dict[int, int] = {}
    for thresh in (20, 38, 65):
        res = inspect_pair(ref, obs, difference_threshold=thresh, min_region_area=180, align=True)
        counts[thresh] = len(res.regions)
    return counts


def exercise_3_harmless_brightness_test(ref: np.ndarray) -> float:
    """Create a +20 brightness shifted copy of ref and return its SSIM score against ref."""
    bright = np.clip(ref.astype(np.int16) + 20, 0, 255).astype(np.uint8)
    res = inspect_pair(ref, bright, align=False)
    return res.ssim_score


if __name__ == "__main__":
    ref_path = ROOT / "common" / "data" / "sample" / "reference_rack.png"
    obs_path = ROOT / "common" / "data" / "sample" / "inspection_rack.png"
    shape, mean_val = exercise_1_color_and_shape(ref_path)
    print(f"Exercise 1 -> Gray shape: {shape}, Mean intensity: {mean_val:.2f}")

    ref_img = cv2.imread(str(ref_path))
    obs_img = cv2.imread(str(obs_path))
    print("Exercise 2 -> Region counts by threshold:", exercise_2_threshold_sensitivity(ref_img, obs_img))
    print(f"Exercise 3 -> SSIM under +20 brightness shift: {exercise_3_harmless_brightness_test(ref_img):.4f}")
