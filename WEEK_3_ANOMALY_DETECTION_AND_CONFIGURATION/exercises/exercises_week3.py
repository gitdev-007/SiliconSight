"""Week 3 Exercises: Anomaly Scoring, Manifest Verification, and Explainability."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image  # noqa: E402
from racksight.anomaly import analyze_anomalies  # noqa: E402
from racksight.config_verifier import load_rack_manifest, verify_configuration  # noqa: E402
from racksight.detection import detect_rack_components  # noqa: E402
from racksight.inspection import inspect_pair  # noqa: E402
from racksight.ocr import extract_rack_labels  # noqa: E402


def exercise_1_compare_normal_vs_defective() -> dict[str, float]:
    """Compare anomaly scores between a normal pair and a missing-server pair."""
    ref = load_bgr_image(ROOT / "common/data/sample/reference_rack.png")
    normal = load_bgr_image(ROOT / "common/data/sample/synthetic_dataset/pair_01_normal.png")
    missing = load_bgr_image(ROOT / "common/data/sample/synthetic_dataset/pair_02_missing_server.png")

    r_norm = inspect_pair(ref, normal, align=True)
    a_norm = analyze_anomalies(r_norm, ref, r_norm.aligned_observed, detect_rack_components(r_norm.aligned_observed))

    r_miss = inspect_pair(ref, missing, align=True)
    a_miss = analyze_anomalies(r_miss, ref, r_miss.aligned_observed, detect_rack_components(r_miss.aligned_observed))
    return {
        "normal_anomaly_score": a_norm.overall_anomaly_score,
        "missing_server_anomaly_score": a_miss.overall_anomaly_score,
    }


def exercise_2_verify_swapped_label() -> dict:
    """Verify configuration on pair_04_swapped_label.png against the rack manifest."""
    obs = load_bgr_image(ROOT / "common/data/sample/synthetic_dataset/pair_04_swapped_label.png")
    manifest = load_rack_manifest(ROOT / "common/config/rack_manifest.example.json")
    det = detect_rack_components(obs)
    ocr = extract_rack_labels(obs, det.components)
    cfg = verify_configuration(manifest, det, ocr)
    return {"missing": cfg.missing_assets, "unexpected": cfg.unexpected_assets}


if __name__ == "__main__":
    print("Exercise 1 ->", exercise_1_compare_normal_vs_defective())
    print("Exercise 2 ->", exercise_2_verify_swapped_label())
