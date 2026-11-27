"""Unit tests for Week 3 anomaly detection, config verification, and XAI."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION" / "src"))

from week3_anomaly_and_config import run_week3_pipeline  # noqa: E402


def test_week3_detects_missing_server_and_unknown_connectivity(tmp_path: Path) -> None:
    ref = ROOT / "common" / "data" / "sample" / "reference_rack.png"
    obs = ROOT / "common" / "data" / "sample" / "inspection_rack.png"
    manifest = ROOT / "common" / "config" / "rack_manifest.example.json"

    payload = run_week3_pipeline(ref, obs, manifest, tmp_path)
    anom = payload["anomaly_analysis"]
    cfg = payload["configuration_verification"]

    assert anom["overall_anomaly_score"] > 0.05
    assert anom["finding_count"] >= 1
    assert "SERVER-03" in cfg["missing_assets"]
    assert any("unknown" in s.lower() for s in cfg["unknown_states"])
    assert len(payload["explanations"]) == anom["finding_count"]
    assert (tmp_path / "week3_analysis.json").exists()


def test_week3_normal_pair_has_zero_or_low_anomaly(tmp_path: Path) -> None:
    ref = ROOT / "common" / "data" / "sample" / "reference_rack.png"
    obs = ROOT / "common" / "data" / "sample" / "synthetic_dataset" / "pair_01_normal.png"
    manifest = ROOT / "common" / "config" / "rack_manifest.example.json"

    payload = run_week3_pipeline(ref, obs, manifest, tmp_path)
    assert payload["anomaly_analysis"]["overall_anomaly_score"] < 0.05
    assert payload["configuration_verification"]["missing_assets"] == []
