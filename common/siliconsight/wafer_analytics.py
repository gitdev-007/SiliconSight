"""Wafer-map spatial yield analytics and pattern recognition for SiliconSight."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
import numpy as np


@dataclass
class WaferYieldAnalysis:
    total_valid_dies: int
    passing_dies: int
    failing_dies: int
    yield_percent: float
    dominant_pattern: str
    center_fail_rate: float
    edge_fail_rate: float
    notes: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def analyze_wafer_map(wafer_map: np.ndarray) -> WaferYieldAnalysis:
    """Analyze a 2D wafer map (0=pass, 1=fail, -1=outside) for yield and spatial pattern."""
    valid_mask = wafer_map >= 0
    total_valid = int(np.sum(valid_mask))
    if total_valid == 0:
        raise ValueError("Wafer map contains zero valid dies")

    fail_mask = wafer_map == 1
    failing = int(np.sum(fail_mask))
    passing = total_valid - failing
    yield_pct = (passing / float(total_valid)) * 100.0

    h, w = wafer_map.shape
    yy, xx = np.ogrid[:h, :w]
    cy, cx = (h - 1) / 2.0, (w - 1) / 2.0
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    max_r = max(1.0, min(h, w) / 2.0 - 0.5)

    center_zone = valid_mask & (dist <= max_r * 0.40)
    edge_zone = valid_mask & (dist >= max_r * 0.75)

    c_rate = float(np.sum(fail_mask & center_zone)) / max(1, int(np.sum(center_zone)))
    e_rate = float(np.sum(fail_mask & edge_zone)) / max(1, int(np.sum(edge_zone)))

    if failing / float(total_valid) < 0.05:
        pattern = "random_low_defect"
        note = "Low random defect density; nominal process."
    elif c_rate > e_rate * 2.0 and c_rate > 0.25:
        pattern = "center_cluster"
        note = "Center-clustered failures (check etch/deposition uniformity or chuck thermal hotspot)."
    elif e_rate > c_rate * 2.0 and e_rate > 0.25:
        pattern = "edge_ring"
        note = "Edge-ring failures (check edge-bead removal, CMP, or clamping)."
    else:
        pattern = "linear_or_mixed_scratch"
        note = "Spatial streak or mixed defect cluster; inspect handling robot / wafer carrier."

    return WaferYieldAnalysis(
        total_valid_dies=total_valid,
        passing_dies=passing,
        failing_dies=failing,
        yield_percent=round(yield_pct, 2),
        dominant_pattern=pattern,
        center_fail_rate=round(c_rate, 4),
        edge_fail_rate=round(e_rate, 4),
        notes=note,
    )
