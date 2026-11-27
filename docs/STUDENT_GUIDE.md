# Collaborative Team Guide (6–8 Mentees)

SiliconSight is a **4-week collaborative build**. All mentees review the weekly resources together, collaborate via Git branches and Pull Requests, and own specific modules that merge into one shared Week 4 application:

| Module Owner(s) | Core Responsibility | Primary Files |
|---|---|---|
| **Alignment & Preprocessing** | Golden-die ORB/ECC alignment, CLAHE normalization, SSIM sensitivity | `common/siliconsight/inspection.py`, `common/utilities/image_io.py` |
| **Defect Classification & Overkill** | Packaging defect taxonomy, false-call filtering, optional PyTorch classifier | `common/siliconsight/defect_classifier.py` |
| **Dataset & Benchmarking** | Synthetic dataset generation, IoU/Precision/Recall/F1/Latency evaluation | `common/utilities/synthetic_wafer_generator.py`, `common/siliconsight/metrics.py` |
| **Wafer-Map Yield Analytics** | Spatial pattern recognition (`center_cluster`, `edge_ring`, `scratch`), WM-811K support | `common/siliconsight/wafer_analytics.py` |
| **Explainable AI (XAI)** | Local feature deltas (`structural_drop`, `luminance_delta`, `edge_density_delta`) & uncertainty | `common/siliconsight/explainability.py` |
| **App, Reporting & CI** | Enterprise Streamlit UI, JSON/HTML lot reports, pytest & GitHub Actions | `WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/final_application/app.py`, `common/siliconsight/reporting.py` |
