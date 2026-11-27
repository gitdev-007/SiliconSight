"""CLI for repeatable RACKSIGHT visual rack inspection."""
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

from racksight.inspection import inspect_pair  # noqa: E402
from racksight.reporting import build_report, report_json_bytes, image_png_bytes  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare a reference rack image with a new inspection image.")
    parser.add_argument("--reference", default="common/data/sample/reference_rack.png", help="Path to reference image")
    parser.add_argument("--observed", default="common/data/sample/inspection_rack.png", help="Path to inspection image")
    parser.add_argument("--out-dir", default="outputs", help="Directory for report and annotated image")
    parser.add_argument("--threshold", type=int, default=38, help="SSIM difference threshold (10-100 recommended)")
    parser.add_argument("--min-area", type=int, default=180, help="Minimum changed-region area in pixels")
    parser.add_argument("--no-align", action="store_true", help="Disable ORB image alignment")
    args = parser.parse_args()

    ref = cv2.imread(args.reference)
    obs = cv2.imread(args.observed)
    if ref is None:
        parser.error(f"Cannot read reference image: {args.reference}")
    if obs is None:
        parser.error(f"Cannot read observed image: {args.observed}")

    result = inspect_pair(
        ref,
        obs,
        difference_threshold=args.threshold,
        min_region_area=args.min_area,
        align=not args.no_align,
    )
    report = build_report(result, ref, obs)
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "inspection_report.json").write_bytes(report_json_bytes(report))
    (out / "annotated_inspection.png").write_bytes(image_png_bytes(result.annotated_observed))
    (out / "difference_heatmap.png").write_bytes(image_png_bytes(result.heatmap))
    print(json.dumps(report["result"], indent=2))
    print(f"Saved outputs to: {out.resolve()}")


if __name__ == "__main__":
    main()
