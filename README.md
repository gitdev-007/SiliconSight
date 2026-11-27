# SiliconSight — AI-Driven Semiconductor Packaging (OSAT) Defect Inspection & Yield Analytics

**WiDS 6.0 | 4-Week Collaborative Project | Computer Vision & Deep Learning**

SiliconSight is an open-source, CPU-friendly **Semiconductor Packaging (OSAT) Automated Optical Inspection (AOI)** and **Wafer-Map Yield Analytics** platform built collaboratively over 4 weeks. It aligns golden-reference vs. inspected die images, classifies packaging defects (broken wire bonds, die surface scratches, solder bridging, edge chipping), filters harmless **AOI overkill (false calls)**, analyzes wafer-map spatial yield patterns, and exports explainable JSON and HTML/PDF-ready lot reports.

> **Epistemic Boundary:** Optical AOI flags candidate surface/packaging anomalies for engineering review. It does **not** replace electrical parametric, continuity, or burn-in testing.

---

## 4-Week Collaborative Structure

Each week contains curated **Resources** (`RESOURCES.md`), a concrete **Assignment** (`ASSIGNMENT.md`), and runnable code/tests that build directly into the Week 4 final application:

| Week | Folder | Milestone | Resources & Assignment |
|---|---|---|---|
| **Week 1** | `WEEK_1_FOUNDATIONS_AND_DATA/` | Golden-die ORB alignment, CLAHE & SSIM baseline | [Resources](WEEK_1_FOUNDATIONS_AND_DATA/RESOURCES.md) · [Assignment](WEEK_1_FOUNDATIONS_AND_DATA/ASSIGNMENT.md) |
| **Week 2** | `WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/` | Defect classification & AOI overkill filtering | [Resources](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/RESOURCES.md) · [Assignment](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/ASSIGNMENT.md) |
| **Week 3** | `WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/` | Wafer-map spatial yield & XAI local evidence | [Resources](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/RESOURCES.md) · [Assignment](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/ASSIGNMENT.md) |
| **Week 4** | `WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/` | Integrated Streamlit product & JSON/HTML export | [Resources](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/RESOURCES.md) · [Assignment](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/ASSIGNMENT.md) |

See [docs/STUDENT_GUIDE.md](docs/STUDENT_GUIDE.md) for collaborative module ownership and [docs/MENTOR_GUIDE.md](docs/MENTOR_GUIDE.md) for weekly checkpoints.

---

## Quick Start (CPU-Compatible)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .
python scripts/create_sample_data.py
streamlit run app.py
```

## Run Weekly Milestones & Tests
- **Week 1:** `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py`
- **Week 2:** `python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/week2_defect_classifier.py` and `python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/evaluate_week2.py`
- **Week 3:** `python WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/src/week3_yield_and_xai.py`
- **Week 4 App:** `streamlit run app.py`
- **Full Test Suite:** `pytest -v`
