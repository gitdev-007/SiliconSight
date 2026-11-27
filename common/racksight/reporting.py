"""Structured JSON and HTML/printable inspection report generation for RACKSIGHT."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import html
import json
from typing import Any
import cv2
import numpy as np

from .inspection import InspectionResult
from .detection import DetectionResult
from .ocr import OCRResult
from .anomaly import AnomalyAnalysis
from .config_verifier import ConfigVerificationResult
from .explainability import RegionExplanation


def sha256_image(image: np.ndarray) -> str:
    ok, encoded = cv2.imencode(".png", image)
    if not ok:
        raise ValueError("Could not encode image for hashing")
    return hashlib.sha256(encoded.tobytes()).hexdigest()


def build_report(
    result: InspectionResult,
    reference: np.ndarray,
    observed: np.ndarray,
    project_id: str = "RACKSIGHT-DEMO",
) -> dict[str, Any]:
    """Build the baseline Week 1 JSON inspection report (backward-compatible)."""
    return {
        "project": "RACKSIGHT",
        "prototype_version": "0.2.0",
        "report_created_utc": datetime.now(timezone.utc).isoformat(),
        "project_id": project_id,
        "analysis_type": "reference_vs_inspection_visual_difference",
        "reference_image_sha256": sha256_image(reference),
        "observed_image_sha256": sha256_image(observed),
        "result": result.summary(),
        "interpretation": {
            "status": "visual_differences_found" if result.regions else "no_large_visual_differences_detected",
            "warning": "A visual difference is not automatically a defect. Review each highlighted region manually.",
            "not_verified": [
                "electrical continuity",
                "actual network connectivity",
                "cable identity behind panels",
                "temperature",
                "power state",
                "hidden components",
                "equipment health",
            ],
        },
    }


def build_enterprise_report(
    *,
    inspection_result: InspectionResult,
    reference: np.ndarray,
    observed: np.ndarray,
    detection_result: DetectionResult | None = None,
    ocr_result: OCRResult | None = None,
    anomaly_analysis: AnomalyAnalysis | None = None,
    config_verification: ConfigVerificationResult | None = None,
    explanations: list[RegionExplanation] | None = None,
    project_id: str = "RACKSIGHT-ENTERPRISE",
) -> dict[str, Any]:
    """Build a full Week 4 end-to-end inspection report combining all stages."""
    report = build_report(inspection_result, reference, observed, project_id=project_id)
    report["analysis_type"] = "full_visual_rack_inspection_pipeline"
    if detection_result is not None:
        report["detections"] = detection_result.summary()
    if ocr_result is not None:
        report["ocr"] = ocr_result.summary()
    if anomaly_analysis is not None:
        report["anomaly_analysis"] = anomaly_analysis.summary()
    if config_verification is not None:
        report["configuration_verification"] = config_verification.summary()
    if explanations is not None:
        report["explanations"] = [e.to_dict() for e in explanations]
    return report


def report_json_bytes(report: dict[str, Any]) -> bytes:
    return json.dumps(report, indent=2, ensure_ascii=False).encode("utf-8")


def report_html_bytes(report: dict[str, Any]) -> bytes:
    """Render a clean, self-contained HTML inspection report suitable for download or Print-to-PDF."""
    res = report.get("result", {})
    anom = report.get("anomaly_analysis", {})
    cfg = report.get("configuration_verification", {})
    findings = anom.get("findings", [])
    discrepancies = cfg.get("discrepancies", [])

    rows_html = ""
    for f in findings:
        rows_html += (
            f"<tr><td>{html.escape(str(f.get('finding_id')))}</td>"
            f"<td>{html.escape(str(f.get('category')))}</td>"
            f"<td>{html.escape(str(f.get('severity')))}</td>"
            f"<td>{f.get('confidence', 0):.2f}</td>"
            f"<td>{html.escape(str(f.get('description')))}</td></tr>"
        )
    if not rows_html:
        rows_html = "<tr><td colspan='5'>No visual anomaly regions exceeded thresholds.</td></tr>"

    disc_html = ""
    for d in discrepancies:
        disc_html += (
            f"<li><strong>{html.escape(str(d.get('asset_id')))}</strong> "
            f"({html.escape(str(d.get('discrepancy_type')))}): "
            f"{html.escape(str(d.get('explanation')))}</li>"
        )
    if not disc_html:
        disc_html = "<li>No configuration discrepancies recorded.</li>"

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>RACKSIGHT Inspection Report</title>
<style>
  body {{ font-family: Segoe UI, Arial, sans-serif; background: #0b1120; color: #e2e8f0; margin: 32px; }}
  .card {{ background: #111827; border: 1px solid #334155; border-radius: 10px; padding: 20px; margin-bottom: 20px; }}
  h1, h2 {{ color: #c4b5fd; margin-top: 0; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
  th, td {{ border: 1px solid #334155; padding: 8px 10px; text-align: left; font-size: 14px; }}
  th {{ background: #1e1b4b; color: #ddd6fe; }}
  .warn {{ background: #3b0764; border-left: 4px solid #a855f7; padding: 12px; border-radius: 6px; }}
</style>
</head>
<body>
  <div class="card">
    <h1>RACKSIGHT — Visual Rack Inspection Report</h1>
    <p><strong>Project ID:</strong> {html.escape(str(report.get("project_id")))} |
       <strong>Generated (UTC):</strong> {html.escape(str(report.get("report_created_utc")))}</p>
    <p><strong>SSIM Score:</strong> {res.get("ssim_score", "N/A")} |
       <strong>Changed Pixel Ratio:</strong> {res.get("changed_pixel_ratio", "N/A")} |
       <strong>Alignment:</strong> {html.escape(str(res.get("alignment_method", "N/A")))} |
       <strong>Anomaly Score:</strong> {anom.get("overall_anomaly_score", "N/A")}</p>
  </div>
  <div class="warn">
    <strong>Scope & Epistemic Limitation:</strong> Visual inspection highlights image differences and visible labels only.
    It does NOT prove electrical continuity, cable continuity, network link status, or internal hardware health.
  </div>
  <div class="card">
    <h2>Anomaly Findings</h2>
    <table>
      <thead><tr><th>ID</th><th>Category</th><th>Severity</th><th>Confidence</th><th>Description</th></tr></thead>
      <tbody>{rows_html}</tbody>
    </table>
  </div>
  <div class="card">
    <h2>Configuration Verification</h2>
    <ul>{disc_html}</ul>
  </div>
</body>
</html>"""
    return doc.encode("utf-8")


def image_png_bytes(image: np.ndarray) -> bytes:
    ok, encoded = cv2.imencode(".png", image)
    if not ok:
        raise ValueError("Could not encode output image")
    return encoded.tobytes()
