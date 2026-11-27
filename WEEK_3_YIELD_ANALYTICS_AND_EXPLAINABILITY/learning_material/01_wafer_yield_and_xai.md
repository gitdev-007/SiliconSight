# Week 3 Learning Material: Wafer-Map Spatial Patterns & XAI

In semiconductor manufacturing, *where* defects appear on a wafer reveals *which* process step failed:
- **Center Cluster:** Often points to etch/deposition non-uniformity or chuck thermal hotspots.
- **Edge Ring:** Often points to CMP, edge-bead removal, or wafer clamping issues.
- **Linear Scratch:** Often points to wafer handling robot or cassette contact.

In parallel, **Explainable AI (`common/siliconsight/explainability.py`)** gives process engineers quantitative local deltas (`structural_drop`, `luminance_delta`, `edge_density_delta`) so they know *why* a die was flagged or filtered as overkill.
