# Assignment — Week 3: Anomaly Detection & Configuration Verification

## Tasks
1. **Controlled Defective Benchmark:**
   Run `week3_anomaly_and_config.py` on:
   - `pair_01_normal.png`
   - `pair_02_missing_server.png`
   - `pair_03_moved_cable.png`
   - `pair_04_swapped_label.png`
   - `pair_07_extra_device.png`
   - `pair_05_lighting_shift.png`
2. **False-Positive Rate Calculation:**
   Record whether each normal/harmless pair was flagged above `overall_anomaly_score >= 0.25`.
3. **Explainability Inspection:**
   For `pair_02_missing_server.png` and `pair_05_lighting_shift.png`, inspect the `explanations` section of `week3_analysis.json` and explain how `luminance_delta` vs `edge_density_delta` distinguishes lighting shifts from missing hardware.
4. **Epistemic Verification:**
   Confirm that `unknown_states` and `not_verified` clearly state that electrical continuity and network status are unverified.
