# Evaluation Guide

## Measurable Metrics Implemented in `common/racksight/metrics.py`
1. **Precision, Recall, F1-Score:** Computed via `evaluate_region_detection(pred_boxes, gt_boxes, iou_threshold)`.
2. **mAP (macro-averaged precision proxy at fixed IoU):** `compute_map()`.
3. **SSIM:** Computed in `inspect_pair()` via `skimage.metrics.structural_similarity`.
4. **False Positive Rate (FPR):** `false_positive_rate(fp, tn)` — critical for normal/lighting-shift pairs.
5. **Detection Latency (ms):** `measure_latency()`.
6. **OCR Accuracy:** `character_error_rate()` (Levenshtein CER) and `exact_field_accuracy()`.

## Rules for Honest Benchmarking
- Never tune thresholds on the test split and report those numbers as unbiased generalization.
- Always report baseline-versus-improved results side by side on the exact same pairs.
- Never fabricate or round up benchmark numbers.
