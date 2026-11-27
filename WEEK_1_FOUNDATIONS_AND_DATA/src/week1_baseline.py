"""Week 1 Baseline Inspection Script.

Demonstrates all 7 Week 1 implementation tasks:
1. Import server-rack images.
2. Preprocess images (optional CLAHE illumination normalization).
3. Align reference and inspection images (ORB + Homography).
4. Compare two images using SSIM.
5. Generate difference heatmaps.
6. Highlight changed image regions.
7. Generate an initial JSON inspection report and side-by-side comparison.
"""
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

from common.utilities.image_io import load_bgr_image, normalize_illumination_clahe, save_bgr_image  # noqa: E402
from common.utilities.visualization import make_side_by_side  # noqa: E402
from racksight.inspection import inspect_pair  # noqa: E402
from racksight.reporting import build_report, report_json_bytes  # noqa: E402


def run_week1_pipeline(
    reference_path: Path,
    observed_path: Path,
    out_dir: Path,
    *,
    threshold: int = 38,
    min_area: int = 180,
    align: bool = True,
    normalize: bool = False,
) -> dict:
    ref = load_bgr_image(reference_path)
    obs = load_bgr_image(observed_path)

    if normalize:
        ref_proc = normalize_illumination_clahe(ref)
        obs_proc = normalize_illumination_clahe(obs)
    else:
        ref_proc, obs_proc = ref, obs

    result = inspect_pair(
        ref_proc,
        obs_proc,
        difference_threshold=threshold,
        min_region_area=min_area,
        align=align,
    )
    report = build_report(result, ref, obs, project_id="RACKSIGHT-WEEK1")

    out_dir.mkdir(parents=True, exist_ok=True)
    save_bgr_image(result.heatmap, out_dir / "week1_heatmap.png")
    save_bgr_image(result.annotated_observed, out_dir / "week1_annotated.png")
    comparison = make_side_by_side(ref, result.annotated_observed, "Reference", "Inspection (Flagged)")
    save_bgr_image(comparison, out_dir / "week1_comparison.png")
    (out_dir / "week1_report.json").write_bytes(report_json_bytes(report))
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 1 RACKSIGHT baseline inspection")
    parser.add_argument("--reference", default="common/data/sample/reference_rack.png")
    parser.add_argument("--observed", default="common/data/sample/inspection_rack.png")
    parser.add_argument("--out-dir", default="outputs/week1")
    parser.add_argument("--threshold", type=int, default=38)
    parser.add_argument("--min-area", type=int, default=180)
    parser.add_argument("--no-align", action="store_true")
    parser.add_argument("--normalize", action="store_true", help="Apply CLAHE illumination normalization")
    args = parser.parse_args()

    report = run_week1_pipeline(
        Path(args.reference),
        Path(args.observed),
        Path(args.out_dir),
        threshold=args.threshold,
        min_area=args.min_area,
        align=not args.no_align,
        normalize=args.normalize,
    )
    print(json.dumps(report["result"], indent=2))


if __name__ == "__main__":
    main()
