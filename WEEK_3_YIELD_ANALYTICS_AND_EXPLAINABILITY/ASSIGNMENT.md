# Week 3 Assignment — Wafer-Map Yield Analytics & XAI

1. **Study the material** in [RESOURCES.md](RESOURCES.md).
2. **Create your branch:** `git checkout -b week-3/<your-name>`
3. **Run & Extend Yield & XAI:**
   - Run `python WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/src/week3_yield_and_xai.py` across all 4 wafer maps in `common/data/sample/wafer_maps/`.
   - Inspect `outputs/week3/week3_yield_xai.json` and audit the XAI feature deltas (`structural_drop`, `luminance_delta`, `edge_density_delta`).
4. **Submit Your Feedback:** Fill in [SUBMISSION.md](SUBMISSION.md) with your wafer-map yield table, XAI audit, and blockers.
5. **Verify Before Opening PR:**
   ```bash
   python scripts/grade_submission.py --week 3
   ```
