"""Week 4 Exercises: End-to-End SiliconSight Pipeline & Report Export."""
from __future__ import annotations

from pathlib import Path
import sys
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
for p in (str(ROOT / "common"), str(ROOT / "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT" / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

from week4_pipeline import run_end_to_end_inspection  # noqa: E402

if __name__ == "__main__":
    ref = cv2.imread(str(ROOT / "common/data/sample/reference_die.png"))
    obs = cv2.imread(str(ROOT / "common/data/sample/inspection_die.png"))
    wmap = np.load(ROOT / "common/data/sample/wafer_maps/wafer_center.npy")
    out = run_end_to_end_inspection(ref, obs, wafer_map=wmap)
    out_dir = ROOT / "outputs" / "week4_exercise"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "siliconsight_report.json").write_bytes(out["json_bytes"])
    (out_dir / "siliconsight_report.html").write_bytes(out["html_bytes"])
    print("Exported SiliconSight reports. Timings (ms):", out["report"]["timings_ms"])
