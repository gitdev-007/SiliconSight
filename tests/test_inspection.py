"""Core regression tests for SiliconSight."""
from __future__ import annotations

import numpy as np
import pytest
from siliconsight.inspection import inspect_die_pair
from siliconsight.wafer_analytics import analyze_wafer_map


def test_identical_die_has_high_ssim() -> None:
    img = np.full((256, 256, 3), 40, dtype=np.uint8)
    res = inspect_die_pair(img, img.copy(), align=False)
    assert res.ssim_score > 0.99
    assert len(res.regions) == 0


def test_rejects_empty_image() -> None:
    img = np.full((64, 64, 3), 20, dtype=np.uint8)
    with pytest.raises(ValueError):
        inspect_die_pair(img, np.array([]))


def test_wafer_map_yield_bounds() -> None:
    wmap = np.zeros((16, 16), dtype=np.int32)
    wmap[0, 0] = -1
    wmap[7:9, 7:9] = 1
    res = analyze_wafer_map(wmap)
    assert 0.0 <= res.yield_percent <= 100.0
    assert res.failing_dies == 4
