"""Unit tests for Week 1 die AOI baseline."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_1_FOUNDATIONS_AND_DATA" / "src"))

from week1_baseline import run_week1_pipeline  # noqa: E402


def test_week1_die_pipeline(tmp_path: Path) -> None:
    ref = ROOT / "common" / "data" / "sample" / "reference_die.png"
    obs = ROOT / "common" / "data" / "sample" / "inspection_die.png"
    report = run_week1_pipeline(ref, obs, tmp_path)
    assert report["project"] == "SiliconSight"
    assert report["inspection"]["region_count"] >= 2
    assert (tmp_path / "week1_report.json").exists()
