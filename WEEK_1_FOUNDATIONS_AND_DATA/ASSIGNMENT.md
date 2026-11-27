# Week 1 Assignment — Golden-Die Alignment & SSIM Baseline

Based on [RESOURCES.md](RESOURCES.md), complete the following team tasks and open your Week 1 Pull Request:

### Tasks
1. **Generate & Inspect the Dataset:**
   Run `python scripts/create_sample_data.py` and inspect `common/data/sample/reference_die.png`, `inspection_die.png`, and `common/data/annotations/synthetic_manifest.csv`.
2. **Run the Baseline Pipeline:**
   Execute `python WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py` and examine the generated outputs in `outputs/week1/` (`week1_heatmap.png`, `week1_annotated.png`, `week1_comparison.png`, `week1_report.json`).
3. **Illumination & Shift Experiment:**
   Run `week1_baseline.py` with and without `--normalize` (CLAHE) on:
   - `common/data/sample/synthetic_dataset/die_05_lighting_overkill.png`
   - `common/data/sample/synthetic_dataset/die_06_rotation_shift.png`
   Record the SSIM score, alignment method, and region count for each run.
4. **Overkill & Epistemic Boundary Check:**
   - Identify 4 harmless visual variations that cause false alarms in optical AOI.
   - Verify that `week1_report.json` explicitly states what optical AOI cannot verify (electrical continuity, $V_{th}$, sub-surface voids).

### Acceptance Criteria
- `pytest WEEK_1_FOUNDATIONS_AND_DATA/tests -v` passes.
- Your PR includes your recorded experiment table and clean, reproducible code.
