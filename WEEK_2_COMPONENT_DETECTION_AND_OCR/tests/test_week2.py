"""Unit tests for Week 2 component detection, OCR, and evaluation."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_2_COMPONENT_DETECTION_AND_OCR" / "src"))

from week2_detection_ocr import run_week2_pipeline  # noqa: E402
from evaluate_week2 import evaluate_synthetic_dataset  # noqa: E402


def test_week2_detection_and_ocr_on_reference(tmp_path: Path) -> None:
    ref = ROOT / "common" / "data" / "sample" / "reference_rack.png"
    payload = run_week2_pipeline(ref, tmp_path)

    assert payload["detections"]["component_count"] >= 5
    assert payload["detections"]["cable_count"] >= 2
    assert payload["ocr"]["label_count"] >= 4
    assert (tmp_path / "week2_detections.json").exists()
    assert (tmp_path / "week2_annotated.png").exists()


def test_week2_evaluation_metrics_are_bounded() -> None:
    metrics = evaluate_synthetic_dataset()
    assert metrics["evaluated_images"] == 8
    assert 0.0 <= metrics["mean_precision_iou50"] <= 1.0
    assert 0.0 <= metrics["mean_recall_iou50"] <= 1.0
    assert metrics["mean_latency_ms"] > 0.0
