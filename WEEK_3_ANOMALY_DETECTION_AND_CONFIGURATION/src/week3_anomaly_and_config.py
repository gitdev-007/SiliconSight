"""Week 3 Anomaly Detection, Configuration Verification & Explainability Engine."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image, save_bgr_image  # noqa: E402
from racksight.anomaly import analyze_anomalies  # noqa: E402
from racksight.config_verifier import load_rack_manifest, verify_configuration  # noqa: E402
from racksight.detection import detect_rack_components  # noqa: E402
from racksight.explainability import generate_explanations  # noqa: E402
from racksight.inspection import inspect_pair  # noqa: E402
from racksight.ocr import extract_rack_labels  # noqa: E402


def run_week3_pipeline(
    reference_path: Path,
    observed_path: Path,
    manifest_path: Path,
    out_dir: Path,
    *,
    threshold: int = 38,
    min_area: int = 180,
) -> dict:
    ref = load_bgr_image(reference_path)
    obs = load_bgr_image(observed_path)
    manifest = load_rack_manifest(manifest_path)

    insp = inspect_pair(ref, obs, difference_threshold=threshold, min_region_area=min_area, align=True)
    det = detect_rack_components(insp.aligned_observed)
    ocr = extract_rack_labels(insp.aligned_observed, det.components)
    anom = analyze_anomalies(insp, ref, insp.aligned_observed, det)
    cfg = verify_configuration(manifest, det, ocr)
    explanations = generate_explanations(anom, ref, insp.aligned_observed, insp)

    payload = {
        "inspection": insp.summary(),
        "anomaly_analysis": anom.summary(),
        "configuration_verification": cfg.summary(),
        "explanations": [e.to_dict() for e in explanations],
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    save_bgr_image(insp.annotated_observed, out_dir / "week3_annotated.png")
    (out_dir / "week3_analysis.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 3 RACKSIGHT Anomaly & Configuration Verification")
    parser.add_argument("--reference", default="common/data/sample/reference_rack.png")
    parser.add_argument("--observed", default="common/data/sample/inspection_rack.png")
    parser.add_argument("--manifest", default="common/config/rack_manifest.example.json")
    parser.add_argument("--out-dir", default="outputs/week3")
    args = parser.parse_args()

    payload = run_week3_pipeline(
        Path(args.reference),
        Path(args.observed),
        Path(args.manifest),
        Path(args.out_dir),
    )
    print(f"Anomaly score: {payload['anomaly_analysis']['overall_anomaly_score']}")
    print(f"Status: {payload['anomaly_analysis']['status']}")
    print(f"Manifest compliance: {payload['configuration_verification']['compliance_ratio']}")
    print(f"Missing expected assets: {payload['configuration_verification']['missing_assets']}")


if __name__ == "__main__":
    main()
