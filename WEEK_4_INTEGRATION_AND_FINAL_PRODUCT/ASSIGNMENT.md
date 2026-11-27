# Week 4 Assignment — Integrated Product & Final Release

Combine your team's Week 1–3 modules into one working end-to-end **SiliconSight** application:

### Tasks
1. **Create Your Branch:** `git checkout -b week-4/final-integration`
2. **Build the Streamlit Dashboard:**
   - Support uploading golden reference & inspected die images (plus demo mode).
   - Wire together alignment, SSIM heatmap, defect classification, overkill filtering, wafer-map yield visualization, XAI explanations, and inspection history.
   - Add one-click export for structured JSON reports, HTML/printable-PDF lot reports, and annotated die PNGs.
3. **Write Automated Unit & Integration Tests:**
   - Add `pytest` tests verifying end-to-end pipeline behavior, edge cases (empty/invalid images), and report exports.
4. **Submit Final Release + Retrospective:**
   - Fill out [SUBMISSION.md](SUBMISSION.md) with observed system metrics and team feedback, and open the final PR for mentor evaluation.
