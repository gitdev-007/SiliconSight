"""Week 2 Quantitative Evaluation on Synthetic OSAT Benchmark."""
from __future__ import annotations

import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image, normalize_illumination_clahe  # noqa: E402
from siliconsight.defect_classifier import classify_defects  # noqa: E402
from siliconsight.inspection import inspect_die_pair  # noqa: E402
from siliconsight.metrics import evaluate_defect_detection, measure_latency  # noqa: E402


def evaluate_osat_dataset() -> dict:
    manifest_path = ROOT / "common" / "data" / "annotations" / "synthetic_manifest.csv"
    ann_path = ROOT / "common" / "data" / "annotations" / "synthetic_annotations.csv"

    gt_by_image: dict[str, list[tuple[int, int, int, int]]] = {}
    with ann_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            gt_by_image.setdefault(row["image_path"], []).append(
                (int(row["x"]), int(row["y"]), int(row["width"]), int(row["height"]))
            )

    evals = []
    latencies = []
    overkill_filtered = 0
    with manifest_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ref = normalize_illumination_clahe(load_bgr_image(ROOT / row["reference_path"]))
            obs = normalize_illumination_clahe(load_bgr_image(ROOT / row["inspection_path"]))
            insp, t1 = measure_latency(inspect_die_pair, ref, obs)
            cls, t2 = measure_latency(classify_defects, insp, ref, filter_overkill=True)
            latencies.append(t1 + t2)
            overkill_filtered += len(cls.filtered_overkill)
            pred_boxes = [(d.x, d.y, d.width, d.height) for d in cls.true_defects]
            gt_boxes = gt_by_image.get(row["inspection_path"], [])
            evals.append(evaluate_defect_detection(pred_boxes, gt_boxes, iou_threshold=0.2))

    return {
        "evaluated_pairs": len(evals),
        "mean_precision": round(sum(e["precision"] for e in evals) / len(evals), 4),
        "mean_recall": round(sum(e["recall"] for e in evals) / len(evals), 4),
        "mean_f1": round(sum(e["f1"] for e in evals) / len(evals), 4),
        "total_overkill_filtered": overkill_filtered,
        "mean_latency_ms": round(sum(latencies) / len(latencies), 2),
    }


if __name__ == "__main__":
    print("Week 2 OSAT Benchmark:", evaluate_osat_dataset())
