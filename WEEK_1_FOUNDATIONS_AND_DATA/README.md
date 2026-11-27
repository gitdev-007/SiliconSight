# Week 1 — Foundations, Semiconductor AOI & Data Preparation

**Time Allocation:** 6–8 hours | **Format:** Guided Independent Study

---

## 1. Week Objectives
- Understand how Automated Optical Inspection (AOI) works in OSAT / power semiconductor (SiC/GaN) packaging lines.
- Load, preprocess, and align golden-reference vs. inspected die images using OpenCV and ORB homography.
- Compute Structural Similarity (SSIM), difference heatmaps, and candidate defect bounding boxes.
- Understand **AOI overkill (false calls)** and strict epistemic limits (optical AOI does not replace electrical/parametric testing).

## 2. Topics to Learn
1. Semiconductor packaging anatomy: silicon/SiC die, bond pads, gold wire bonds, leadframe, die-attach.
2. Digital images, BGR/LAB color spaces, and CLAHE illumination normalization.
3. Die alignment (ORB keypoints + RANSAC homography).
4. SSIM difference maps and morphological defect isolation.
5. Dataset manifests, train/val/test splits, and labeling hygiene.

## 3. Prerequisites
- Python 3.10+, `pip install -r requirements-dev.txt`, and `python scripts/create_sample_data.py`.

## 4. Detailed Day-by-Day Schedule (6–8 Hours Total)
| Day | Duration | Activity |
|---|---|---|
| **Day 1** | 1.5 h | Read [learning_material/01_osat_aoi_and_ssim.md](learning_material/01_osat_aoi_and_ssim.md) and [research_papers/README.md](research_papers/README.md). |
| **Day 2** | 1.5 h | Run [notebooks/week1_die_inspection_and_ssim.ipynb](notebooks/week1_die_inspection_and_ssim.ipynb). |
| **Day 3** | 1.5 h | Execute `src/week1_baseline.py` and `exercises/exercises_week1.py`. |
| **Day 4** | 1.5 h | Inspect `common/data/annotations/synthetic_manifest.csv` and log harmless overkill cases. |
| **Day 5** | 1.0–2.0 h | Complete `assignments/ASSIGNMENT_WEEK_1.md`, run `pytest WEEK_1_FOUNDATIONS_AND_DATA/tests`, and fill `deliverables/WEEK_1_REPORT_TEMPLATE.md`. |

## 5. Code Execution Commands
```bash
python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py
python WEEK_1_FOUNDATIONS_AND_DATA/exercises/exercises_week1.py
pytest WEEK_1_FOUNDATIONS_AND_DATA/tests
```

## 6. Expected Outputs & Submission Checklist
- `outputs/week1/week1_report.json`, `week1_heatmap.png`, `week1_annotated.png`, `week1_comparison.png`.
- **Mentor Check:** Student clearly distinguishes physical surface anomalies from electrical open/short failures.
