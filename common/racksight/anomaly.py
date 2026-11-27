"""Visual anomaly detection and severity scoring for RACKSIGHT.

Combines SSIM difference regions, local color/edge feature shifts, and
component-level changes into structured anomaly findings with confidence
estimates and explicit epistemic boundaries.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
import cv2
import numpy as np

from .inspection import DifferenceRegion, InspectionResult
from .detection import DetectionResult


@dataclass
class AnomalyFinding:
    finding_id: str
    category: str
    severity: str
    confidence: float
    x: int
    y: int
    width: int
    height: int
    area_px: int
    description: str
    uncertainty_note: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class AnomalyAnalysis:
    overall_anomaly_score: float
    status: str
    findings: list[AnomalyFinding]
    not_verified: list[str]

    def summary(self) -> dict[str, Any]:
        return {
            "overall_anomaly_score": round(float(self.overall_anomaly_score), 4),
            "status": self.status,
            "finding_count": len(self.findings),
            "findings": [f.to_dict() for f in self.findings],
            "not_verified": self.not_verified,
        }


NOT_VERIFIED_ITEMS = [
    "electrical continuity",
    "cable continuity or pinout",
    "network link / connectivity status",
    "internal hardware health or temperature",
    "power load or voltage",
]


def _classify_region_anomaly(
    region: DifferenceRegion,
    ref_bgr: np.ndarray,
    obs_bgr: np.ndarray,
    obs_det: DetectionResult | None,
) -> tuple[str, str, float, str]:
    """Categorize a difference region using local visual cues and detections."""
    x, y, w, h = region.x, region.y, region.width, region.height
    ref_roi = ref_bgr[y : y + h, x : x + w]
    obs_roi = obs_bgr[y : y + h, x : x + w]

    ref_mean = float(np.mean(ref_roi)) if ref_roi.size else 0.0
    obs_mean = float(np.mean(obs_roi)) if obs_roi.size else 0.0
    intensity_drop = ref_mean - obs_mean

    # Check overlap with detected empty_slot or cable
    if obs_det is not None:
        for comp in obs_det.components:
            if comp.label == "empty_slot":
                ix1, iy1 = max(x, comp.x), max(y, comp.y)
                ix2, iy2 = min(x + w, comp.x + comp.width), min(y + h, comp.y + comp.height)
                if ix2 > ix1 and iy2 > iy1:
                    return (
                        "missing_or_removed_component",
                        "high",
                        0.87,
                        f"Region overlaps detected EMPTY SLOT ({comp.component_id}); intensity dropped by {intensity_drop:.1f}.",
                    )
            if comp.label == "unexpected_device":
                ix1, iy1 = max(x, comp.x), max(y, comp.y)
                ix2, iy2 = min(x + w, comp.x + comp.width), min(y + h, comp.y + comp.height)
                if ix2 > ix1 and iy2 > iy1:
                    return (
                        "unexpected_component",
                        "high",
                        0.84,
                        f"Region overlaps unexpected component ({comp.component_id}).",
                    )
        for cable in obs_det.cables:
            ix1, iy1 = max(x, cable.x), max(y, cable.y)
            ix2, iy2 = min(x + w, cable.x + cable.width), min(y + h, cable.y + cable.height)
            if ix2 > ix1 and iy2 > iy1:
                return (
                    "visible_cable_shift",
                    "medium",
                    0.76,
                    "Visible cable geometry changed relative to reference; physical connectivity remains unknown.",
                )

    if region.area_px > 4000 and abs(intensity_drop) > 15:
        return (
            "major_structural_difference",
            "high",
            0.80,
            f"Large structural change ({region.area_px} px, mean diff {region.mean_difference:.1f}).",
        )
    if region.area_px < 400:
        return (
            "minor_local_change",
            "low",
            0.58,
            "Small local difference (e.g., LED state, reflection, or minor shift).",
        )
    return (
        "moderate_visual_difference",
        "medium",
        0.70,
        f"Moderate structural difference ({region.area_px} px).",
    )


def analyze_anomalies(
    inspection_result: InspectionResult,
    reference_bgr: np.ndarray,
    observed_aligned_bgr: np.ndarray,
    observed_detection: DetectionResult | None = None,
) -> AnomalyAnalysis:
    """Produce structured anomaly findings and an overall score from inspection outputs."""
    findings: list[AnomalyFinding] = []
    for idx, region in enumerate(inspection_result.regions, start=1):
        cat, sev, conf, desc = _classify_region_anomaly(
            region, reference_bgr, observed_aligned_bgr, observed_detection
        )
        findings.append(
            AnomalyFinding(
                finding_id=f"ANOM-{idx:02d}",
                category=cat,
                severity=sev,
                confidence=round(conf, 3),
                x=region.x,
                y=region.y,
                width=region.width,
                height=region.height,
                area_px=region.area_px,
                description=desc,
                uncertainty_note="Visual evidence only; confirm via physical inspection or DCIM.",
            )
        )

    # Combine (1 - SSIM) and changed_pixel_ratio into bounded [0, 1] score
    ssim_gap = max(0.0, 1.0 - float(inspection_result.ssim_score))
    raw_score = min(1.0, 0.65 * min(1.0, ssim_gap * 4.0) + 0.35 * min(1.0, inspection_result.changed_pixel_ratio * 10.0))
    if not findings:
        status = "nominal_no_major_visual_differences"
    elif any(f.severity == "high" for f in findings):
        status = "high_severity_visual_discrepancies"
    else:
        status = "minor_or_moderate_visual_differences"

    return AnomalyAnalysis(
        overall_anomaly_score=round(raw_score, 4),
        status=status,
        findings=findings,
        not_verified=list(NOT_VERIFIED_ITEMS),
    )
