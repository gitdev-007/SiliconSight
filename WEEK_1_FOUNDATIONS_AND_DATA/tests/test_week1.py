"""Unit tests for Week 1 baseline pipeline."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_1_FOUNDATIONS_AND_DATA" / "src"))

from week1_baseline import run_week1_pipeline  # noqa: E402


def test_week1_pipeline_runs_on_sample_pair(tmp_path: Path) -> None:
    ref = ROOT / "common" / "data" / "sample" / "reference_rack.png"
    obs = ROOT / "common" / "data" / "sample" / "inspection_rack.png"
    report = run_week1_pipeline(ref, obs, tmp_path)

    assert report["project"] == "RACKSIGHT"
    assert report["result"]["region_count"] >= 1
    assert 0.0 <= report["result"]["ssim_score"] <= 1.0
    assert (tmp_path / "week1_report.json").exists()
    assert (tmp_path / "week1_heatmap.png").exists()
    assert (tmp_path / "week1_annotated.png").exists()
    assert (tmp_path / "week1_comparison.png").exists()
