# Week 3 Assignment — Wafer-Map Yield Analytics & Explainable AI

Based on [RESOURCES.md](RESOURCES.md), build spatial wafer-map yield analytics and region-level XAI explanations:

### Tasks
1. **Create Your Branch:** `git checkout -b week-3/<your-name-or-team>`
2. **Wafer-Map Spatial Pattern Classifier:**
   - Implement yield calculation (`passing_dies / total_valid_dies`) and spatial pattern classification (`center_cluster`, `edge_ring`, `scratch`, `random`) on synthetic wafer maps and/or the public WM-811K dataset.
3. **Explainable AI (XAI) for AOI Findings:**
   - For every flagged defect region, compute interpretable local evidence (`structural_drop`, `luminance_delta`, `edge_density_delta`, and `uncertainty_factors` when alignment falls back or lighting shifts).
   - Optionally generate Grad-CAM heatmaps if using a CNN classifier.
4. **Submit Code + Feedback:**
   - Fill out [SUBMISSION.md](SUBMISSION.md) with your wafer-map accuracy and XAI audit, then open a PR for mentor review.
