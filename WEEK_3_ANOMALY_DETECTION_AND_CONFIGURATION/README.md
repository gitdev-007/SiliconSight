# Week 3 — Anomaly Detection & Configuration Verification

**Time Allocation:** 6–8 hours | **Format:** Guided Independent Study

---

## 1. Week Objectives
- Detect missing, unexpected, or altered visible components in server rack images.
- Compare OCR-extracted asset labels and detected components against an expected rack manifest (`common/config/rack_manifest.example.json`).
- Identify visible cable-routing discrepancies where evidence is sufficient.
- Produce a bounded anomaly score (`0.0` to `1.0`), per-region severity, confidence estimates, and explainable AI (XAI) justifications.
- Enforce strict epistemic boundaries: **never claim electrical continuity, cable continuity, network status, or internal hardware health from photographs alone.**

## 2. Topics to Learn
1. Visual anomaly detection (structural difference + feature-based scoring).
2. Image segmentation & morphological region isolation.
3. Reference-versus-inspection comparison & manifest validation.
4. Statistical evaluation (False Positive Rate, Precision/Recall, AUROC concepts).
5. Explainable AI (XAI): region-grounded evidence (`structural_drop`, `luminance_delta`, `edge_density_delta`) and uncertainty reporting.

## 3. Prerequisites
- Completion of Week 1 & Week 2.
- `common/data/sample/synthetic_dataset/` generated via `scripts/create_sample_data.py`.

## 4. Detailed Day-by-Day Schedule (6–8 Hours Total)

| Day | Duration | Activity |
|---|---|---|
| **Day 1** | 1.5 h | Read [learning_material/01_anomaly_and_config_verification.md](learning_material/01_anomaly_and_config_verification.md) and [research_papers/README.md](research_papers/README.md). |
| **Day 2** | 1.5 h | Work through [notebooks/week3_anomaly_and_xai.ipynb](notebooks/week3_anomaly_and_xai.ipynb). |
| **Day 3** | 1.5 h | Run `src/week3_anomaly_and_config.py` across normal, missing-server, moved-cable, and swapped-label pairs. |
| **Day 4** | 1.5 h | Complete `exercises/exercises_week3.py` and test controlled defective examples. |
| **Day 5** | 1.0–2.0 h | Complete `assignments/ASSIGNMENT_WEEK_3.md`, run `pytest WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/tests`, and fill `deliverables/WEEK_3_REPORT_TEMPLATE.md`. |

## 5. Recommended Resources
- scikit-learn Outlier & Anomaly Detection Guide: https://scikit-learn.org/stable/modules/outlier_detection.html
- MVTec AD Benchmark Overview: https://www.mvtec.com/company/research/datasets/mvtec-ad

## 6. Research Paper References
See [research_papers/README.md](research_papers/README.md).

## 7. Step-by-Step Implementation Instructions
1. Run the Week 3 anomaly & configuration verification engine:
   `python WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/src/week3_anomaly_and_config.py`
2. Inspect `outputs/week3/week3_analysis.json` for `anomaly_analysis`, `configuration_verification`, `explanations`, and `not_verified` fields.

## 8. Code Execution Commands
```bash
python WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/src/week3_anomaly_and_config.py --reference common/data/sample/reference_rack.png --observed common/data/sample/inspection_rack.png --manifest common/config/rack_manifest.example.json --out-dir outputs/week3
python WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/exercises/exercises_week3.py
pytest WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/tests
```

## 9. Practical Assignments
See [assignments/ASSIGNMENT_WEEK_3.md](assignments/ASSIGNMENT_WEEK_3.md).

## 10. Expected Outputs
- `outputs/week3/week3_analysis.json`: Anomaly score, severity-tagged findings, manifest compliance ratio, missing/unexpected assets, XAI feature deltas, and explicit `unknown` states.
- `outputs/week3/week3_annotated.png`: Inspection image highlighting anomaly regions.

## 11. Common Errors and Solutions
- **Missing manifest file**: Pass `--manifest common/config/rack_manifest.example.json`.
- **High anomaly score on `pair_05_lighting_shift.png`**: Lighting shifts alter luminance globally; inspect `uncertainty_factors` in the XAI output and test CLAHE normalization.

## 12. Weekly Evaluation Rubric (100 Points)
- Anomaly scoring & manifest verification execution: 30 pts
- Controlled defective vs. normal comparison & FPR analysis: 30 pts
- Explainability & uncertainty reporting: 20 pts
- Unit tests & adherence to epistemic boundaries: 20 pts

## 13. Final Submission Checklist & Mentor Review
- [ ] Tested on normal, missing_server, moved_cable, swapped_label, and extra_device scenarios.
- [ ] `pytest WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/tests` passes.
- [ ] **Mentor Check:** Report explicitly lists electrical continuity, cable continuity, and network link status as `unknown`.
