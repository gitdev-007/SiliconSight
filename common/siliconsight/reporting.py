"""JSON and HTML/printable-PDF report generation for SiliconSight."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import html
import json
from typing import Any
import cv2
import numpy as np

from .defect_classifier import DefectClassificationSummary
from .explainability import DefectExplanation
from .inspection import DieInspectionResult
from .wafer_analytics import WaferYieldAnalysis


def sha256_image(image: np.ndarray) -> str:
    ok, encoded = cv2.imencode(".png", image)
    if not ok:
        raise ValueError("Could not encode image for hashing")
    return hashlib.sha256(encoded.tobytes()).hexdigest()


def build_report(
    inspection: DieInspectionResult,
    reference: np.ndarray,
    observed: np.ndarray,
    *,
    classification: DefectClassificationSummary | None = None,
    wafer_yield: WaferYieldAnalysis | None = None,
    explanations: list[DefectExplanation] | None = None,
    lot_id: str = "SILICONSIGHT-OSAT-DEMO",
) -> dict[str, Any]:
    report: dict[str, Any] = {
        "project": "SiliconSight",
        "prototype_version": "0.1.0",
        "report_created_utc": datetime.now(timezone.utc).isoformat(),
        "lot_id": lot_id,
        "reference_image_sha256": sha256_image(reference),
        "observed_image_sha256": sha256_image(observed),
        "inspection": inspection.summary(),
        "not_verified_by_optical_aoi": [
            "electrical continuity / open-short test",
            "parametric leakage or threshold voltage (Vth)",
            "hidden sub-surface voiding without X-ray/SAM",
            "thermal reliability / burn-in longevity",
        ],
    }
    if classification is not None:
        report["defect_classification"] = classification.summary()
    if wafer_yield is not None:
        report["wafer_yield_analysis"] = wafer_yield.to_dict()
    if explanations is not None:
        report["explanations"] = [e.to_dict() for e in explanations]
    return report


def report_json_bytes(report: dict[str, Any]) -> bytes:
    return json.dumps(report, indent=2, ensure_ascii=False).encode("utf-8")


def report_html_bytes(report: dict[str, Any]) -> bytes:
    insp = report.get("inspection", {})
    cls = report.get("defect_classification", {})
    defects = cls.get("true_defects", [])
    rows = ""
    for d in defects:
        rows += (
            f"<tr><td>{html.escape(str(d.get('defect_id')))}</td>"
            f"<td>{html.escape(str(d.get('defect_type')))}</td>"
            f"<td>{html.escape(str(d.get('severity')))}</td>"
            f"<td>{d.get('confidence', 0):.2f}</td>"
            f"<td>{html.escape(str(d.get('rationale')))}</td></tr>"
        )
    if not rows:
        rows = "<tr><td colspan='5'>No true packaging defects flagged.</td></tr>"

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>SiliconSight AOI & Yield Report</title>
<style>
  body {{ font-family: Segoe UI, Arial, sans-serif; background: #070b18; color: #e2e8f0; margin: 32px; }}
  .card {{ background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 20px; margin-bottom: 18px; }}
  h1, h2 {{ color: #c4b5fd; margin-top: 0; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
  th, td {{ border: 1px solid #334155; padding: 8px 10px; text-align: left; font-size: 14px; }}
  th {{ background: #1e1b4b; color: #ddd6fe; }}
  .warn {{ background: #3b0764; border-left: 4px solid #a855f7; padding: 12px; border-radius: 6px; }}
</style>
</head>
<body>
  <div class="card">
    <h1>SiliconSight — OSAT Defect Inspection & Yield Report</h1>
    <p><strong>Lot ID:</strong> {html.escape(str(report.get("lot_id")))} |
       <strong>Generated (UTC):</strong> {html.escape(str(report.get("report_created_utc")))}</p>
    <p><strong>SSIM:</strong> {insp.get("ssim_score", "N/A")} |
       <strong>Alignment:</strong> {html.escape(str(insp.get("alignment_method", "N/A")))} |
       <strong>Status:</strong> {html.escape(str(cls.get("overall_pass_fail", "N/A")))} |
       <strong>Overkill Filtered:</strong> {cls.get("filtered_overkill_count", 0)}</p>
  </div>
  <div class="warn">
    <strong>Epistemic Boundary:</strong> Optical AOI highlights visible die/wire-bond/package anomalies only.
    It does NOT replace electrical parametric, continuity, or burn-in testing.
  </div>
  <div class="card">
    <h2>Classified Packaging & Die Defects</h2>
    <table>
      <thead><tr><th>ID</th><th>Defect Type</th><th>Severity</th><th>Confidence</th><th>Rationale</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
</body>
</html>"""
    return doc.encode("utf-8")


def image_png_bytes(image: np.ndarray) -> bytes:
    ok, encoded = cv2.imencode(".png", image)
    if not ok:
        raise ValueError("Could not encode output image")
    return encoded.tobytes()
