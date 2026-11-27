# Week 4 — Integration & Final Enterprise Product

**Time Allocation:** 6–8 hours | **Format:** Guided Independent Study

---

## 1. Week Objectives
- Integrate Week 1 (alignment & SSIM), Week 2 (component detection & OCR), and Week 3 (anomaly scoring, manifest verification & XAI) into one cohesive application.
- Deliver a polished Streamlit enterprise dashboard (`final_application/app.py`) with dark navy & violet styling.
- Support JSON and HTML/printable-PDF report export, before-and-after visualization, and session inspection history.
- Finalize individual student research reports and 5–7 minute demonstrations.

## 2. Topics to Learn
1. End-to-end ML/CV pipeline orchestration (`src/week4_pipeline.py`).
2. Interactive Streamlit UI architecture, session state, and multi-tab layouts.
3. Structured evidence reporting (JSON + self-contained HTML/PDF-ready reports).
4. Reproducibility, latency profiling, and honest limitation communication.

## 3. Prerequisites
- Completion of Weeks 1–3.
- `streamlit>=1.36` installed in the active virtual environment.

## 4. Detailed Day-by-Day Schedule (6–8 Hours Total)

| Day | Duration | Activity |
|---|---|---|
| **Day 1** | 1.5 h | Read [learning_material/01_integration_and_reporting.md](learning_material/01_integration_and_reporting.md) and review `src/week4_pipeline.py`. |
| **Day 2** | 1.5 h | Launch `streamlit run WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/final_application/app.py` and test all 6 tabs. |
| **Day 3** | 1.5 h | Complete [notebooks/week4_end_to_end_demo.ipynb](notebooks/week4_end_to_end_demo.ipynb) and `exercises/exercises_week4.py`. |
| **Day 4** | 1.5 h | Complete `assignments/ASSIGNMENT_WEEK_4.md` and export sample JSON + HTML reports. |
| **Day 5** | 1.0–2.0 h | Run full test suite (`pytest`), finalize `deliverables/FINAL_PROJECT_REPORT_TEMPLATE.md`, and prepare 5–7 min demo. |

## 5. Recommended Resources
- Streamlit Documentation: https://docs.streamlit.io/
- pytest Documentation: https://docs.pytest.org/

## 6. Research Paper References
Review the consolidated references in [../../docs/RESEARCH_RESOURCES.md](../../docs/RESEARCH_RESOURCES.md).

## 7. Step-by-Step Implementation Instructions
1. Launch the Streamlit application from the repository root:
   `streamlit run app.py`
2. Test **Bundled Demo Pair**, **Synthetic Benchmark Pair**, and **Upload Custom Images**.
3. Export both JSON and HTML reports and inspect them.

## 8. Code Execution Commands
```bash
streamlit run app.py
python WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/exercises/exercises_week4.py
pytest
```

## 9. Practical Assignments
See [assignments/ASSIGNMENT_WEEK_4.md](assignments/ASSIGNMENT_WEEK_4.md).

## 10. Expected Outputs
- Interactive Streamlit web app running on `http://localhost:8501`.
- Exported `racksight_enterprise_report.json`, `racksight_enterprise_report.html`, and `racksight_annotated.png`.

## 11. Common Errors and Solutions
- **Streamlit port 8501 already in use**: Run `streamlit run app.py --server.port 8502`.
- **Missing sample images**: Run `python scripts/create_sample_data.py`.

## 12. Weekly Evaluation Rubric (100 Points)
- End-to-end application & report export verification: 30 pts
- Individual research track results & ablation: 30 pts
- Limitation & error analysis honesty: 20 pts
- Reproducibility & 5–7 min demo readiness: 20 pts

## 13. Final Submission Checklist & Mentor Review
- [ ] All unit & weekly tests pass (`pytest`).
- [ ] Streamlit app launches cleanly with no missing files.
- [ ] Final report & demo slides cite only observed metrics (zero fabricated numbers).
