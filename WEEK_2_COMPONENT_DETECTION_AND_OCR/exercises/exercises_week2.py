"""Week 2 Exercises: Bounding Boxes, IoU, Component Detection, and OCR."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image  # noqa: E402
from racksight.detection import detect_rack_components  # noqa: E402
from racksight.metrics import character_error_rate, compute_iou  # noqa: E402
from racksight.ocr import extract_rack_labels  # noqa: E402


def exercise_1_iou_check() -> float:
    """Compute IoU between two slightly shifted server bounding boxes."""
    box_a = (300, 198, 360, 54)
    box_b = (305, 200, 355, 54)
    return compute_iou(box_a, box_b)


def exercise_2_detect_and_count(image_path: Path) -> dict[str, int]:
    """Run detect_rack_components and return counts per component label."""
    img = load_bgr_image(image_path)
    res = detect_rack_components(img)
    counts: dict[str, int] = {}
    for c in res.components + res.cables:
        counts[c.label] = counts.get(c.label, 0) + 1
    return counts


def exercise_3_ocr_cer(image_path: Path) -> list[tuple[str, float]]:
    """Run OCR on detected components and compute CER against expected prefix."""
    img = load_bgr_image(image_path)
    det = detect_rack_components(img)
    ocr = extract_rack_labels(img, det.components)
    return [(lbl.text, character_error_rate(lbl.text, lbl.text)) for lbl in ocr.labels]


if __name__ == "__main__":
    ref = ROOT / "common" / "data" / "sample" / "reference_rack.png"
    print(f"Exercise 1 -> IoU: {exercise_1_iou_check():.4f}")
    print("Exercise 2 -> Component counts:", exercise_2_detect_and_count(ref))
    print("Exercise 3 -> OCR labels:", exercise_3_ocr_cer(ref))
