# Mentor Guide — RACKSIGHT WiDS 6.0 Guided Project

## 1. Project Format
This is a **4-Week Guided Research Project** for **6–8 independent mentees**, not a single collaborative engineering team. Every mentee learns the same 4-week core curriculum (`WEEK_1` through `WEEK_4`) and independently owns one assigned research track in [STUDENT_GUIDE.md](STUDENT_GUIDE.md).

## 2. Weekly Cadence (6–8 Hours/Week per Student)
- **Session 1 (60–90 min):** Concept walkthrough + research paper discussion.
- **Session 2 (60–90 min):** Code review, baseline execution, and experiment debugging.
- **Independent Work (3–5 h):** Exercises, experiments, ablations, and deliverable write-up.

## 3. Allocation of the 8 Individual Research Tracks
1. **Student 1:** Server rack component detection
2. **Student 2:** Cable detection and visible routing analysis
3. **Student 3:** OCR-based equipment identification
4. **Student 4:** Image alignment and visual difference detection
5. **Student 5:** Deep-learning-based anomaly detection
6. **Student 6:** Reference configuration verification
7. **Student 7:** Explainable AI and model robustness
8. **Student 8:** Inspection report generation and evaluation

If fewer than 8 mentees join, assign Tracks 1, 3, 4, 5, 6, 7 first and keep each student's evaluation independent.

## 4. Weekly Mentor Review Checkpoints
- **Week 1:** Verify student can run `week1_baseline.py`, explain SSIM, and articulate why photographs cannot prove electrical continuity.
- **Week 2:** Verify student computes Precision, Recall, F1, or OCR CER on the synthetic dataset without tuning on a hidden test split.
- **Week 3:** Verify student compares a baseline vs. improved method fairly and documents at least 3 concrete failure cases.
- **Week 4:** Verify end-to-end demo runs cleanly on CPU, exports JSON/HTML reports, and reports zero fabricated metrics.

## 5. Assessment Rubric (100 Points)
- Problem formulation & literature review: 15 pts
- Data quality, permissions & licensing hygiene: 15 pts
- Technical implementation & code quality: 25 pts
- Experimental design & quantitative metrics: 20 pts
- Error analysis, epistemic honesty & limitations: 15 pts
- Reproducibility & final 5–7 min presentation: 10 pts
