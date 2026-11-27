# Mentor Guide — Assign, Review Feedback & Grade Submissions

## The Weekly Mentor Loop
1. **Assign (Start of Week):** Direct mentees to `WEEK_X_.../RESOURCES.md` and `WEEK_X_.../ASSIGNMENT.md`.
2. **Collect Submissions & Feedback (End of Week):** Mentees push to a branch (`week-X/<name>`) and open a Pull Request filling in `WEEK_X_.../SUBMISSION.md` (plus `.github/PULL_REQUEST_TEMPLATE.md`).
3. **Test & Grade Automatically:** Checkout the mentee's PR branch (or review CI results) and run:
   ```bash
   python scripts/grade_submission.py --week <1|2|3|4> --check-filled
   ```
   To verify the entire project end-to-end across all weeks:
   ```bash
   python scripts/grade_submission.py --all
   ```

## What You Check in Each PR
- **Week 1:** SSIM + CLAHE comparison on `die_05_lighting_overkill.png`, 4 overkill causes, and epistemic boundary understanding.
- **Week 2:** Baseline vs. improved Precision, Recall, F1, and overkill reduction without dropping `broken_wire_bond` recall.
- **Week 3:** 4/4 wafer-map pattern accuracy + XAI `luminance_delta` vs `edge_density_delta` audit.
- **Week 4:** `streamlit run app.py` runs end-to-end with working JSON/HTML/PNG exports and `pytest -v` passes 100%.
