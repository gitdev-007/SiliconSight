"""Week 4 Exercises: End-to-End Pipeline & Report Export Verification."""
from __future__ import annotations

from pathlib import Path
import sys
import cv2

ROOT = Path(__file__).resolve().parents[2]
for p in (str(ROOT / "common"), str(ROOT / "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT" / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

from racksight.config_verifier import load_rack_manifest  # noqa: E402
from week4_pipeline import run_end_to_end_inspection  # noqa: E402


def exercise_1_export_sample_reports(out_dir: Path) -> None:
    """Run the full pipeline and write JSON + HTML reports to outputs/week4_exercise/."""
    ref = cv2.imread(str(ROOT / "common" / "data" / "sample" / "reference_rack.png"))
    obs = cv2.imread(str(ROOT / "common" / "data" / "sample" / "inspection_rack.png"))
    manifest = load_rack_manifest(ROOT / "common" / "config" / "rack_manifest.example.json")

    out = run_end_to_end_inspection(ref, obs, manifest=manifest)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "sample_report.json").write_bytes(out["json_bytes"])
    (out_dir / "sample_report.html").write_bytes(out["html_bytes"])
    print("Exported reports to:", out_dir)
    print("Timings (ms):", out["report"]["timings_ms"])


if __name__ == "__main__":
    exercise_1_export_sample_reports(ROOT / "outputs" / "week4_exercise")
