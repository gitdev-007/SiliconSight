# SiliconSight — AI-Driven Semiconductor Packaging (OSAT) Defect Inspection & Yield Analytics

**WiDS 6.0 | 4-Week Collaborative Project | Computer Vision & Deep Learning**

SiliconSight is an open-source, CPU-friendly **Semiconductor Packaging (OSAT) Automated Optical Inspection (AOI)** and **Wafer-Map Yield Analytics** platform built collaboratively over 4 weeks. It aligns golden-reference vs. inspected die images, classifies packaging defects (broken wire bonds, die surface scratches, solder bridging, edge chipping), filters harmless **AOI overkill (false calls)**, analyzes wafer-map spatial yield patterns, and exports explainable JSON and HTML/PDF-ready lot reports.

> **Epistemic Boundary:** Optical AOI flags candidate surface/packaging anomalies for engineering review. It does **not** replace electrical parametric, continuity, or burn-in testing.

---

## Mentor–Mentee Workflow (Assign → Submit Feedback → Grade)

1. **Resources & Assignment:** Each week contains `RESOURCES.md` (to study) and `ASSIGNMENT.md` (tasks to build).
2. **Mentee Submission & Feedback:** Mentees work on a branch (`week-X/<name>`), fill out `WEEK_X_.../SUBMISSION.md`, and open a Pull Request.
3. **Mentor Automated Grading:** Run `python scripts/grade_submission.py --week <1|2|3|4> --check-filled` (or `--all` for full integration) to test code, run unit tests, and validate submissions.

| Week | Folder | Resources, Assignment & Submission |
|---|---|---|
| **Week 1** | `WEEK_1_FOUNDATIONS_AND_DATA/` | [Resources](WEEK_1_FOUNDATIONS_AND_DATA/RESOURCES.md) · [Assignment](WEEK_1_FOUNDATIONS_AND_DATA/ASSIGNMENT.md) · [Submission](WEEK_1_FOUNDATIONS_AND_DATA/SUBMISSION.md) |
| **Week 2** | `WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/` | [Resources](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/RESOURCES.md) · [Assignment](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/ASSIGNMENT.md) · [Submission](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/SUBMISSION.md) |
| **Week 3** | `WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/` | [Resources](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/RESOURCES.md) · [Assignment](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/ASSIGNMENT.md) · [Submission](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/SUBMISSION.md) |
| **Week 4** | `WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/` | [Resources](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/RESOURCES.md) · [Assignment](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/ASSIGNMENT.md) · [Submission](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/SUBMISSION.md) |

See [docs/MENTOR_GUIDE.md](docs/MENTOR_GUIDE.md) and [docs/STUDENT_GUIDE.md](docs/STUDENT_GUIDE.md).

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

## Mentor Grading & Test Commands
- **Grade All Weeks:** `python scripts/grade_submission.py --all`
- **Grade a Mentee PR (checks `SUBMISSION.md` is filled):** `python scripts/grade_submission.py --week 1 --check-filled`
- **Run Full Test Suite:** `pytest -v`
