"""Reference solutions for Week 1 exercises."""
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

from common.utilities.image_io import normalize_illumination_clahe  # noqa: E402
from racksight.inspection import inspect_pair  # noqa: E402


def solution_clahe_vs_raw_brightness(ref: np.ndarray) -> dict[str, float]:
    """Compare SSIM with and without CLAHE under +25 brightness shift."""
    bright = np.clip(ref.astype(np.int16) + 25, 0, 255).astype(np.uint8)
    raw_res = inspect_pair(ref, bright, align=False)
    clahe_res = inspect_pair(
        normalize_illumination_clahe(ref),
        normalize_illumination_clahe(bright),
        align=False,
    )
    return {
        "raw_ssim": round(raw_res.ssim_score, 4),
        "raw_regions": float(len(raw_res.regions)),
        "clahe_ssim": round(clahe_res.ssim_score, 4),
        "clahe_regions": float(len(clahe_res.regions)),
    }


if __name__ == "__main__":
    ref_img = cv2.imread(str(ROOT / "common" / "data" / "sample" / "reference_rack.png"))
    print("Solution CLAHE vs Raw Brightness:", solution_clahe_vs_raw_brightness(ref_img))
