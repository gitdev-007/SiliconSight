# RACKSIGHT — AI-Powered Data Centre Infrastructure Inspection

**WiDS 6.0 | 4-Week Guided Research Project | Computer Vision, OCR, Anomaly Detection & Explainable AI**

RACKSIGHT is a CPU-friendly, modular research platform for reference-versus-inspection visual analysis of data-centre server racks. It aligns rack photographs, computes Structural Similarity (SSIM) difference maps, detects visible rack components and cables, extracts equipment labels via OCR, scores anomalies, verifies configurations against a rack manifest, and exports explainable JSON and HTML/PDF-ready inspection reports.

> **Epistemic Scope & Safety Notice:** RACKSIGHT analyses **visible image evidence only**. It does **not** prove electrical continuity, cable pinout, network link status, temperature, or internal hardware health. Always report unverified physical/network states as `unknown`.

---

## Architecture

```text
Reference Image + Inspection Image + Rack Manifest (JSON)
   │
   ▼
[Week 1] Preprocessing & ORB Homography Alignment + SSIM Difference Map
   │
   ▼
[Week 2] Rack Component & Cable Detection + Equipment Label OCR
   │
   ▼
[Week 3] Anomaly Scoring + Manifest Configuration Verification + XAI Deltas
   │
   ▼
[Week 4] Enterprise Streamlit Dashboard + JSON / HTML (Print-to-PDF) Reports
```

---

## 4-Week Guided Roadmap

| Week | Folder | Focus | Key Deliverable |
|---|---|---|---|
| **Week 1** | [WEEK_1_FOUNDATIONS_AND_DATA](WEEK_1_FOUNDATIONS_AND_DATA/README.md) | CV foundations, ORB alignment, SSIM, synthetic dataset | Operational baseline inspection script |
| **Week 2** | [WEEK_2_COMPONENT_DETECTION_AND_OCR](WEEK_2_COMPONENT_DETECTION_AND_OCR/README.md) | Component & cable detection, OCR, Precision/Recall/mAP/CER | Detection + OCR pipeline & evaluation |
| **Week 3** | [WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION](WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/README.md) | Anomaly scoring, manifest verification, XAI explanations | Anomaly & config verification engine |
| **Week 4** | [WEEK_4_INTEGRATION_AND_FINAL_PRODUCT](WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/README.md) | Enterprise Streamlit app, history, JSON/HTML export | End-to-end RACKSIGHT prototype |

For the **8 individual student research tracks**, see [docs/STUDENT_GUIDE.md](docs/STUDENT_GUIDE.md). For mentorship cadence and rubrics, see [docs/MENTOR_GUIDE.md](docs/MENTOR_GUIDE.md).

---

## Quick Start (Student Laptop — CPU Only)

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .
python scripts/create_sample_data.py
streamlit run app.py
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .
python scripts/create_sample_data.py
streamlit run app.py
```

---

## Execution Commands

- **Week 1 Baseline:** `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py`
- **Week 2 Detection & OCR:** `python WEEK_2_COMPONENT_DETECTION_AND_OCR/src/week2_detection_ocr.py`
- **Week 2 Evaluation:** `python WEEK_2_COMPONENT_DETECTION_AND_OCR/src/evaluate_week2.py`
- **Week 3 Anomaly & Config:** `python WEEK_3_ANOMALY_DETECTION_AND_CONFIGURATION/src/week3_anomaly_and_config.py`
- **Week 4 Enterprise App:** `streamlit run app.py`
- **Run All Tests:** `pytest`

---

## Technologies Used
Python 3.10+, OpenCV, NumPy, Pandas, Matplotlib, scikit-image, scikit-learn, Pillow, Streamlit, pytest (optional: PyTorch, Ultralytics YOLO, Tesseract/EasyOCR).

## Known Limitations
- Synthetic sample images are for teaching and pipeline validation only; they do not represent real data-centre failures.
- Visual differences can arise from harmless lighting, glare, or camera-shift changes.
- Electrical continuity and network connectivity cannot be inferred from photographs.

## License & Contributing
MIT License for original source code ([LICENSE](LICENSE)). See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/DATA_COLLECTION.md](docs/DATA_COLLECTION.md) before adding datasets or PRs.
