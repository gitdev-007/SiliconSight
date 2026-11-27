"""Unit tests for Week 4 end-to-end SiliconSight pipeline."""
from __future__ import annotations

from pathlib import Path
import sys
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
for p in (str(ROOT / "common"), str(ROOT / "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT" / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

from streamlit.testing.v1 import AppTest  # noqa: E402
from week4_pipeline import run_end_to_end_inspection  # noqa: E402


def test_week4_siliconsight_end_to_end() -> None:
    ref = cv2.imread(str(ROOT / "common/data/sample/reference_die.png"))
    obs = cv2.imread(str(ROOT / "common/data/sample/inspection_die.png"))
    wmap = np.load(ROOT / "common/data/sample/wafer_maps/wafer_edge_ring.npy")
    out = run_end_to_end_inspection(ref, obs, wafer_map=wmap)
    assert out["report"]["project"] == "SiliconSight"
    assert out["wafer_yield"].dominant_pattern == "edge_ring"
    assert b"<!DOCTYPE html>" in out["html_bytes"]


def test_week4_streamlit_app_runs_end_to_end() -> None:
    app_path = ROOT / "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT" / "final_application" / "app.py"
    at = AppTest.from_file(str(app_path), default_timeout=20).run()
    assert not at.exception
    at.button[0].click().run()
    assert not at.exception
    assert len(at.metric) == 5
