# Week 2 Learning Material: Component Detection & OCR

## 1. Baseline-First Detection Strategy
Before training a heavy deep-learning model, we build a transparent **CPU-compatible OpenCV baseline** (`common/racksight/detection.py`):
1. **Edge & Contour Localization:** Canny edges + morphological closing extract horizontal rack-unit modules (`width >= 200`, `aspect >= 3.2`).
2. **Visual Heuristics:** Mean intensity & standard deviation distinguish `empty_slot` from populated units; HSV color masks flag `unexpected_device` or high-saturation `cable` segments.
3. **Optional Deep Learning (YOLO):** When `ultralytics` and a locally trained/licensed `.pt` file are provided, `detect_rack_components(..., weights_path=...)` switches seamlessly to YOLO.

## 2. Equipment & Rack Label OCR
In data centres, equipment IDs (`SWITCH-01`, `SERVER-02`, `PATCH-01`, `PDU-01`) are printed on small front-bezel labels.
- **CPU Template Baseline:** `common/racksight/ocr.py` crops the left-hand label zone of each detected module and runs normalized cross-correlation (`cv2.TM_CCOEFF_NORMED`) against candidate templates.
- **External OCR (Optional):** `pytesseract` or `easyocr` can be enabled with `prefer_external_ocr=True` when installed locally.

## 3. Evaluating Detection & OCR
- **IoU (Intersection over Union):** Area of overlap divided by area of union. A prediction is a True Positive (TP) if `IoU >= threshold` (e.g., `0.3` or `0.5`).
- **Character Error Rate (CER):** Edit distance divided by ground-truth string length.
- **Exact-Field Accuracy:** Fraction of labels matched character-for-character.
