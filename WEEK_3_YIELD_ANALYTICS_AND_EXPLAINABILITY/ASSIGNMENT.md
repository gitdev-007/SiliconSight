# Week 3 Assignment — Wafer Yield Correlation & XAI Evidence

Based on [RESOURCES.md](RESOURCES.md), complete these collaborative tasks:

### Tasks
1. **Run the Yield & XAI Engine:**
   Run `python WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/src/week3_yield_and_xai.py` across all 4 wafer maps in `common/data/sample/wafer_maps/` (`wafer_center.npy`, `wafer_edge_ring.npy`, `wafer_scratch.npy`, `wafer_random.npy`) using `--wafer`.
2. **Audit XAI Explanations:**
   Inspect `outputs/week3/week3_yield_xai.json`. Verify how `structural_drop`, `luminance_delta`, and `edge_density_delta` behave for real defects vs. illumination overkill.
3. **Optional Public Dataset Extension (WM-811K):**
   Extend `wafer_analytics.py` or add a loader script in `common/data/raw/` (git-ignored) if testing additional wafer-map patterns such as donut or near-full.

### Acceptance Criteria
- `pytest WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/tests -v` passes.
- All 4 synthetic wafer maps classify accurately with honest root-cause notes.
