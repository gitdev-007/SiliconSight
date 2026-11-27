"""Week 1 Baseline Die AOI Inspection Script."""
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

from common.utilities.image_io import load_bgr_image, make_side_by_side, normalize_illumination_clahe, save_bgr_image  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402
from siliconsight.reporting import build_report, report_json_bytes  # noqa: E402


def run_week1_pipeline(
    reference_path: Path,
    observed_path: Path,
    out_dir: Path,
    *,
    threshold: int = 35,
    min_area: int = 90,
    align: bool = True,
    normalize: bool = False,
) -> dict:
    ref = load_bgr_image(reference_path)
    obs = load_bgr_image(observed_path)
    ref_in = normalize_illumination_clahe(ref) if normalize else ref
    obs_in = normalize_illumination_clahe(obs) if normalize else obs

    res = inspect_die_pair(ref_in, obs_in, difference_threshold=threshold, min_region_area=min_area, align=align)
    # TODO (Mentee Task): Sweep difference_threshold across [20, 35, 50] on lighting_overkill
    # and rotation_shift pairs, then record your SSIM and region counts in SUBMISSION.md.
    report = build_report(res, ref, obs, lot_id="SILICONSIGHT-WEEK1")

    out_dir.mkdir(parents=True, exist_ok=True)
    save_bgr_image(res.heatmap, out_dir / "week1_heatmap.png")
    save_bgr_image(res.annotated_observed, out_dir / "week1_annotated.png")
    save_bgr_image(make_side_by_side(ref, res.annotated_observed), out_dir / "week1_comparison.png")
    (out_dir / "week1_report.json").write_bytes(report_json_bytes(report))
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 1 SiliconSight Golden-Die Baseline")
    parser.add_argument("--reference", default="common/data/sample/reference_die.png")
    parser.add_argument("--observed", default="common/data/sample/inspection_die.png")
    parser.add_argument("--out-dir", default="outputs/week1")
    parser.add_argument("--normalize", action="store_true")
    args = parser.parse_args()
    report = run_week1_pipeline(Path(args.reference), Path(args.observed), Path(args.out_dir), normalize=args.normalize)
    print(json.dumps(report["inspection"], indent=2))


if __name__ == "__main__":
    main()
