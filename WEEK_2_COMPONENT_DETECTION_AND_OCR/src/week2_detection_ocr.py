"""Week 2 Component Detection & OCR Pipeline Script."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image, save_bgr_image  # noqa: E402
from racksight.detection import detect_rack_components  # noqa: E402
from racksight.ocr import extract_rack_labels  # noqa: E402


def run_week2_pipeline(
    image_path: Path,
    out_dir: Path,
    *,
    weights_path: Path | None = None,
    prefer_external_ocr: bool = False,
) -> dict:
    img = load_bgr_image(image_path)
    det_res = detect_rack_components(img, weights_path=weights_path)
    ocr_res = extract_rack_labels(img, det_res.components, prefer_external_ocr=prefer_external_ocr)

    payload = {
        "image_path": str(image_path),
        "detections": det_res.summary(),
        "ocr": ocr_res.summary(),
        "limitation": "Visible component and label detection only; does not verify electrical continuity or hardware health.",
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    save_bgr_image(det_res.annotated_image, out_dir / "week2_annotated.png")
    (out_dir / "week2_detections.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 2 RACKSIGHT Component Detection & OCR")
    parser.add_argument("--image", default="common/data/sample/reference_rack.png")
    parser.add_argument("--out-dir", default="outputs/week2")
    parser.add_argument("--weights", default=None, help="Optional local YOLO .pt weights path")
    parser.add_argument("--external-ocr", action="store_true", help="Try pytesseract if installed")
    args = parser.parse_args()

    payload = run_week2_pipeline(
        Path(args.image),
        Path(args.out_dir),
        weights_path=Path(args.weights) if args.weights else None,
        prefer_external_ocr=args.external_ocr,
    )
    print(
        f"Detected {payload['detections']['component_count']} components, "
        f"{payload['detections']['cable_count']} cables, "
        f"{payload['ocr']['label_count']} OCR labels."
    )


if __name__ == "__main__":
    main()
