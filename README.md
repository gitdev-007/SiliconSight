# SiliconSight — AI-Driven Semiconductor Packaging (OSAT) Defect Inspection & Yield Analytics

**WiDS 6.0 | 4-Week Guided Research Project | Computer Vision & Deep Learning**

SiliconSight is a CPU-friendly, modular research platform for **Semiconductor Packaging (OSAT) Automated Optical Inspection (AOI)** and **Wafer-Map Yield Analytics**. It aligns golden-reference vs. inspected die images, classifies packaging defects (broken wire bonds, surface scratches, solder bridges, edge chipping), filters harmless **AOI overkill (false calls)**, analyzes wafer-map spatial yield patterns, and exports explainable JSON and HTML/PDF-ready lot reports.

> **Epistemic Boundary:** Optical AOI flags candidate surface/packaging anomalies for engineering review. It does **not** replace electrical parametric, continuity, or burn-in testing.

---

## 4-Week Guided Roadmap

| Week | Folder | Focus | Key Deliverable |
|---|---|---|---|
| **Week 1** | [WEEK_1_FOUNDATIONS_AND_DATA](WEEK_1_FOUNDATIONS_AND_DATA/README.md) | OSAT AOI foundations, ORB die alignment, SSIM, synthetic dataset | Golden-die baseline inspection script |
| **Week 2** | [WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION](WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/README.md) | Packaging defect classification & AOI overkill filtering | Classifier & 8-pair benchmark evaluator |
| **Week 3** | [WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY](WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/README.md) | Wafer-map spatial yield patterns & XAI local feature deltas | Yield & XAI analytics engine |
| **Week 4** | [WEEK_4_INTEGRATION_AND_FINAL_PRODUCT](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/README.md) | Enterprise Streamlit dashboard + JSON/HTML report export | End-to-end SiliconSight prototype |

See [docs/STUDENT_GUIDE.md](docs/STUDENT_GUIDE.md) for the **8 individual student research tracks** and [docs/MENTOR_GUIDE.md](docs/MENTOR_GUIDE.md) for mentorship checkpoints.

---

## Quick Start (Student Laptop — CPU Only)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .
python scripts/create_sample_data.py
streamlit run app.py
```

## Execution Commands
- **Week 1:** `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py`
- **Week 2:** `python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/week2_defect_classifier.py` and `python WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/evaluate_week2.py`
- **Week 3:** `python WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/src/week3_yield_and_xai.py`
- **Week 4 App:** `streamlit run app.py`
- **Run All Tests:** `pytest -v`
