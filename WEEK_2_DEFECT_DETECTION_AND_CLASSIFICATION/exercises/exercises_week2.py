"""Week 2 Exercises: Overkill Filtering & Defect Classification."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION" / "src"))
from evaluate_week2 import evaluate_osat_dataset  # noqa: E402

if __name__ == "__main__":
    print("Exercise -> Benchmark Results:", evaluate_osat_dataset())
