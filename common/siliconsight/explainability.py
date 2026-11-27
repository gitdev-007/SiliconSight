"""Explainable AI (XAI) local evidence and uncertainty reporting for SiliconSight."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
import cv2
import numpy as np

from .defect_classifier import ClassifiedDefect
from .inspection import DieInspectionResult


@dataclass
class DefectExplanation:
    defect_id: str
    defect_type: str
    structural_drop: float
    luminance_delta: float
    edge_density_delta: float
    confidence: float
    summary: str
    uncertainty_factors: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def explain_defect(
    defect: ClassifiedDefect,
    ref_bgr: np.ndarray,
    inspection: DieInspectionResult,
) -> DefectExplanation:
    x, y, w, h = defect.x, defect.y, defect.width, defect.height
    ref_roi = ref_bgr[y : y + h, x : x + w]
    obs_roi = inspection.aligned_observed[y : y + h, x : x + w]

    ref_gray = cv2.cvtColor(ref_roi, cv2.COLOR_BGR2GRAY) if ref_roi.size else np.zeros((1, 1), dtype=np.uint8)
    obs_gray = cv2.cvtColor(obs_roi, cv2.COLOR_BGR2GRAY) if obs_roi.size else np.zeros((1, 1), dtype=np.uint8)

    edge_delta = float(np.mean(cv2.Canny(obs_gray, 50, 150) > 0) - np.mean(cv2.Canny(ref_gray, 50, 150) > 0))
    lum_delta = float(np.mean(obs_gray) - np.mean(ref_gray))
    diff_roi = inspection.difference_map[y : y + h, x : x + w]
    structural_drop = float(np.mean(diff_roi) / 255.0) if diff_roi.size else 0.0

    uncertainty: list[str] = []
    if inspection.alignment_method in ("resize_fallback", "resize_only"):
        uncertainty.append("Die alignment fell back to resizing; die rotation/shift may inflate differences.")
    if abs(lum_delta) > 22.0:
        uncertainty.append("Large illumination shift detected; verify microscope exposure consistency.")
    if defect.is_overkill_false_call:
        uncertainty.append("Flagged as likely AOI overkill/false call; confirm sampling audit policy.")
    if not uncertainty:
        uncertainty.append("Optical AOI evidence only; confirm electrical/parametric pass via ATE/SLT.")

    summary = (
        f"{defect.defect_id} ({defect.defect_type}): structural_drop={structural_drop:.2f}, "
        f"luminance_delta={lum_delta:+.1f}, edge_delta={edge_delta:+.3f}."
    )
    return DefectExplanation(
        defect_id=defect.defect_id,
        defect_type=defect.defect_type,
        structural_drop=round(structural_drop, 4),
        luminance_delta=round(lum_delta, 2),
        edge_density_delta=round(edge_delta, 4),
        confidence=defect.confidence,
        summary=summary,
        uncertainty_factors=uncertainty,
    )


def generate_defect_explanations(
    defects: list[ClassifiedDefect],
    ref_bgr: np.ndarray,
    inspection: DieInspectionResult,
) -> list[DefectExplanation]:
    return [explain_defect(d, ref_bgr, inspection) for d in defects]
