# Week 2 Learning Material: Defect Classification & Overkill Reduction

In an OSAT or SiC/GaN packaging line, **false escapes** (shipping a bad die) are unacceptable, while **false calls / overkill** (flagging a good die) waste massive operator time.
`common/siliconsight/defect_classifier.py` separates candidate regions by:
1. **Spatial Zone:** Peripheral wire-bond ring vs. active die core.
2. **Color/Material Signature:** Gold wire-bond HSV drop vs. dark die-edge chipping vs. bright surface scratches.
3. **Overkill Filter:** Small, low-contrast dust/glare flecks are separated into `filtered_overkill` for audit rather than stopping the line.
