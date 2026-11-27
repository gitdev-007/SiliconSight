"""Semiconductor packaging defect classification & AOI overkill (false-call) filtering."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
import cv2
import numpy as np

from .inspection import DefectRegion, DieInspectionResult


@dataclass
class ClassifiedDefect:
    defect_id: str
    defect_type: str
    severity: str
    is_overkill_false_call: bool
    confidence: float
    x: int
    y: int
    width: int
    height: int
    area_px: int
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class DefectClassificationSummary:
    total_candidates: int
    true_defects: list[ClassifiedDefect]
    filtered_overkill: list[ClassifiedDefect]
    overkill_reduction_ratio: float
    overall_pass_fail: str
    annotated_image: np.ndarray

    def summary(self) -> dict[str, Any]:
        return {
            "total_candidates": self.total_candidates,
            "true_defect_count": len(self.true_defects),
            "filtered_overkill_count": len(self.filtered_overkill),
            "overkill_reduction_ratio": round(float(self.overkill_reduction_ratio), 4),
            "overall_pass_fail": self.overall_pass_fail,
            "true_defects": [d.to_dict() for d in self.true_defects],
            "filtered_overkill": [d.to_dict() for d in self.filtered_overkill],
        }


def _classify_single_region(
    region: DefectRegion,
    ref_bgr: np.ndarray,
    obs_bgr: np.ndarray,
) -> tuple[str, str, bool, float, str]:
    """Classify a candidate AOI region into packaging defect type or harmless overkill."""
    x, y, w, h = region.x, region.y, region.width, region.height
    h_img, w_img = obs_bgr.shape[:2]
    ref_roi = ref_bgr[y : y + h, x : x + w]
    obs_roi = obs_bgr[y : y + h, x : x + w]

    # Small low-contrast flecks -> likely harmless dust/glare overkill
    if region.area_px < 140 and region.mean_difference < 65.0:
        return (
            "harmless_overkill_noise",
            "info",
            True,
            0.78,
            f"Small area ({region.area_px} px) and moderate diff ({region.mean_difference:.1f}); filtered as AOI overkill.",
        )

    # Check if region sits in the wire-bond ring (between die edge and leadframe)
    cx = x + w / 2.0
    cy = y + h / 2.0
    in_die_core = (0.26 * w_img <= cx <= 0.74 * w_img) and (0.26 * h_img <= cy <= 0.74 * h_img)

    if not in_die_core:
        # Check gold wire disappearance (yellow/gold channel drop)
        ref_hsv = cv2.cvtColor(ref_roi, cv2.COLOR_BGR2HSV)
        obs_hsv = cv2.cvtColor(obs_roi, cv2.COLOR_BGR2HSV)
        ref_gold = float(np.mean((ref_hsv[:, :, 0] >= 15) & (ref_hsv[:, :, 0] <= 38) & (ref_hsv[:, :, 1] > 90)))
        obs_gold = float(np.mean((obs_hsv[:, :, 0] >= 15) & (obs_hsv[:, :, 0] <= 38) & (obs_hsv[:, :, 1] > 90)))
        if ref_gold - obs_gold > 0.03:
            return (
                "broken_wire_bond",
                "critical",
                False,
                0.89,
                "Gold wire-bond signature dropped in peripheral bond zone.",
            )
        if region.area_px > 600:
            return (
                "solder_bridge_contamination",
                "high",
                False,
                0.83,
                "Large foreign/solder anomaly in leadframe/pad perimeter.",
            )

    # Inside die core: scratch vs edge chipping
    if cx > 0.65 * w_img or cy > 0.65 * h_img or cx < 0.35 * w_img or cy < 0.35 * h_img:
        if float(np.mean(obs_roi)) < float(np.mean(ref_roi)) - 18.0:
            return (
                "die_edge_chipping",
                "high",
                False,
                0.84,
                "Die perimeter intensity drop consistent with edge chipping.",
            )

    return (
        "die_surface_scratch",
        "high",
        False,
        0.85,
        f"Structural surface defect on active die region ({region.area_px} px).",
    )


def classify_defects(
    inspection: DieInspectionResult,
    reference_bgr: np.ndarray,
    *,
    filter_overkill: bool = True,
) -> DefectClassificationSummary:
    """Classify all candidate SSIM regions and optionally filter AOI false calls."""
    true_defects: list[ClassifiedDefect] = []
    filtered: list[ClassifiedDefect] = []

    annotated = inspection.aligned_observed.copy()
    for idx, region in enumerate(inspection.regions, start=1):
        dtype, sev, is_overkill, conf, rationale = _classify_single_region(
            region, reference_bgr, inspection.aligned_observed
        )
        item = ClassifiedDefect(
            defect_id=f"DEF-{idx:02d}",
            defect_type=dtype,
            severity=sev,
            is_overkill_false_call=is_overkill,
            confidence=round(conf, 3),
            x=region.x,
            y=region.y,
            width=region.width,
            height=region.height,
            area_px=region.area_px,
            rationale=rationale,
        )
        if is_overkill and filter_overkill:
            filtered.append(item)
            color = (148, 163, 184)
        else:
            true_defects.append(item)
            color = (68, 68, 239) if sev in ("critical", "high") else (245, 158, 11)

        cv2.rectangle(annotated, (item.x, item.y), (item.x + item.width, item.y + item.height), color, 2)
        cv2.putText(
            annotated,
            f"{item.defect_type} ({item.confidence:.2f})",
            (item.x, max(16, item.y - 6)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.42,
            color,
            1,
            cv2.LINE_AA,
        )

    total = len(inspection.regions)
    overkill_ratio = (len(filtered) / float(total)) if total > 0 else 0.0
    status = "FAIL_REVIEW_REQUIRED" if true_defects else "PASS_NO_TRUE_DEFECTS_FLAGGED"

    return DefectClassificationSummary(
        total_candidates=total,
        true_defects=true_defects,
        filtered_overkill=filtered,
        overkill_reduction_ratio=overkill_ratio,
        overall_pass_fail=status,
        annotated_image=annotated,
    )
