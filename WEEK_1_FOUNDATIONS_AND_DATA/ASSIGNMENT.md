# Week 1 Assignment — Golden-Die Alignment & SSIM Pipeline

Based on [RESOURCES.md](RESOURCES.md), build your own Week 1 implementation from scratch and submit via Pull Request:

### Tasks
1. **Create Your Branch:** `git checkout -b week-1/<your-name-or-team>`
2. **Build a Synthetic Die/Reference Dataset Generator:**
   - Generate a clean "golden reference" die image (with die body, bond pads, and wire bonds) plus test images containing:
     - Broken/missing wire bond
     - Surface scratch
     - Harmless illumination/brightness shift (overkill case)
     - Small rotation/translation shift
3. **Implement Alignment & SSIM Comparison:**
   - Align inspected images to the golden reference using **ORB + RANSAC Homography**.
   - Apply **CLAHE** illumination normalization in LAB color space and compare raw vs. CLAHE SSIM scores.
   - Generate a difference heatmap, thresholded mask, and bounding boxes around candidate defect regions.
4. **Submit Code + Feedback:**
   - Commit your scripts inside your branch, fill out [SUBMISSION.md](SUBMISSION.md) with your observed table, 4 overkill causes, and questions for your mentor, and open a PR for mentor testing.
