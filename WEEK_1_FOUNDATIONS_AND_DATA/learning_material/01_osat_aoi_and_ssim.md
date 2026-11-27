# Week 1 Learning Material: Semiconductor Packaging AOI & SSIM

## 1. What Happens in an OSAT Line?
After a silicon or SiC wafer is diced into individual **dies**, an Outsourced Semiconductor Assembly & Test (**OSAT**) plant bonds each die onto a leadframe, connects **gold/copper wire bonds** from die pads to lead fingers, and encapsulates the package.
Common visible defects include:
- **Broken / missing wire bonds**
- **Die surface scratches or cracks**
- **Solder bridging / foreign contamination**
- **Die edge chipping**

## 2. The #1 Pain Point: AOI "Overkill" (False Calls)
Rule-based AOI machines flag 20%–40% harmless variations (microscope lighting drift, tiny dust flecks, harmless glare) as defects—forcing human operators to manually re-check thousands of good dies.
In Week 1 we establish the **SSIM baseline**; in Week 2 we build **defect classification & overkill filtering**.

## 3. Epistemic Boundary
Optical AOI sees only the **top visible surface**. It cannot verify electrical continuity, threshold voltage ($V_{th}$), or hidden sub-surface voids (which require X-ray/SAM or electrical ATE).
