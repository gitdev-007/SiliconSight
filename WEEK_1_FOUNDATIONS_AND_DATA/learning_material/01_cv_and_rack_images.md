# Week 1 Learning Material: Computer Vision & Data-Centre Rack Images

## 1. How a Computer Sees a Server Rack
A digital image is a 3D NumPy array of shape `(height, width, channels)` with `uint8` values in `[0, 255]`.
- OpenCV loads color images in **BGR** (Blue, Green, Red) order, whereas Matplotlib and Pillow use **RGB**.
- Grayscale conversion collapses 3 channels into 1 luminance channel `(height, width)`, which is required by standard SSIM.

## 2. Why Simple Pixel Subtraction Fails
If you compute `|ref - obs|`, a tiny 2-pixel camera shake or mild room lighting change produces huge errors everywhere.
**SSIM (Structural Similarity Index)** compares local windows using three terms:
- **Luminance** (mean intensity)
- **Contrast** (standard deviation)
- **Structure** (normalized covariance)

SSIM ranges from `-1` to `1` (where `1.0` means identical local structure). In `common/racksight/inspection.py`, we convert the local SSIM map into a difference map via:
`difference_map = np.clip((1.0 - ssim_map) * 127.5, 0, 255).astype(np.uint8)`

## 3. Image Alignment (ORB + Homography)
When a handheld camera shifts slightly between reference and inspection photos, we detect **ORB** (Oriented FAST and Rotated BRIEF) keypoints in both images, match descriptors with Hamming distance + Lowe's ratio test (`0.72`), and estimate a planar **homography** using **RANSAC**.
- **Limitation:** A 2D homography assumes the rack front is roughly planar. Large 3D parallax (e.g., deep cables) cannot be perfectly aligned by a single homography.

## 4. Epistemic Boundaries (Crucial for WiDS)
A visual difference region tells a human reviewer *"something looks different here"*. It **cannot** tell you:
- Whether a cable is electrically continuous or plugged into the right VLAN.
- Whether a server is overheating, powered off internally, or failing a health check.
