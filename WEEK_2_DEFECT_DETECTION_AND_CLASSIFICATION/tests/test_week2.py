"""Unit tests for Week 2 defect classification and evaluation."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION" / "src"))

from evaluate_week2 import evaluate_osat_dataset  # noqa: E402
from week2_defect_classifier import run_week2_pipeline  # noqa: E402


def test_week2_classifies_demo_defects(tmp_path: Path) -> None:
    ref = ROOT / "common" / "data" / "sample" / "reference_die.png"
    obs = ROOT / "common" / "data" / "sample" / "inspection_die.png"
    payload = run_week2_pipeline(ref, obs, tmp_path)
    assert payload["defect_classification"]["true_defect_count"] >= 2
    assert (tmp_path / "week2_defects.json").exists()


def test_week2_benchmark_metrics() -> None:
    m = evaluate_osat_dataset()
    assert m["evaluated_pairs"] == 8
    assert 0.0 <= m["mean_recall"] <= 1.0
