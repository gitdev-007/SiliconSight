"""Week 4 End-to-End Integration Pipeline.

Combines image alignment, SSIM visual comparison, component & cable detection,
OCR label extraction, anomaly scoring, reference manifest verification, XAI
explanations, and JSON/HTML report generation.
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Any
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import normalize_illumination_clahe  # noqa: E402
from common.utilities.visualization import blend_heatmap_overlay, make_side_by_side  # noqa: E402
from racksight.anomaly import analyze_anomalies  # noqa: E402
from racksight.config_verifier import verify_configuration  # noqa: E402
from racksight.detection import detect_rack_components  # noqa: E402
from racksight.explainability import generate_explanations  # noqa: E402
from racksight.inspection import inspect_pair  # noqa: E402
from racksight.metrics import measure_latency  # noqa: E402
from racksight.ocr import extract_rack_labels  # noqa: E402
from racksight.reporting import build_enterprise_report, report_html_bytes, report_json_bytes  # noqa: E402


def run_end_to_end_inspection(
    reference_bgr: np.ndarray,
    observed_bgr: np.ndarray,
    *,
    manifest: dict[str, Any] | None = None,
    difference_threshold: int = 38,
    min_region_area: int = 180,
    align: bool = True,
    normalize_lighting: bool = False,
    prefer_external_ocr: bool = False,
    weights_path: Path | None = None,
    project_id: str = "RACKSIGHT-ENTERPRISE",
) -> dict[str, Any]:
    """Execute the full 4-week RACKSIGHT pipeline on a reference/observed pair."""
    ref_in = normalize_illumination_clahe(reference_bgr) if normalize_lighting else reference_bgr
    obs_in = normalize_illumination_clahe(observed_bgr) if normalize_lighting else observed_bgr

    insp, insp_ms = measure_latency(
        inspect_pair,
        ref_in,
        obs_in,
        difference_threshold=difference_threshold,
        min_region_area=min_region_area,
        align=align,
    )
    det, det_ms = measure_latency(detect_rack_components, insp.aligned_observed, weights_path=weights_path)
    ocr, ocr_ms = measure_latency(
        extract_rack_labels, insp.aligned_observed, det.components, prefer_external_ocr=prefer_external_ocr
    )
    anom = analyze_anomalies(insp, ref_in, insp.aligned_observed, det)
    cfg = verify_configuration(manifest, det, ocr) if manifest is not None else None
    explanations = generate_explanations(anom, ref_in, insp.aligned_observed, insp)

    report = build_enterprise_report(
        inspection_result=insp,
        reference=reference_bgr,
        observed=observed_bgr,
        detection_result=det,
        ocr_result=ocr,
        anomaly_analysis=anom,
        config_verification=cfg,
        explanations=explanations,
        project_id=project_id,
    )
    report["timings_ms"] = {
        "alignment_and_ssim_ms": insp_ms,
        "component_detection_ms": det_ms,
        "ocr_ms": ocr_ms,
        "total_pipeline_ms": round(insp_ms + det_ms + ocr_ms, 2),
    }

    side_by_side = make_side_by_side(reference_bgr, insp.annotated_observed, "Reference", "Inspection (Flagged)")
    heatmap_overlay = blend_heatmap_overlay(insp.aligned_observed, insp.heatmap, alpha=0.45)

    return {
        "inspection": insp,
        "detection": det,
        "ocr": ocr,
        "anomaly": anom,
        "config_verification": cfg,
        "explanations": explanations,
        "report": report,
        "json_bytes": report_json_bytes(report),
        "html_bytes": report_html_bytes(report),
        "side_by_side": side_by_side,
        "heatmap_overlay": heatmap_overlay,
    }
