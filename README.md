# SiliconSight — AI-Driven Semiconductor Packaging Defect Inspection & Yield Analytics

> **Project Notion Site:** https://protective-shaker-ed7.notion.site/SiliconSight-AI-Driven-Semiconductor-Packaging-Defect-Inspection-Yield-Analytics-4348b66c80478161baa7da0e3d5b6a2d

# Mentee Handbook

### Mentor Information

| Field | Details |
| --- | --- |
| Name | Dev Tinker |
| Contact | 8946956006 |
| Mail | [25b1205@iitb.ac.in](mailto:25b1205@iitb.ac.in) |
| Github | https://github.com/gitdev-007/SiliconSight |

## Logistics

- **Kickoff & Environment Setup:** Initial meet to align on scope, OSAT AOI domain fundamentals, local Python setup, and Git branching (`week-X/<your-name>`).
- **Weekly Cadence:** 4 structured weeks with 4 mentees collaborating across shared modules while owning individual measurable deliverables.
- **Mid-Review Submission (Post Week 2):** Pull Request with Classical CV baseline vs. PyTorch defect classifier and overkill-reduction benchmarks.
- **Final Integration & Demo (Post Week 4):** End-to-end Streamlit application (`app.py`), lot-level JSON/HTML/PNG exports, and 100% `pytest` pass rate.
- **Feedback Loop:** Every week includes a structured `SUBMISSION.md` with observed tables, failure-case analysis, and questions for mentor review.

---

## What Is SiliconSight (and What Are We Actually Building)?

### The Idea

> Optical AOI flags candidate surface and packaging anomalies for engineering review; it does not replace electrical parametric, continuity, or burn-in testing.

1. **Golden-reference alignment + structural similarity (SSIM):** In Outsourced Semiconductor Assembly and Test (OSAT) lines, dies under inspection exhibit slight translation, rotation, and microscope illumination drift. We align each inspected die to a golden reference via **ORB + RANSAC homography** (with deterministic fallback), normalize brightness in **LAB color space using CLAHE**, and compute local **SSIM difference heatmaps** to isolate candidate defect regions.
2. **Overkill filtering matters as much as defect recall:** Naive pixel-difference pipelines trigger massive false alarms ("overkill") from harmless dust, specular glare, or lighting shifts—wasting operator review time. We classify candidate regions into 4 critical packaging defects (`broken_wire_bond`, `die_surface_scratch`, `solder_bridge`, `die_edge_chipping`) vs. `harmless_overkill`, benchmarking a classical CV baseline against a lightweight CPU-friendly PyTorch classifier without sacrificing `broken_wire_bond` recall.
3. **Wafer-map yield analytics & explainability close the loop:** Die-level inspections only tell part of the story. We aggregate die pass/fail outcomes across full wafers (`passing_dies / total_valid_dies`), classify spatial failure signatures (`center_cluster`, `edge_ring`, `scratch`, `random`) linked to upstream process faults (thermal/etch non-uniformity, CMP clamping, robot handling), and attach interpretable XAI evidence (`structural_drop`, `luminance_delta`, `edge_density_delta`, and `uncertainty_factors`) to every flagged region.

### The Project Pipeline

`Golden + Inspected Die → ORB + RANSAC Alignment → LAB CLAHE + SSIM Heatmap → Defect Classifier + Overkill Filter → Wafer-Map Yield + XAI → Streamlit Dashboard + Lot Report`

---

## Week-by-Week Curriculum & Curated Online Resources

### Week 0: Pre-Project Setup & Refreshers
- **Environment Setup:**
  ```powershell
  git clone https://github.com/gitdev-007/SiliconSight.git
  cd SiliconSight
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements-dev.txt
  python -c "import cv2, skimage, streamlit, pytest; print('Setup OK!')"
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
- **Mentee 1 — Alignment & Image Preprocessing Lead:** ORB + RANSAC homography fallback handling, LAB CLAHE normalization, and SSIM difference heatmap generation.
- **Mentee 2 — Defect Classification & Overkill Lead:** Classical CV + PyTorch classifier integration, IoU evaluation, and overkill suppression without sacrificing `broken_wire_bond` recall.
- **Mentee 3 — Wafer-Map Yield & XAI Lead:** Spatial pattern classification, local XAI delta explanations, and uncertainty factor reporting.
- **Mentee 4 — Dashboard, Exports & Testing Lead:** Streamlit UI (`app.py`), JSON/HTML/PNG lot report exports with SHA-256 hashes, and end-to-end `pytest` integration tests.
