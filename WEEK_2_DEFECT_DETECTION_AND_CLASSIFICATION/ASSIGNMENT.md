# Week 2 Assignment — Defect Classification & Overkill Filtering

Based on [RESOURCES.md](RESOURCES.md), extend your Week 1 pipeline to classify defects and filter false calls:

### Tasks
1. **Create Your Branch:** `git checkout -b week-2/<your-name-or-team>`
2. **Classify Candidate Regions:**
   - Categorize detected regions into packaging defect classes (`broken_wire_bond`, `die_surface_scratch`, `solder_bridge`, `die_edge_chipping`) vs. `harmless_overkill`.
   - Build a classical CV baseline first, then compare against a lightweight PyTorch CNN/embedding classifier.
3. **Evaluate Precision, Recall, F1 & Overkill Reduction:**
   - Implement IoU-based matching against ground-truth defect bounding boxes.
   - Measure **Precision, Recall, F1, Overkill Filtered, and Inference Latency (ms)** on held-out test images.
   - Verify harmless lighting/dust images are filtered while critical wire-bond defects maintain high recall.
4. **Submit Code + Feedback:**
   - Fill out [SUBMISSION.md](SUBMISSION.md) with your Baseline vs. Improved table and failure cases, then open a PR for mentor review.
