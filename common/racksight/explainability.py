"""Explainable AI (XAI) and uncertainty reporting for RACKSIGHT."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
import cv2
import numpy as np

from .anomaly import AnomalyAnalysis, AnomalyFinding
from .inspection import InspectionResult


@dataclass
class RegionExplanation:
    finding_id: str
    summary: str
    structural_drop: float
    edge_density_delta: float
    luminance_delta: float
    confidence: float
    uncertainty_factors: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def explain_finding(
    finding: AnomalyFinding,
    ref_bgr: np.ndarray,
    obs_aligned_bgr: np.ndarray,
    inspection_result: InspectionResult,
) -> RegionExplanation:
    """Compute local quantitative evidence explaining why a region was flagged."""
    x, y, w, h = finding.x, finding.y, finding.width, finding.height
    ref_roi = ref_bgr[y : y + h, x : x + w]
    obs_roi = obs_aligned_bgr[y : y + h, x : x + w]

    ref_gray = cv2.cvtColor(ref_roi, cv2.COLOR_BGR2GRAY) if ref_roi.size else np.zeros((1, 1), dtype=np.uint8)
    obs_gray = cv2.cvtColor(obs_roi, cv2.COLOR_BGR2GRAY) if obs_roi.size else np.zeros((1, 1), dtype=np.uint8)

    ref_edges = cv2.Canny(ref_gray, 50, 150)
    obs_edges = cv2.Canny(obs_gray, 50, 150)
    edge_delta = float(np.mean(obs_edges > 0) - np.mean(ref_edges > 0))
    lum_delta = float(np.mean(obs_gray) - np.mean(ref_gray))
    diff_roi = inspection_result.difference_map[y : y + h, x : x + w]
    structural_drop = float(np.mean(diff_roi) / 255.0) if diff_roi.size else 0.0

    uncertainty: list[str] = []
    if inspection_result.alignment_method in ("resize_fallback", "resize_only"):
        uncertainty.append("Alignment fell back to resizing; camera shift may inflate differences.")
    if abs(lum_delta) > 25.0:
        uncertainty.append("Large luminance shift detected; could be lighting/exposure variation.")
    if finding.area_px < 400:
        uncertainty.append("Small region area; sensitive to noise or compression artifacts.")
    if not uncertainty:
        uncertainty.append("Visual evidence only; physical/electrical state remains unverified.")

    summary = (
        f"{finding.finding_id} ({finding.category}, {finding.severity}): "
        f"structural_drop={structural_drop:.2f}, luminance_delta={lum_delta:+.1f}, "
        f"edge_density_delta={edge_delta:+.3f}."
    )
    return RegionExplanation(
        finding_id=finding.finding_id,
        summary=summary,
        structural_drop=round(structural_drop, 4),
        edge_density_delta=round(edge_delta, 4),
        luminance_delta=round(lum_delta, 2),
        confidence=finding.confidence,
        uncertainty_factors=uncertainty,
    )


def generate_explanations(
    analysis: AnomalyAnalysis,
    ref_bgr: np.ndarray,
    obs_aligned_bgr: np.ndarray,
    inspection_result: InspectionResult,
) -> list[RegionExplanation]:
    """Generate per-region explanations for all anomaly findings."""
    return [
        explain_finding(f, ref_bgr, obs_aligned_bgr, inspection_result)
        for f in analysis.findings
    ]
