import numpy as np
import cv2
import pytest
from racksight.inspection import inspect_pair


def make_image():
    img = np.full((240, 320, 3), 30, dtype=np.uint8)
    cv2.rectangle(img, (50, 30), (270, 210), (100, 120, 140), 3)
    cv2.rectangle(img, (80, 60), (240, 100), (170, 180, 190), -1)
    cv2.putText(img, "RACK", (100, 88), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    return img


def test_identical_images_have_high_similarity():
    img = make_image()
    result = inspect_pair(img, img.copy(), align=False)
    assert result.ssim_score > 0.99
    assert result.changed_pixel_ratio < 0.01


def test_visible_change_is_flagged():
    ref = make_image()
    observed = ref.copy()
    cv2.rectangle(observed, (130, 130), (220, 185), (240, 240, 240), -1)
    result = inspect_pair(ref, observed, align=False, difference_threshold=25, min_region_area=30)
    assert result.ssim_score < 1.0
    assert len(result.regions) >= 1


def test_rejects_invalid_threshold():
    img = make_image()
    with pytest.raises(ValueError):
        inspect_pair(img, img, difference_threshold=300)


def test_rejects_empty_image():
    img = make_image()
    with pytest.raises(ValueError):
        inspect_pair(img, np.array([]))
