"""Unit tests for Week 4 end-to-end pipeline and report exports."""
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


def test_week4_end_to_end_pipeline_and_exports() -> None:
    ref = cv2.imread(str(ROOT / "common" / "data" / "sample" / "reference_rack.png"))
    obs = cv2.imread(str(ROOT / "common" / "data" / "sample" / "inspection_rack.png"))
    manifest = load_rack_manifest(ROOT / "common" / "config" / "rack_manifest.example.json")

    out = run_end_to_end_inspection(ref, obs, manifest=manifest)
    assert out["report"]["analysis_type"] == "full_visual_rack_inspection_pipeline"
    assert out["report"]["timings_ms"]["total_pipeline_ms"] > 0.0
    assert b"RACKSIGHT" in out["json_bytes"]
    assert b"<!DOCTYPE html>" in out["html_bytes"]
    assert out["config_verification"] is not None
    assert "SERVER-03" in out["config_verification"].missing_assets
