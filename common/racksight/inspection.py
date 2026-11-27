from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any
import cv2
import numpy as np
from skimage.metrics import structural_similarity


@dataclass
class DifferenceRegion:
    x: int
    y: int
    width: int
    height: int
    area_px: int
    mean_difference: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class InspectionResult:
    ssim_score: float
    changed_pixel_ratio: float
    difference_threshold: int
    min_region_area: int
    alignment_method: str
    regions: list[DifferenceRegion]
    aligned_observed: np.ndarray
    difference_map: np.ndarray
    difference_mask: np.ndarray
    annotated_observed: np.ndarray
    heatmap: np.ndarray

    def summary(self) -> dict[str, Any]:
        return {
            "ssim_score": round(float(self.ssim_score), 5),
            "changed_pixel_ratio": round(float(self.changed_pixel_ratio), 6),
            "difference_threshold": int(self.difference_threshold),
            "min_region_area": int(self.min_region_area),
            "alignment_method": self.alignment_method,
            "region_count": len(self.regions),
            "regions": [r.to_dict() for r in self.regions],
        }


def _validate_image(image: np.ndarray, name: str) -> np.ndarray:
    if not isinstance(image, np.ndarray):
        raise TypeError(f"{name} must be a NumPy array")
    if image.size == 0:
        raise ValueError(f"{name} is empty")
    if image.ndim == 2:
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    if image.ndim != 3 or image.shape[2] not in (3, 4):
        raise ValueError(f"{name} must be a grayscale, BGR or BGRA image")
    if image.shape[2] == 4:
        image = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)
    if image.dtype != np.uint8:
        image = np.clip(image, 0, 255).astype(np.uint8)
    return image


def _align_observed(reference: np.ndarray, observed: np.ndarray) -> tuple[np.ndarray, str]:
    """Align a roughly planar rack image using ORB features.

    A homography is only an approximate alignment method. For a fixed camera and
    controlled capture, it is usually preferable to capture consistently instead.
    Falls back to resizing when feature matching is not reliable.
    """
    target_h, target_w = reference.shape[:2]
    if observed.shape[:2] == reference.shape[:2]:
        fallback = observed.copy()
        fallback_name = "same_size_no_transform"
    else:
        fallback = cv2.resize(observed, (target_w, target_h), interpolation=cv2.INTER_AREA)
        fallback_name = "resize_fallback"

    try:
        ref_gray = cv2.cvtColor(reference, cv2.COLOR_BGR2GRAY)
        obs_gray = cv2.cvtColor(observed, cv2.COLOR_BGR2GRAY)
        orb = cv2.ORB_create(nfeatures=1800, scaleFactor=1.2, nlevels=8)
        kp_ref, des_ref = orb.detectAndCompute(ref_gray, None)
        kp_obs, des_obs = orb.detectAndCompute(obs_gray, None)
        if des_ref is None or des_obs is None or len(kp_ref) < 8 or len(kp_obs) < 8:
            return fallback, fallback_name
        matcher = cv2.BFMatcher(cv2.NORM_HAMMING)
        pairs = matcher.knnMatch(des_obs, des_ref, k=2)
        good = [m for pair in pairs if len(pair) == 2 for m, n in [pair] if m.distance < 0.72 * n.distance]
        if len(good) < 8:
            return fallback, fallback_name
        src = np.float32([kp_obs[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
        dst = np.float32([kp_ref[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
        matrix, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 4.0)
        if matrix is None or inliers is None or int(inliers.sum()) < 8:
            return fallback, fallback_name
        aligned = cv2.warpPerspective(observed, matrix, (target_w, target_h), flags=cv2.INTER_LINEAR,
                                      borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
        return aligned, "orb_homography"
    except cv2.error:
        return fallback, fallback_name


def inspect_pair(
    reference: np.ndarray,
    observed: np.ndarray,
    *,
    difference_threshold: int = 38,
    min_region_area: int = 180,
    align: bool = True,
) -> InspectionResult:
    """Compare a reference rack photo to a new inspection photo.

    Output is a visual-difference aid, not proof of a physical/electrical fault.
    Capture conditions (camera position, focus, exposure, lighting) should be
    controlled for meaningful comparisons.
    """
    reference = _validate_image(reference, "reference")
    observed = _validate_image(observed, "observed")
    if not 0 <= difference_threshold <= 255:
        raise ValueError("difference_threshold must be between 0 and 255")
    if min_region_area < 1:
        raise ValueError("min_region_area must be at least 1 pixel")

    if align:
        aligned, alignment_method = _align_observed(reference, observed)
    else:
        aligned = cv2.resize(observed, (reference.shape[1], reference.shape[0]), interpolation=cv2.INTER_AREA)
        alignment_method = "resize_only" if observed.shape[:2] != reference.shape[:2] else "disabled_same_size"

    ref_gray = cv2.cvtColor(reference, cv2.COLOR_BGR2GRAY)
    obs_gray = cv2.cvtColor(aligned, cv2.COLOR_BGR2GRAY)
    score, ssim_map = structural_similarity(ref_gray, obs_gray, data_range=255, full=True)
    difference_map = np.clip((1.0 - ssim_map) * 127.5, 0, 255).astype(np.uint8)
    # Suppress tiny pixel variations; this threshold must be tuned on a validation set.
    _, mask = cv2.threshold(difference_map, difference_threshold, 255, cv2.THRESH_BINARY)
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    regions: list[DifferenceRegion] = []
    for contour in contours:
        area = int(cv2.contourArea(contour))
        if area < min_region_area:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        roi = difference_map[y:y+h, x:x+w]
        regions.append(DifferenceRegion(
            x=int(x), y=int(y), width=int(w), height=int(h), area_px=area,
            mean_difference=float(np.mean(roi)) if roi.size else 0.0,
        ))
    regions.sort(key=lambda item: item.area_px, reverse=True)

    annotated = aligned.copy()
    for index, region in enumerate(regions, start=1):
        x, y, w, h = region.x, region.y, region.width, region.height
        cv2.rectangle(annotated, (x, y), (x + w, y + h), (0, 70, 255), 2)
        cv2.putText(annotated, f"R{index}", (x, max(20, y - 7)), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (0, 70, 255), 2, cv2.LINE_AA)

    heatmap = cv2.applyColorMap(difference_map, cv2.COLORMAP_TURBO)
    changed_pixel_ratio = float(np.count_nonzero(mask)) / float(mask.size)
    return InspectionResult(
        ssim_score=float(score), changed_pixel_ratio=changed_pixel_ratio,
        difference_threshold=difference_threshold, min_region_area=min_region_area,
        alignment_method=alignment_method, regions=regions, aligned_observed=aligned,
        difference_map=difference_map, difference_mask=mask,
        annotated_observed=annotated, heatmap=heatmap,
    )
