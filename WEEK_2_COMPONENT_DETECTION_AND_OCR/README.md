# Week 2 — Server Component Detection & OCR

**Time Allocation:** 6–8 hours | **Format:** Guided Independent Study

---

## 1. Week Objectives
- Detect visible server-rack components (`rack_frame`, `server`, `switch`, `patch_panel`, `pdu`, `empty_slot`) and visible cable segments.
- Extract equipment and rack labels using OCR.
- Understand bounding boxes, Intersection over Union (IoU), Precision, Recall, F1, and mAP.
- Produce structured JSON detection + OCR outputs without downloading unverified weights or datasets.

## 2. Topics to Learn
1. Object detection fundamentals (localization + classification).
2. Convolutional Neural Networks (CNNs) and YOLO architecture overview.
3. Bounding box coordinates `(x, y, width, height)` and IoU matching.
4. Image labelling and annotation formats (CSV / YOLO TXT).
5. Optical Character Recognition (OCR): preprocessing, text localization, and lexicon matching.
6. Quantitative evaluation: Precision, Recall, F1, mAP, Character Error Rate (CER), and latency.

## 3. Prerequisites
- Completion of Week 1 (`week1_baseline.py` and dataset manifest).
- Core Python packages installed (`opencv-python-headless`, `Pillow`, `numpy`, `pandas`).
- Optional (for fine-tuning/external OCR): `ultralytics` (`pip install -e .[dl]`) or `pytesseract` (`pip install -e .[ocr]`).

## 4. Detailed Day-by-Day Schedule (6–8 Hours Total)

| Day | Duration | Activity |
|---|---|---|
| **Day 1** | 1.5 h | Read [learning_material/01_object_detection_and_ocr.md](learning_material/01_object_detection_and_ocr.md) and [research_papers/README.md](research_papers/README.md). |
| **Day 2** | 1.5 h | Work through [notebooks/week2_detection_and_ocr.ipynb](notebooks/week2_detection_and_ocr.ipynb). |
| **Day 3** | 1.5 h | Run `src/week2_detection_ocr.py` and `src/evaluate_week2.py`; inspect JSON and bounding-box overlays. |
| **Day 4** | 1.5 h | Complete `exercises/exercises_week2.py` and inspect `common/data/annotations/synthetic_annotations.csv`. |
| **Day 5** | 1.0–2.0 h | Complete `assignments/ASSIGNMENT_WEEK_2.md`, run `pytest WEEK_2_COMPONENT_DETECTION_AND_OCR/tests`, and fill `deliverables/WEEK_2_REPORT_TEMPLATE.md`. |

## 5. Recommended Resources
- Ultralytics YOLO Docs (optional DL extension): https://docs.ultralytics.com/
- Tesseract OCR Docs: https://github.com/tesseract-ocr/tesseract
- Open Images Dataset (verify per-image license before use): https://storage.googleapis.com/openimages/web/index.html

## 6. Research Paper References
See [research_papers/README.md](research_papers/README.md).

## 7. Step-by-Step Implementation Instructions
1. Run detection + OCR on the reference or inspection rack image:
   `python WEEK_2_COMPONENT_DETECTION_AND_OCR/src/week2_detection_ocr.py --image common/data/sample/reference_rack.png --out-dir outputs/week2`
2. Evaluate against the synthetic ground-truth annotations:
   `python WEEK_2_COMPONENT_DETECTION_AND_OCR/src/evaluate_week2.py`
3. Review `outputs/week2/week2_detections.json` and `outputs/week2/week2_annotated.png`.

## 8. Code Execution Commands
```bash
python WEEK_2_COMPONENT_DETECTION_AND_OCR/src/week2_detection_ocr.py --image common/data/sample/reference_rack.png --out-dir outputs/week2
python WEEK_2_COMPONENT_DETECTION_AND_OCR/src/evaluate_week2.py
python WEEK_2_COMPONENT_DETECTION_AND_OCR/exercises/exercises_week2.py
pytest WEEK_2_COMPONENT_DETECTION_AND_OCR/tests
```

## 9. Practical Assignments
See [assignments/ASSIGNMENT_WEEK_2.md](assignments/ASSIGNMENT_WEEK_2.md).

## 10. Expected Outputs
- `outputs/week2/week2_detections.json`: Detected components, cables, and OCR labels with bounding boxes and confidence scores.
- `outputs/week2/week2_annotated.png`: Color-coded bounding boxes drawn on the rack image.
- Console evaluation table showing Precision, Recall, F1, OCR Exact-Field Accuracy, and inference latency (ms).

## 11. Common Errors and Solutions
- **OCR returns empty string on dark labels**: Ensure contrast normalization is applied and verify font size matches template range.
- **YOLO weights not found**: The pipeline defaults to the CPU OpenCV baseline unless `--weights <path>` points to a valid local `.pt` file.

## 12. Weekly Evaluation Rubric (100 Points)
- Component & cable detection pipeline execution: 30 pts
- OCR label extraction & error analysis: 25 pts
- Quantitative evaluation (Precision/Recall/F1/CER/Latency): 25 pts
- Dataset licensing documentation & unit tests: 20 pts

## 13. Final Submission Checklist & Mentor Review
- [ ] `week2_detection_ocr.py` and `evaluate_week2.py` run cleanly on CPU.
- [ ] All dataset/weight sources and licenses documented.
- [ ] `pytest WEEK_2_COMPONENT_DETECTION_AND_OCR/tests` passes.
- [ ] **Mentor Check:** Student distinguishes visible cable detection from electrical continuity verification.
