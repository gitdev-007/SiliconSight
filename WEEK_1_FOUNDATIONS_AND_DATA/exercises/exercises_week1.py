"""Week 1 Exercises: Die Image Alignment, SSIM, and Lighting Overkill."""
from __future__ import annotations

from pathlib import Path
import sys
import cv2

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import normalize_illumination_clahe  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402


def main() -> None:
    ref = cv2.imread(str(ROOT / "common/data/sample/reference_die.png"))
    demo = cv2.imread(str(ROOT / "common/data/sample/inspection_die.png"))
    bright = cv2.imread(str(ROOT / "common/data/sample/synthetic_dataset/die_05_lighting_overkill.png"))

    r_demo = inspect_die_pair(ref, demo)
    r_bright_raw = inspect_die_pair(ref, bright)
    r_bright_clahe = inspect_die_pair(normalize_illumination_clahe(ref), normalize_illumination_clahe(bright))
    print(f"Demo die -> SSIM: {r_demo.ssim_score:.4f}, regions: {len(r_demo.regions)}")
    print(f"Lighting overkill (raw) -> SSIM: {r_bright_raw.ssim_score:.4f}, regions: {len(r_bright_raw.regions)}")
    print(f"Lighting overkill (CLAHE) -> SSIM: {r_bright_clahe.ssim_score:.4f}, regions: {len(r_bright_clahe.regions)}")


if __name__ == "__main__":
    main()
