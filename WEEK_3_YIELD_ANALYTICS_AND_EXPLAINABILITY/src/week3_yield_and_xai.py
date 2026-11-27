"""Week 3 Wafer-Map Yield Analytics & XAI Script."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image  # noqa: E402
from siliconsight.defect_classifier import classify_defects  # noqa: E402
from siliconsight.explainability import generate_defect_explanations  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402
from siliconsight.wafer_analytics import analyze_wafer_map  # noqa: E402


def run_week3_pipeline(reference_path: Path, observed_path: Path, wafer_path: Path, out_dir: Path) -> dict:
    ref = load_bgr_image(reference_path)
    obs = load_bgr_image(observed_path)
    wmap = np.load(wafer_path)

    insp = inspect_die_pair(ref, obs)
    cls = classify_defects(insp, ref, filter_overkill=True)
    exps = generate_defect_explanations(cls.true_defects + cls.filtered_overkill, ref, insp)
    wafer_res = analyze_wafer_map(wmap)

    payload = {
        "wafer_yield_analysis": wafer_res.to_dict(),
        "defect_classification": cls.summary(),
        "explanations": [e.to_dict() for e in exps],
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "week3_yield_xai.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 3 SiliconSight Yield & XAI")
    parser.add_argument("--reference", default="common/data/sample/reference_die.png")
    parser.add_argument("--observed", default="common/data/sample/inspection_die.png")
    parser.add_argument("--wafer", default="common/data/sample/wafer_maps/wafer_edge_ring.npy")
    parser.add_argument("--out-dir", default="outputs/week3")
    args = parser.parse_args()
    payload = run_week3_pipeline(Path(args.reference), Path(args.observed), Path(args.wafer), Path(args.out_dir))
    print("Wafer Yield:", payload["wafer_yield_analysis"])
    print("XAI Explanations count:", len(payload["explanations"]))


if __name__ == "__main__":
    main()
