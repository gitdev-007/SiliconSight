"""OCR and equipment-label extraction for RACKSIGHT.

Supports optional `pytesseract` or `easyocr` when installed, and includes a
deterministic CPU-compatible OpenCV template-correlation baseline for synthetic
rack labels so all labs and tests run without external binaries.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .detection import RackComponent

KNOWN_SYNTHETIC_LABELS = [
    "SWITCH-01",
    "SERVER-01",
    "SERVER-02",
    "SERVER-03",
    "SERVER-04",
    "PATCH-01",
    "PDU-01",
    "EMPTY SLOT",
    "UNKNOWN-99",
    "ROGUE-DEV-01",
]


@dataclass
class OCRLabel:
    text: str
    confidence: float
    x: int
    y: int
    width: int
    height: int
    component_id: str | None = None
    engine: str = "cv_template_baseline"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class OCRResult:
    labels: list[OCRLabel]
    engine_used: str

    def summary(self) -> dict[str, Any]:
        return {
            "engine_used": self.engine_used,
            "label_count": len(self.labels),
            "labels": [lbl.to_dict() for lbl in self.labels],
        }


def _load_pil_font(size: int = 16) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for name in ("DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def _render_label_template(text: str, size: int = 15) -> np.ndarray:
    """Render a white-on-black grayscale template for normalized cross-correlation."""
    im = Image.new("L", (180, 32), 0)
    d = ImageDraw.Draw(im)
    d.text((4, 4), text, fill=255, font=_load_pil_font(size))
    arr = np.array(im)
    ys, xs = np.where(arr > 40)
    if len(xs) == 0 or len(ys) == 0:
        return arr
    return arr[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]


def _ocr_roi_cv_template(roi_bgr: np.ndarray, lexicon: list[str]) -> tuple[str, float]:
    """Match a cropped left-hand label ROI against candidate label templates via NCC."""
    h, w = roi_bgr.shape[:2]
    # Focus on left half where rack unit labels typically appear
    crop = roi_bgr[:, : max(40, int(w * 0.48))]
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    # Normalize contrast so dark/light themes both match
    norm = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)

    best_text = ""
    best_score = -1.0
    for candidate in lexicon:
        for fsize in (14, 15, 17):
            tmpl = _render_label_template(candidate, size=fsize)
            th, tw = tmpl.shape[:2]
            if th >= norm.shape[0] or tw >= norm.shape[1]:
                continue
            res = cv2.matchTemplate(norm, tmpl, cv2.TM_CCOEFF_NORMED)
            _, max_val, _, _ = cv2.minMaxLoc(res)
            if max_val > best_score:
                best_score = float(max_val)
                best_text = candidate

    if best_score < 0.45:
        return "", max(0.0, best_score)
    return best_text, min(0.99, max(0.0, best_score))


def _try_external_ocr(roi_bgr: np.ndarray) -> tuple[str, float, str] | None:
    """Attempt pytesseract if installed and binary is available."""
    try:
        import pytesseract  # type: ignore

        gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
        txt = pytesseract.image_to_string(gray, config="--psm 7").strip()
        if txt:
            return txt, 0.80, "pytesseract"
    except Exception:
        pass
    return None


def extract_rack_labels(
    image_bgr: np.ndarray,
    components: list[RackComponent],
    *,
    prefer_external_ocr: bool = False,
    lexicon: list[str] | None = None,
) -> OCRResult:
    """Extract text labels from detected rack components."""
    vocab = lexicon or KNOWN_SYNTHETIC_LABELS
    labels: list[OCRLabel] = []
    engine_used = "cv_template_baseline"

    for comp in components:
        if comp.label in ("rack_frame", "cable"):
            continue
        x, y, w, h = comp.x, comp.y, comp.width, comp.height
        roi = image_bgr[max(0, y) : y + h, max(0, x) : x + w]
        if roi.size == 0:
            continue

        text = ""
        conf = 0.0
        eng = "cv_template_baseline"

        if prefer_external_ocr:
            ext = _try_external_ocr(roi)
            if ext is not None:
                text, conf, eng = ext
                engine_used = eng

        if not text:
            text, conf = _ocr_roi_cv_template(roi, vocab)

        if text:
            labels.append(
                OCRLabel(
                    text=text,
                    confidence=round(float(conf), 4),
                    x=x,
                    y=y,
                    width=int(w * 0.48),
                    height=h,
                    component_id=comp.component_id,
                    engine=eng,
                )
            )

    return OCRResult(labels=labels, engine_used=engine_used)
