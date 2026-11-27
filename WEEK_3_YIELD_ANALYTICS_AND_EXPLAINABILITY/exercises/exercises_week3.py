"""Week 3 Exercises: Wafer-Map Spatial Pattern Classification."""
from __future__ import annotations

from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common"))
from siliconsight.wafer_analytics import analyze_wafer_map  # noqa: E402

if __name__ == "__main__":
    for pat in ("center", "edge_ring", "scratch", "random"):
        wmap = np.load(ROOT / "common" / "data" / "sample" / "wafer_maps" / f"wafer_{pat}.npy")
        res = analyze_wafer_map(wmap)
        print(f"wafer_{pat} -> yield={res.yield_percent}%, pattern={res.dominant_pattern}")
