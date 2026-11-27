# Week 1 — Foundations, Computer Vision & Data Preparation

**Time Allocation:** 6–8 hours | **Format:** Guided Independent Study

---

## 1. Week Objectives
- Understand how a computer represents and processes a digital data-centre server rack image.
- Learn image preprocessing, grayscale conversion, color spaces, and illumination normalization.
- Align reference and inspection rack images using ORB feature matching and homography.
- Compute Structural Similarity Index (SSIM), difference heatmaps, and candidate change regions.
- Understand dataset creation, manifest logging, and strict epistemic boundaries (what images can and cannot prove).

## 2. Topics to Learn
1. Introduction to computer vision for physical infrastructure inspection.
2. Python, NumPy arrays, Matplotlib visualization, and OpenCV (`cv2`).
3. Digital images, BGR/RGB/GRAY/LAB color spaces, and CLAHE illumination normalization.
4. Image registration and alignment (ORB keypoints + RANSAC homography).
5. Structural Similarity Index (SSIM) vs. pixel-wise MSE.
6. Difference maps, morphological filtering, and contour-based region extraction.
7. Dataset creation, train/val/test splitting, and annotation manifests.

## 3. Prerequisites
- Basic Python 3.10+ (functions, lists, dictionaries).
- Repository cloned and virtual environment activated with `pip install -r requirements-dev.txt`.

## 4. Detailed Day-by-Day Schedule (6–8 Hours Total)

| Day | Duration | Activity |
|---|---|---|
| **Day 1** | 1.5 h | Read [learning_material/01_cv_and_rack_images.md](learning_material/01_cv_and_rack_images.md) and [../../docs/SAFETY_AND_LIMITATIONS.md](../../docs/SAFETY_AND_LIMITATIONS.md). |
| **Day 2** | 1.5 h | Work through [notebooks/week1_foundations_and_ssim.ipynb](notebooks/week1_foundations_and_ssim.ipynb) step-by-step. |
| **Day 3** | 1.5 h | Run `src/week1_baseline.py`, inspect generated outputs, and complete `exercises/exercises_week1.py`. |
| **Day 4** | 1.5 h | Design your dataset manifest using `common/data/annotations/manifest_template.csv` and read `research_papers/README.md`. |
| **Day 5** | 1.0–2.0 h | Complete `assignments/ASSIGNMENT_WEEK_1.md`, run `pytest WEEK_1_FOUNDATIONS_AND_DATA/tests`, and fill `deliverables/WEEK_1_REPORT_TEMPLATE.md`. |

## 5. Recommended Resources
- OpenCV-Python Tutorials: https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html
- scikit-image SSIM Guide: https://scikit-image.org/docs/stable/auto_examples/transform/plot_ssim.html
- NumPy Quickstart: https://numpy.org/doc/stable/user/quickstart.html

## 6. Research Paper References
See [research_papers/README.md](research_papers/README.md) for full citations (Wang et al. 2004 on SSIM; Rublee et al. 2011 on ORB).

## 7. Step-by-Step Implementation Instructions
1. Ensure sample data exists: `python scripts/create_sample_data.py`
2. Run the Week 1 baseline pipeline: `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py`
3. Inspect `outputs/week1/` for `week1_report.json`, `week1_annotated.png`, `week1_heatmap.png`, and `week1_comparison.png`.
4. Complete the 3 coding exercises in `exercises/exercises_week1.py` and compare with `exercises/solutions_week1.py`.

## 8. Code Execution Commands
```bash
python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py --reference common/data/sample/reference_rack.png --observed common/data/sample/inspection_rack.png --out-dir outputs/week1
python WEEK_1_FOUNDATIONS_AND_DATA/exercises/exercises_week1.py
pytest WEEK_1_FOUNDATIONS_AND_DATA/tests
```

## 9. Practical Assignments
See [assignments/ASSIGNMENT_WEEK_1.md](assignments/ASSIGNMENT_WEEK_1.md).

## 10. Expected Outputs
- `outputs/week1/week1_report.json`: SSIM score, changed-pixel ratio, alignment method, and region bounding boxes.
- `outputs/week1/week1_heatmap.png`: TURBO colormap visualization of `(1 - SSIM) * 127.5`.
- `outputs/week1/week1_annotated.png`: Inspection image with red bounding boxes (`R1`, `R2`, ...).
- `outputs/week1/week1_comparison.png`: Side-by-side reference vs. inspection panel.

## 11. Common Errors and Solutions
- **`ModuleNotFoundError: No module named 'racksight'`**: Run from the repository root or run `pip install -e .`. Our scripts also add `common/` to `sys.path` automatically.
- **`cv2.imread` returns `None`**: Verify the image path is relative to the repository root.
- **High false positives on bright images**: Enable CLAHE normalization (`--normalize`) or increase `--threshold`.

## 12. Weekly Evaluation Rubric (100 Points)
- Concept understanding (SSIM & epistemic limits): 25 pts
- Working script & exercises execution: 30 pts
- Dataset manifest & error log quality: 25 pts
- Unit tests passing & clean documentation: 20 pts

## 13. Final Submission Checklist & Mentor Review
- [ ] `src/week1_baseline.py` runs without errors on sample and synthetic pairs.
- [ ] All exercises in `exercises_week1.py` completed.
- [ ] `pytest WEEK_1_FOUNDATIONS_AND_DATA/tests` passes.
- [ ] Deliverable report completed in `deliverables/`.
- [ ] **Mentor Check:** Student clearly states that SSIM/visual diffs do NOT prove electrical continuity or hardware health.
