# Week 3 Learning Material: Anomaly Detection, Config Verification & XAI

## 1. Beyond Raw Pixel Differences
In Week 1, we flagged *any* region with low SSIM. In Week 3, we ask:
1. **What kind of change is it?** (`missing_or_removed_component`, `unexpected_component`, `visible_cable_shift`, or `minor_local_change`)
2. **Does the observed rack match the expected manifest?** (`verify_configuration` in `common/racksight/config_verifier.py`)
3. **Why was each region flagged?** (`explain_finding` in `common/racksight/explainability.py`)

## 2. Explainable AI (XAI) & Uncertainty
For every flagged bounding box, RACKSIGHT reports three interpretable local signals:
- `structural_drop`: mean `(1 - SSIM)` inside the region (`0` = identical, `1` = completely different).
- `luminance_delta`: change in average pixel brightness (`obs - ref`). Large values warn of lighting/glare shifts.
- `edge_density_delta`: change in Canny edge density, distinguishing structural object removal from smooth shadows.

## 3. Critical Epistemic Rule
Visual inspection **cannot** prove:
- Electrical continuity or power delivery
- Cable pinout or network link status
- Internal server CPU/disk/thermal health

All such states are explicitly recorded as `"unknown (visual inspection only)"`.
