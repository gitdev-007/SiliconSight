# Week 2 Resources — Defect Classification & Overkill Reduction

Read and study these resources before starting [ASSIGNMENT.md](ASSIGNMENT.md):

1. **Semiconductor Die & Wire-Bond Defect Classification**
   - *Nakazawa & Kulkarni, "Wafer Map Defect Pattern Classification and Image Retrieval Using Convolutional Neural Network" (IEEE TSM, 2018):* https://ieeexplore.ieee.org/document/8304643
   - *Object Detection Fundamentals (Redmon et al., YOLO, CVPR 2016):* https://arxiv.org/abs/1506.02640
2. **False-Call ("Overkill") vs. Escape Trade-off in Manufacturing AOI**
   - Why suppressing false alarms must **never** silently drop critical defects (e.g., broken wire bonds).
   - *PyTorch Transfer Learning / Embedding Tutorial (for deep-feature upgrade):* https://pytorch.org/tutorials/beginner/transfer_learning_tutorial.html
3. **Evaluation Metrics**
   - *Precision, Recall, F1 & IoU (scikit-learn Metrics Guide):* https://scikit-learn.org/stable/modules/model_evaluation.html
4. **Codebase Modules to Inspect**
   - `common/siliconsight/defect_classifier.py`
   - `common/siliconsight/metrics.py`
   - `common/data/annotations/synthetic_annotations.csv`
