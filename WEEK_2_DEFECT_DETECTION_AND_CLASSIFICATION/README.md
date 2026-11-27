# Week 2 — Packaging Defect Detection & AOI Overkill Reduction

**Time Allocation:** 6–8 hours | **Format:** Guided Independent Study

## 1. Week Objectives
- Classify candidate AOI anomalies into specific semiconductor packaging defects (`broken_wire_bond`, `die_surface_scratch`, `solder_bridge_contamination`, `die_edge_chipping`) vs. `harmless_overkill_noise`.
- Measure **Precision, Recall, F1, Overkill Reduction Ratio, and Inference Latency (ms)** across the 8-pair synthetic OSAT benchmark.

## 2. Code Execution Commands
```bash
python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/week2_defect_classifier.py
python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/evaluate_week2.py
python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/exercises/exercises_week2.py
pytest WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/tests
```
