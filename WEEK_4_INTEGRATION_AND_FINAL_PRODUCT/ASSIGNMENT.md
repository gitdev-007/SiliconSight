# Week 4 Assignment — Full System Integration & Demo Release

Based on [RESOURCES.md](RESOURCES.md), complete the final collaborative integration:

### Tasks
1. **End-to-End Integration Verification:**
   Run `streamlit run app.py` and verify all 5 dashboard tabs (`Before & After AOI`, `Defects & XAI`, `Wafer-Map Yield`, `Inspection History`, `Export Reports`) across:
   - Bundled Demo Die
   - All 8 scenarios in Synthetic OSAT Benchmark
   - Custom uploaded die images
2. **Report Export Verification:**
   Download and inspect `siliconsight_report.json`, `siliconsight_report.html` (verify Print-to-PDF layout), and `siliconsight_annotated.png`.
3. **Full CI Regression Check:**
   Run `pytest -v` and `python scripts/run_inspection.py` from the repository root and confirm zero broken imports or missing assets.
4. **Final Team Demo:**
   Prepare a unified 7-minute walkthrough showing the Week 1 -> Week 4 architecture, measured benchmarks (zero fabricated numbers), and live app demo.

### Acceptance Criteria
- `pytest -v` passes 100%.
- `streamlit run app.py` launches cleanly on CPU with no external paid APIs.
