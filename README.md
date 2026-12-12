# SiliconSight — AI-Driven Semiconductor Packaging Defect Inspection & Yield Analytics

# Mentee Handbook

### Mentor Information

| Field | Details |
| --- | --- |
| Name | Dev Tinker |
| Contact | 8946956006 |
| Mail | [25b1205@iitb.ac.in](mailto:25b1205@iitb.ac.in) |
| Github | https://github.com/gitdev-007/SiliconSight |

## Logistics

- Initial kickoff meet to align on scope, local setup, and Git branching (`week-X/<name>`).
- Mid-review submission post Week 2 (Defect Classification & Overkill Filtering PR).
- Final submission post Week 4 (Integrated Streamlit Dashboard, Lot Reports, and `pytest` suite).
- Weekly syncs and async Q&A through GitHub PRs and `SUBMISSION.md` feedback sections.
- Collaborative ownership across 4 mentees — lateral exploration and honest failure analysis are encouraged.

---

## What Is SiliconSight (and What Are We Actually Building)?

### The Idea

> Optical AOI flags candidate surface and packaging anomalies for engineering review; it does not replace electrical parametric, continuity, or burn-in testing.

1. **Golden-reference alignment + structural similarity:** Align inspected die images to a golden reference via ORB + RANSAC homography, normalize illumination with LAB-space CLAHE, and localize candidate regions from SSIM difference maps.
2. **Overkill filtering matters as much as recall:** Real OSAT lines suffer from false calls ("overkill") caused by glare, dust, and lighting drift—we benchmark classical CV vs. lightweight PyTorch classifiers to suppress overkill without dropping critical `broken_wire_bond` defects.
3. **Yield analytics & explainability close the loop:** Aggregate die-level findings into wafer-map spatial pattern recognition (`center_cluster`, `edge_ring`, `scratch`, `random`) with interpretable local XAI deltas (`structural_drop`, `luminance_delta`, `edge_density_delta`).

### The Project Pipeline

`Golden + Inspected Die → ORB + RANSAC Alignment → LAB CLAHE + SSIM Heatmap → Defect Classifier + Overkill Filter → Wafer-Map Yield + XAI → Streamlit Dashboard + Lot Report`

---

## Week-by-Week Curriculum & Curated Online Resources

### Week 0: Pre-Project Setup & Refreshers
- **Environment Setup:**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements-dev.txt
  pip install -e .
  python scripts/create_sample_data.py
  pytest -v
  ```
- **Refreshers:** [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html) · [OpenCV-Python Tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) · [Git Branching & PR Workflow](https://docs.github.com/en/get-started/using-git/about-git)

### Week 1: Foundations, Semiconductor AOI & Die Alignment
- [Resources](WEEK_1_FOUNDATIONS_AND_DATA/RESOURCES.md) · [Assignment](WEEK_1_FOUNDATIONS_AND_DATA/ASSIGNMENT.md) · [Submission](WEEK_1_FOUNDATIONS_AND_DATA/SUBMISSION.md)

### Week 2: Defect Classification & Overkill Filtering
- [Resources](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/RESOURCES.md) · [Assignment](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/ASSIGNMENT.md) · [Submission](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/SUBMISSION.md)

### Week 3: Wafer-Map Yield Analytics & Explainable AI
- [Resources](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/RESOURCES.md) · [Assignment](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/ASSIGNMENT.md) · [Submission](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/SUBMISSION.md)

### Week 4: Integrated Product & Final Release (4-Mentee Capstone)
- [Resources](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/RESOURCES.md) · [Assignment](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/ASSIGNMENT.md) · [Submission](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/SUBMISSION.md)

#### Team Ownership (4 Mentees)
- **Mentee 1 — Alignment & Image Preprocessing Lead:** ORB + RANSAC homography fallback handling, LAB CLAHE normalization, and SSIM heatmap generation.
- **Mentee 2 — Defect Classification & Overkill Lead:** Classical CV + PyTorch classifier integration, IoU evaluation, and overkill suppression without sacrificing `broken_wire_bond` recall.
- **Mentee 3 — Wafer-Map Yield & XAI Lead:** Spatial pattern classification, local XAI delta explanations, and uncertainty factor reporting.
- **Mentee 4 — Dashboard, Exports & Testing Lead:** Streamlit UI (`app.py`), JSON/HTML/PNG lot report exports with SHA-256 hashes, and end-to-end `pytest` integration tests.
