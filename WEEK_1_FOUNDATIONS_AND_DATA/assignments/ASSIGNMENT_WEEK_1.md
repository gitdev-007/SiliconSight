# Assignment — Week 1: Foundations, SSIM & Data Preparation

## Tasks
1. **Run the Baseline Pipeline:**
   Execute `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py` on the bundled sample pair (`reference_rack.png` vs `inspection_rack.png`) and on at least 3 pairs from `common/data/sample/synthetic_dataset/`.
2. **Threshold & Alignment Sensitivity Study:**
   Test `difference_threshold` values `20`, `38`, and `60` on `pair_05_lighting_shift.png` and `pair_06_camera_shift.png`. Record SSIM, alignment method, and region count in a table.
3. **Dataset Manifest & Error Log:**
   Inspect `common/data/annotations/synthetic_manifest.csv` and document **at least 5 harmless visual variations** (e.g., lighting, blur, minor shift, glare, LED flicker) that could trigger false alarms.
4. **Epistemic Boundary Statement:**
   Write a 1-paragraph explanation of why a low SSIM score or red bounding box does **not** prove electrical disconnection or hardware failure.

## Submission
Save your write-up in `WEEK_1_FOUNDATIONS_AND_DATA/deliverables/WEEK_1_REPORT_TEMPLATE.md` and verify `pytest WEEK_1_FOUNDATIONS_AND_DATA/tests` passes.
