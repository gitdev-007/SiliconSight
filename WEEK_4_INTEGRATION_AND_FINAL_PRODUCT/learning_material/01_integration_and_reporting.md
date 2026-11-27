# Week 4 Learning Material: Integration & Enterprise Reporting

## 1. End-to-End Architecture
`week4_pipeline.py` connects all stages into a single deterministic call:
1. Optional CLAHE illumination normalization (`normalize_illumination_clahe`)
2. ORB alignment + SSIM visual difference (`inspect_pair`)
3. Component & visible cable detection (`detect_rack_components`)
4. Equipment label OCR (`extract_rack_labels`)
5. Anomaly scoring & severity classification (`analyze_anomalies`)
6. Reference manifest verification (`verify_configuration`)
7. XAI region explanations (`generate_explanations`)
8. JSON & self-contained HTML report serialization (`build_enterprise_report`, `report_html_bytes`)

## 2. Why Epistemic Honesty Matters in Enterprise UIs
Enterprise operators need to trust what the tool reports. Displaying fabricated accuracy numbers or claiming a cable is "electrically disconnected" from a photo creates dangerous false confidence. Every RACKSIGHT screen and exported report separates **observed visual evidence** from **unverified physical/network states**.
