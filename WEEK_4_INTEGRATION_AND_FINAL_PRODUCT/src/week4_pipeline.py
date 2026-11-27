"""Week 4 End-to-End SiliconSight OSAT AOI & Yield Analytics Pipeline."""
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

from common.utilities.image_io import make_side_by_side, normalize_illumination_clahe  # noqa: E402
from siliconsight.defect_classifier import classify_defects  # noqa: E402
from siliconsight.explainability import generate_defect_explanations  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402
from siliconsight.metrics import measure_latency  # noqa: E402
from siliconsight.reporting import build_report, report_html_bytes, report_json_bytes  # noqa: E402
from siliconsight.wafer_analytics import analyze_wafer_map  # noqa: E402


def run_end_to_end_inspection(
    reference_bgr: np.ndarray,
    observed_bgr: np.ndarray,
    *,
    wafer_map: np.ndarray | None = None,
    difference_threshold: int = 35,
    min_region_area: int = 90,
    align: bool = True,
    normalize_lighting: bool = False,
    filter_overkill: bool = True,
    lot_id: str = "SILICONSIGHT-OSAT-LOT01",
) -> dict[str, Any]:
    ref_in = normalize_illumination_clahe(reference_bgr) if normalize_lighting else reference_bgr
    obs_in = normalize_illumination_clahe(observed_bgr) if normalize_lighting else observed_bgr

    insp, insp_ms = measure_latency(
        inspect_die_pair, ref_in, obs_in,
        difference_threshold=difference_threshold, min_region_area=min_region_area, align=align,
    )
    cls, cls_ms = measure_latency(classify_defects, insp, ref_in, filter_overkill=filter_overkill)
    explanations = generate_defect_explanations(cls.true_defects + cls.filtered_overkill, ref_in, insp)
    wafer_res = analyze_wafer_map(wafer_map) if wafer_map is not None else None

    report = build_report(
        insp, reference_bgr, observed_bgr,
        classification=cls, wafer_yield=wafer_res, explanations=explanations, lot_id=lot_id,
    )
    report["timings_ms"] = {
        "alignment_and_ssim_ms": insp_ms,
        "defect_classification_ms": cls_ms,
        "total_pipeline_ms": round(insp_ms + cls_ms, 2),
    }

    return {
        "inspection": insp,
        "classification": cls,
        "wafer_yield": wafer_res,
        "explanations": explanations,
        "report": report,
        "json_bytes": report_json_bytes(report),
        "html_bytes": report_html_bytes(report),
        "side_by_side": make_side_by_side(reference_bgr, cls.annotated_image),
    }
