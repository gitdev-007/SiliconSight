# Student Guide & 8 Individual Research Tracks

Welcome to **RACKSIGHT (WiDS 6.0)**! Each student independently completes the 4-week guided curriculum (`WEEK_1` → `WEEK_4`) while specializing in **one** of the 8 research tracks below.

> **Core Rule:** Never claim that a visual difference proves electrical continuity, cable pinout, network link status, or internal hardware health.

---

## Student 1 — Server Rack Component Detection
- **Research Question:** *How accurately can a CPU-friendly baseline vs. a fine-tuned detector localize servers, switches, patch panels, and PDUs in rack images?*
- **Resources:** `common/racksight/detection.py`, `WEEK_2_COMPONENT_DETECTION_AND_OCR/`, Redmon et al. (YOLO), Ren et al. (Faster R-CNN).
- **Objectives:** Improve contour/aspect-ratio heuristics or fine-tune a small detector on a properly licensed dataset.
- **Weekly Tasks:** W1: Baseline SSIM & data manifest -> W2: Run `evaluate_week2.py` -> W3: Implement improved detector -> W4: Compare baseline vs. improved in Week 4 app.
- **Experiments:** Vary IoU thresholds (`0.3`, `0.5`), test `pair_06_camera_shift.png` and `pair_07_extra_device.png`.
- **Metrics:** Precision, Recall, F1, mAP@0.5, inference latency (ms).
- **Deliverables:** Detector module/notebook, annotated predictions, baseline-vs-improved metric table.

## Student 2 — Cable Detection & Visible Routing Analysis
- **Research Question:** *Can visible patch-cable segments and routing shifts be reliably segmented without falsely claiming electrical connectivity?*
- **Resources:** `detect_cables_cv()` in `common/racksight/detection.py`, HSV color segmentation docs.
- **Objectives:** Improve cable-path segmentation under varying cable colors and lighting, and quantify routing shift between reference and inspection images.
- **Weekly Tasks:** W1: Inspect cable shifts in demo -> W2: Evaluate cable bounding boxes -> W3: Add skeletonization/overlap routing diff -> W4: Integrate routing alerts with explicit unknown-continuity disclaimer.
- **Experiments:** Test `pair_03_moved_cable.png` vs. `pair_05_lighting_shift.png`.
- **Metrics:** Cable Precision, Recall, IoU, False Positive Rate on normal racks.
- **Deliverables:** Cable segmentation script, routing-shift comparison, limitation statement.

## Student 3 — OCR-Based Equipment Identification
- **Research Question:** *How reliably can rack and server asset labels be extracted under blur, lighting shifts, and varying font scales?*
- **Resources:** `common/racksight/ocr.py`, Tesseract OCR paper (Smith 2007), Baek et al. (2019).
- **Objectives:** Compare the built-in CV template baseline against Tesseract/EasyOCR and preprocessing (CLAHE, sharpening, binarization).
- **Weekly Tasks:** W1: Inspect label crops -> W2: Run `evaluate_week2.py` OCR metrics -> W3: Add preprocessing ablation -> W4: Display OCR confidence in Week 4 dashboard.
- **Experiments:** Evaluate on `pair_04_swapped_label.png`, `pair_05_lighting_shift.png`, and `pair_08_blur_normal.png`.
- **Metrics:** Character Error Rate (CER), Exact-Field Accuracy, OCR latency (ms).
- **Deliverables:** OCR ablation script, CER comparison table, failure-case gallery.

## Student 4 — Image Alignment & Visual Difference Detection
- **Research Question:** *How do camera translation, rotation, and brightness shifts affect ORB+Homography alignment and SSIM false-positive rates?*
- **Resources:** `common/racksight/inspection.py`, Rublee et al. (ORB 2011), Evangelidis & Psarakis (ECC 2008).
- **Objectives:** Benchmark `no_align` vs. `ORB+Homography` vs. an ECC (`cv2.findTransformECC`) extension.
- **Weekly Tasks:** W1: Run `week1_baseline.py` -> W2: Sweep `difference_threshold` & `min_region_area` -> W3: Implement ECC alignment comparison -> W4: Report alignment fallback rate.
- **Experiments:** Test `pair_06_camera_shift.png` and synthetic rotations (`1°`, `3°`, `5°`).
- **Metrics:** Post-alignment SSIM, Alignment Success Rate, False Positive Rate (FPR).
- **Deliverables:** Alignment benchmark script, threshold sensitivity curves, failure cases.

## Student 5 — Deep-Learning-Based Anomaly Detection
- **Research Question:** *Can a learned patch-feature or reconstruction anomaly model outperform raw SSIM on subtle or unseen rack changes?*
- **Resources:** `common/racksight/anomaly.py`, Roth et al. (PatchCore 2022), Bergmann et al. (MVTec AD 2019).
- **Objectives:** Implement a lightweight CPU-compatible feature-distance anomaly scorer (e.g., pretrained MobileNet/ResNet patch embeddings or autoencoder on normal racks) and compare against SSIM.
- **Weekly Tasks:** W1: Baseline SSIM -> W2: Prepare normal-only train split -> W3: Build & evaluate anomaly scorer -> W4: Integrate score into Week 4 pipeline.
- **Experiments:** Compare image-level anomaly score separation between normal (`pair_01`, `pair_05`, `pair_08`) and defective (`pair_02`, `pair_03`, `pair_07`).
- **Metrics:** Image-level AUROC / F1, False Positive Rate, latency (ms).
- **Deliverables:** Anomaly model notebook/script, SSIM-vs-DL comparison table.

## Student 6 — Reference Configuration Verification
- **Research Question:** *How effectively can visual detections and OCR outputs be reconciled against a structured DCIM/rack manifest?*
- **Resources:** `common/racksight/config_verifier.py`, `common/config/rack_manifest.example.json`.
- **Objectives:** Extend manifest matching to handle slot/U-position ordering, fuzzy label matching, and severity rules for missing vs. unexpected assets.
- **Weekly Tasks:** W1: Study `rack_manifest.example.json` -> W2: Map OCR labels to slots -> W3: Run `week3_anomaly_and_config.py` -> W4: Enhance Config Verification tab.
- **Experiments:** Test `pair_02_missing_server.png`, `pair_04_swapped_label.png`, and `pair_07_extra_device.png`.
- **Metrics:** Asset-level Precision, Recall, Manifest Compliance Accuracy.
- **Deliverables:** Extended verifier module, custom manifest test cases, report.

## Student 7 — Explainable AI (XAI) & Model Robustness
- **Research Question:** *How do controlled perturbations (blur, brightness, compression, occlusion) degrade inspection confidence, and do local XAI deltas accurately warn operators?*
- **Resources:** `common/racksight/explainability.py`, Selvaraju et al. (Grad-CAM 2017).
- **Objectives:** Build a perturbation stress-test suite and evaluate whether `luminance_delta`, `edge_density_delta`, and `uncertainty_factors` distinguish harmless noise from real changes.
- **Weekly Tasks:** W1: Log 5 harmless variations -> W2: Build perturbation generator -> W3: Evaluate XAI explanations -> W4: Present robustness curves.
- **Experiments:** Sweep Gaussian blur (`3`, `5`, `7`), JPEG quality (`90`, `50`, `20`), and brightness (`±15`, `±30`).
- **Metrics:** Degradation curves (SSIM, F1, FPR vs. perturbation severity).
- **Deliverables:** Robustness benchmark script, XAI case studies, uncertainty audit.

## Student 8 — Inspection Report Generation & Evaluation
- **Research Question:** *What report structure, visual evidence, and evaluation harness best support fast, accurate human operator triage without overclaiming?*
- **Resources:** `common/racksight/reporting.py`, `common/racksight/metrics.py`, `scripts/evaluate_all.py`.
- **Objectives:** Standardize JSON + HTML/PDF-ready evidence reports (SHA-256 hashes, timings, XAI summaries, unknown-state checklists) and build an automated multi-pair evaluation runner.
- **Weekly Tasks:** W1: Inspect baseline JSON -> W2: Run `evaluate_week2.py` -> W3: Design HTML/PDF report layout -> W4: Finalize Week 4 Export tab & benchmark runner.
- **Experiments:** Validate report schema completeness, export latency, and zero-fabrication compliance across all 8 synthetic pairs.
- **Metrics:** Schema completeness (%), end-to-end pipeline latency (ms), test coverage.
- **Deliverables:** Reporting module, `evaluate_all.py` benchmark summary, operator triage guide.
