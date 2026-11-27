# Week 1 Assignment — Golden-Die Alignment & SSIM Baseline

1. **Study the material** in [RESOURCES.md](RESOURCES.md).
2. **Create your branch:** `git checkout -b week-1/<your-name>`
3. **Run & Extend the Starter Code** in [src/week1_baseline.py](src/week1_baseline.py):
   - Run `python scripts/create_sample_data.py`
   - Run `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py` (raw and `--normalize`) on `inspection_die.png`, `die_05_lighting_overkill.png`, and `die_06_rotation_shift.png`.
   - Complete the `# TODO (Mentee Task)` extension in `src/week1_baseline.py` to log SSIM & region count across multiple thresholds.
4. **Submit Your Feedback:** Fill in [SUBMISSION.md](SUBMISSION.md) with your results, 4 overkill causes, and questions for your mentor.
5. **Verify Before Opening PR:**
   ```bash
   python scripts/grade_submission.py --week 1
   ```
