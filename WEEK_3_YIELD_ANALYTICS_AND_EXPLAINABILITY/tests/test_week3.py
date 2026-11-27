"""Unit tests for Week 3 wafer-map yield analytics and XAI."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY" / "src"))

from week3_yield_and_xai import run_week3_pipeline  # noqa: E402


def test_week3_yield_and_xai(tmp_path: Path) -> None:
    payload = run_week3_pipeline(
        ROOT / "common" / "data" / "sample" / "reference_die.png",
        ROOT / "common" / "data" / "sample" / "inspection_die.png",
        ROOT / "common" / "data" / "sample" / "wafer_maps" / "wafer_center.npy",
        tmp_path,
    )
    assert payload["wafer_yield_analysis"]["dominant_pattern"] == "center_cluster"
    assert len(payload["explanations"]) >= 2
    assert (tmp_path / "week3_yield_xai.json").exists()
