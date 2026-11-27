# Week 1 Resources — OSAT Packaging AOI, Alignment & SSIM

Read and study these resources before starting [ASSIGNMENT.md](ASSIGNMENT.md):

1. **Semiconductor Packaging & AOI Overview**
   - *How Wire Bonding & Die Attach Work (OSAT Fundamentals):* https://semiengineering.com/knowledge_centers/packaging/
   - *Why Optical AOI Suffers from Overkill (False Calls):* Focus on how microscope illumination shifts, glare, and tiny dust specs trigger false alarms in rule-based inspection.
2. **OpenCV Image Preprocessing & Alignment**
   - *OpenCV-Python Tutorials (Color Spaces, CLAHE, Thresholding, Contours):* https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html
   - *ORB Feature Matching & Homography (Rublee et al., ICCV 2011):* https://ieeexplore.ieee.org/document/6126544
   - *OpenCV Feature Matching + Homography Guide:* https://docs.opencv.org/4.x/d1/de0/tutorial_py_feature_homography.html
3. **Structural Similarity Index (SSIM)**
   - *Wang et al., "Image Quality Assessment: From Error Visibility to Structural Similarity" (IEEE TIP, 2004):* https://ieeexplore.ieee.org/document/1284395
   - *scikit-image SSIM Example:* https://scikit-image.org/docs/stable/auto_examples/transform/plot_ssim.html
4. **Codebase Modules to Inspect**
   - `common/utilities/synthetic_wafer_generator.py`
   - `common/utilities/image_io.py`
   - `common/siliconsight/inspection.py`
