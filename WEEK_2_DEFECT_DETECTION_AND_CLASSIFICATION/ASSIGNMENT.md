# Week 2 Assignment — Defect Classification & False-Call Reduction

Based on [RESOURCES.md](RESOURCES.md), complete these collaborative tasks:

### Tasks
1. **Run the Baseline Classifier:**
   Execute `python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/week2_defect_classifier.py` and inspect `outputs/week2/week2_classified_die.png` and `week2_defects.json`.
2. **Benchmark on the 8-Pair Synthetic OSAT Dataset:**
   Run `python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/evaluate_week2.py` to record baseline `mean_precision`, `mean_recall`, `mean_f1`, `total_overkill_filtered`, and `mean_latency_ms`.
3. **Improve Classification / Overkill Filtering:**
   Work with your teammates to improve `common/siliconsight/defect_classifier.py` (or add an optional lightweight PyTorch/embedding scorer) and compare **Baseline vs. Improved** metrics without leaking test pairs into threshold tuning.
   - Verify `die_08_dust_overkill.png` and `die_05_lighting_overkill.png` produce zero false alarms while keeping recall high on `die_02_broken_wire.png` through `die_07_edge_chipping.png`.

### Acceptance Criteria
- `pytest WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/tests -v` passes.
- Baseline vs. improved comparison table committed in your PR.
