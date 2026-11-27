"""Week 2 Packaging Defect Classification & Overkill Filtering Script."""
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
from siliconsight.defect_classifier import classify_defects  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402


def run_week2_pipeline(reference_path: Path, observed_path: Path, out_dir: Path) -> dict:
    ref = load_bgr_image(reference_path)
    obs = load_bgr_image(observed_path)
    insp = inspect_die_pair(ref, obs)
    cls = classify_defects(insp, ref, filter_overkill=True)
    payload = {"inspection": insp.summary(), "defect_classification": cls.summary()}

    out_dir.mkdir(parents=True, exist_ok=True)
    save_bgr_image(cls.annotated_image, out_dir / "week2_classified_die.png")
    (out_dir / "week2_defects.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 2 SiliconSight Defect Classifier")
    parser.add_argument("--reference", default="common/data/sample/reference_die.png")
    parser.add_argument("--observed", default="common/data/sample/inspection_die.png")
    parser.add_argument("--out-dir", default="outputs/week2")
    args = parser.parse_args()
    payload = run_week2_pipeline(Path(args.reference), Path(args.observed), Path(args.out_dir))
    print(json.dumps(payload["defect_classification"], indent=2))


if __name__ == "__main__":
    main()
