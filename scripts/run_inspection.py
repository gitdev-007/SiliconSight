"""CLI for repeatable SiliconSight die AOI inspection."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import cv2

ROOT = Path(__file__).resolve().parents[1]
COMMON = ROOT / "common"
if str(COMMON) not in sys.path:
    sys.path.insert(0, str(COMMON))

from siliconsight.defect_classifier import classify_defects  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402
from siliconsight.reporting import build_report, image_png_bytes, report_json_bytes  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="SiliconSight golden-die vs. inspected-die AOI CLI")
    parser.add_argument("--reference", default="common/data/sample/reference_die.png")
    parser.add_argument("--observed", default="common/data/sample/inspection_die.png")
    parser.add_argument("--out-dir", default="outputs/cli")
    parser.add_argument("--threshold", type=int, default=35)
    parser.add_argument("--min-area", type=int, default=90)
    args = parser.parse_args()

    ref = cv2.imread(args.reference)
    obs = cv2.imread(args.observed)
    if ref is None or obs is None:
        parser.error("Could not load reference or observed image")

    insp = inspect_die_pair(ref, obs, difference_threshold=args.threshold, min_region_area=args.min_area)
    cls = classify_defects(insp, ref)
    report = build_report(insp, ref, obs, classification=cls)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "inspection_report.json").write_bytes(report_json_bytes(report))
    (out / "annotated_die.png").write_bytes(image_png_bytes(cls.annotated_image))
    (out / "difference_heatmap.png").write_bytes(image_png_bytes(insp.heatmap))
    print(json.dumps(report["defect_classification"], indent=2))


if __name__ == "__main__":
    main()
