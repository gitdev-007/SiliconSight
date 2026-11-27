"""Server rack component and visible cable detection for RACKSIGHT.

Provides a CPU-compatible computer-vision baseline (contour, aspect-ratio,
and HSV color-segmentation) plus an optional Ultralytics YOLO adapter when
`ultralytics` and local licensed weights are explicitly supplied.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any
import cv2
import numpy as np


@dataclass
class RackComponent:
    component_id: str
    label: str
    x: int
    y: int
    width: int
    height: int
    confidence: float
    source: str = "cv_baseline"
    notes: str = ""

    @property
    def bbox(self) -> tuple[int, int, int, int]:
        return (self.x, self.y, self.x + self.width, self.y + self.height)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class DetectionResult:
    components: list[RackComponent]
    cables: list[RackComponent]
    annotated_image: np.ndarray
    detector_backend: str

    def summary(self) -> dict[str, Any]:
        return {
            "detector_backend": self.detector_backend,
            "component_count": len(self.components),
            "cable_count": len(self.cables),
            "components": [c.to_dict() for c in self.components],
            "cables": [c.to_dict() for c in self.cables],
        }


def _classify_module_roi(roi_bgr: np.ndarray, y_center_ratio: float) -> tuple[str, float]:
    """Classify a horizontal rack module ROI into component types using visual cues."""
    gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
    mean_val = float(np.mean(gray))
    std_val = float(np.std(gray))

    # Empty slot: dark, low texture variance
    if mean_val < 26.0 and std_val < 24.0:
        return "empty_slot", 0.86

    # Check reddish hue (e.g., unexpected/alert module)
    hsv = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2HSV)
    red_mask = ((hsv[:, :, 0] < 12) | (hsv[:, :, 0] > 165)) & (hsv[:, :, 1] > 60)
    if float(np.mean(red_mask)) > 0.25:
        return "unexpected_device", 0.82

    # Position & structural heuristics for baseline rack layout
    if y_center_ratio < 0.26:
        return "switch", 0.80
    if 0.44 <= y_center_ratio <= 0.54:
        return "patch_panel", 0.78
    if 0.62 <= y_center_ratio <= 0.74:
        return "pdu", 0.76
    return "server", 0.81


def detect_cables_cv(image_bgr: np.ndarray) -> list[RackComponent]:
    """Detect high-saturation visible cable paths using HSV segmentation."""
    hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)
    # High saturation & medium-high value strokes (typical colored patch cables)
    sat_mask = cv2.inRange(hsv, np.array([0, 110, 90]), np.array([180, 255, 255]))
    kernel = np.ones((3, 3), np.uint8)
    sat_mask = cv2.morphologyEx(sat_mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    contours, _ = cv2.findContours(sat_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    cables: list[RackComponent] = []
    idx = 1
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = cv2.contourArea(cnt)
        # Filter out tiny LEDs (small area) and keep elongated/routed cable segments
        if area < 350 or (w < 20 and h < 20):
            continue
        cables.append(
            RackComponent(
                component_id=f"CABLE-{idx}",
                label="cable",
                x=int(x),
                y=int(y),
                width=int(w),
                height=int(h),
                confidence=0.75,
                source="cv_hsv_baseline",
                notes="Visible cable segment only; does not verify electrical continuity.",
            )
        )
        idx += 1
    cables.sort(key=lambda c: (c.y, c.x))
    return cables


def detect_rack_components(
    image_bgr: np.ndarray,
    *,
    weights_path: str | Path | None = None,
    conf_threshold: float = 0.25,
) -> DetectionResult:
    """Detect rack frame, horizontal rack modules, and visible cables.

    If `weights_path` is provided and `ultralytics` is installed, attempts local
    YOLO inference; otherwise runs the CPU-compatible OpenCV baseline.
    """
    if weights_path is not None:
        wp = Path(weights_path)
        if wp.exists():
            try:
                from ultralytics import YOLO  # type: ignore

                model = YOLO(str(wp))
                preds = model.predict(source=image_bgr, conf=conf_threshold, verbose=False)
                comps: list[RackComponent] = []
                cables: list[RackComponent] = []
                for pred in preds:
                    names = pred.names
                    for i, box in enumerate(pred.boxes):
                        x1, y1, x2, y2 = [int(v) for v in box.xyxy[0].tolist()]
                        cls_id = int(box.cls[0])
                        lbl = str(names.get(cls_id, f"class_{cls_id}"))
                        conf = float(box.conf[0])
                        item = RackComponent(
                            component_id=f"YOLO-{i+1}",
                            label=lbl,
                            x=x1,
                            y=y1,
                            width=max(1, x2 - x1),
                            height=max(1, y2 - y1),
                            confidence=conf,
                            source="ultralytics_yolo",
                        )
                        if "cable" in lbl.lower():
                            cables.append(item)
                        else:
                            comps.append(item)
                annotated = draw_detections(image_bgr, comps + cables)
                return DetectionResult(comps, cables, annotated, "ultralytics_yolo")
            except ImportError:
                pass

    h_img, w_img = image_bgr.shape[:2]
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 40, 120)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 3))
    closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=2)
    contours, _ = cv2.findContours(closed, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    components: list[RackComponent] = []
    seen_boxes: list[tuple[int, int, int, int]] = []

    def _overlaps(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> bool:
        ax1, ay1, aw, ah = a
        bx1, by1, bw, bh = b
        ix1 = max(ax1, bx1)
        iy1 = max(ay1, by1)
        ix2 = min(ax1 + aw, bx1 + bw)
        iy2 = min(ay1 + ah, by1 + bh)
        if ix2 <= ix1 or iy2 <= iy1:
            return False
        inter = (ix2 - ix1) * (iy2 - iy1)
        min_area = min(aw * ah, bw * bh)
        return inter / max(1, min_area) > 0.65

    # Detect outer rack frame first
    frame_box: tuple[int, int, int, int] | None = None
    max_frame_area = 0
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = w * h
        if w > w_img * 0.30 and h > h_img * 0.55 and area < w_img * h_img * 0.95:
            if area > max_frame_area:
                max_frame_area = area
                frame_box = (x, y, w, h)

    if frame_box is not None:
        fx, fy, fw, fh = frame_box
        components.append(
            RackComponent(
                component_id="RACK-FRAME-01",
                label="rack_frame",
                x=fx,
                y=fy,
                width=fw,
                height=fh,
                confidence=0.90,
                source="cv_contour_baseline",
            )
        )

    # Detect horizontal rack-unit modules
    candidates: list[tuple[int, int, int, int]] = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        aspect = w / max(1, h)
        if 200 <= w <= int(w_img * 0.65) and 26 <= h <= 85 and aspect >= 3.2:
            candidates.append((x, y, w, h))

    candidates.sort(key=lambda b: (b[1], -b[2] * b[3]))
    mod_idx = 1
    for x, y, w, h in candidates:
        if any(_overlaps((x, y, w, h), sb) for sb in seen_boxes):
            continue
        seen_boxes.append((x, y, w, h))
        roi = image_bgr[y : y + h, x : x + w]
        y_ratio = (y + h / 2.0) / float(h_img)
        lbl, conf = _classify_module_roi(roi, y_ratio)
        components.append(
            RackComponent(
                component_id=f"COMP-{mod_idx:02d}",
                label=lbl,
                x=int(x),
                y=int(y),
                width=int(w),
                height=int(h),
                confidence=float(conf),
                source="cv_contour_baseline",
            )
        )
        mod_idx += 1

    cables = detect_cables_cv(image_bgr)
    annotated = draw_detections(image_bgr, components + cables)
    return DetectionResult(
        components=components,
        cables=cables,
        annotated_image=annotated,
        detector_backend="cv_contour_baseline",
    )


def draw_detections(image_bgr: np.ndarray, items: list[RackComponent]) -> np.ndarray:
    """Draw color-coded bounding boxes and labels onto a copy of the image."""
    canvas = image_bgr.copy()
    palette = {
        "rack_frame": (148, 163, 184),
        "switch": (245, 158, 11),
        "server": (56, 189, 248),
        "patch_panel": (167, 139, 250),
        "pdu": (52, 211, 153),
        "empty_slot": (249, 115, 22),
        "unexpected_device": (239, 68, 68),
        "cable": (232, 121, 249),
    }
    for item in items:
        color = palette.get(item.label, (226, 232, 240))
        x, y, w, h = item.x, item.y, item.width, item.height
        cv2.rectangle(canvas, (x, y), (x + w, y + h), color, 2)
        tag = f"{item.label} ({item.confidence:.2f})"
        cv2.putText(canvas, tag, (x + 4, max(16, y - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.45, color, 1, cv2.LINE_AA)
    return canvas
