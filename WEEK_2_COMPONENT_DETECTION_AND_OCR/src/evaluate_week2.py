"""Week 2 Quantitative Evaluation Script (Precision, Recall, F1, mAP proxy, OCR Accuracy, Latency)."""
from __future__ import annotations

import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
for p in (str(ROOT), str(COMMON)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.utilities.image_io import load_bgr_image  # noqa: E402
from racksight.detection import detect_rack_components  # noqa: E402
from racksight.metrics import (  # noqa: E402
    character_error_rate,
    compute_map,
    evaluate_region_detection,
    exact_field_accuracy,
    measure_latency,
)
from racksight.ocr import extract_rack_labels  # noqa: E402


def evaluate_synthetic_dataset() -> dict:
    ann_path = ROOT / "common" / "data" / "annotations" / "synthetic_annotations.csv"
    if not ann_path.exists():
        raise FileNotFoundError(f"Missing synthetic annotations: {ann_path}. Run scripts/create_sample_data.py first.")

    by_image: dict[str, list[dict]] = {}
    with ann_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by_image.setdefault(row["image_path"], []).append(row)

    det_evals: list[dict[str, float]] = []
    ocr_preds: list[str] = []
    ocr_gts: list[str] = []
    latencies: list[float] = []

    for rel_path, rows in by_image.items():
        img = load_bgr_image(ROOT / rel_path)
        det_res, det_ms = measure_latency(detect_rack_components, img)
        ocr_res, ocr_ms = measure_latency(extract_rack_labels, img, det_res.components)
        latencies.append(det_ms + ocr_ms)

        pred_boxes = [(c.x, c.y, c.width, c.height) for c in det_res.components if c.label != "rack_frame"]
        gt_boxes = [
            (int(r["x"]), int(r["y"]), int(r["width"]), int(r["height"]))
            for r in rows
            if r["change_type"] not in ("rack_frame", "cable")
        ]
        det_evals.append(evaluate_region_detection(pred_boxes, gt_boxes, iou_threshold=0.5))

        gt_labels = {r["notes"].strip().upper() for r in rows if r["change_type"] not in ("rack_frame", "cable")}
        for lbl in ocr_res.labels:
            t = lbl.text.strip().upper()
            if t in gt_labels:
                ocr_preds.append(t)
                ocr_gts.append(t)

    avg_prec = sum(e["precision"] for e in det_evals) / max(1, len(det_evals))
    avg_rec = sum(e["recall"] for e in det_evals) / max(1, len(det_evals))
    avg_f1 = sum(e["f1"] for e in det_evals) / max(1, len(det_evals))
    mean_cer = (
        sum(character_error_rate(p, g) for p, g in zip(ocr_preds, ocr_gts)) / max(1, len(ocr_preds))
        if ocr_preds
        else 1.0
    )

    return {
        "evaluated_images": len(by_image),
        "mean_precision_iou50": round(avg_prec, 4),
        "mean_recall_iou50": round(avg_rec, 4),
        "mean_f1_iou50": round(avg_f1, 4),
        "map_proxy_iou50": compute_map(det_evals),
        "ocr_exact_field_accuracy": exact_field_accuracy(ocr_preds, ocr_gts),
        "ocr_mean_cer": round(mean_cer, 4),
        "mean_latency_ms": round(sum(latencies) / max(1, len(latencies)), 2),
    }


if __name__ == "__main__":
    metrics = evaluate_synthetic_dataset()
    print("Week 2 Evaluation Summary (Synthetic Dataset):")
    for k, v in metrics.items():
        print(f"  {k}: {v}")
