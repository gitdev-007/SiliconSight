# Evaluation Guide

All metrics in `common/siliconsight/metrics.py` must be measured on held-out pairs without test-set leakage:
- **Precision, Recall, F1 (IoU-matched)**
- **Overkill Reduction Ratio** (harmless false calls filtered)
- **Wafer Yield % & Spatial Pattern Accuracy**
- **Pipeline Latency (ms)**
