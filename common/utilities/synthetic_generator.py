"""Synthetic server-rack image and dataset generator for RACKSIGHT.

Generates deterministic, clearly labelled synthetic rack images for teaching,
testing, and controlled benchmarking. Synthetic images are NOT real data-centre
photographs and must never be claimed as real facility failure evidence.
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Any
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 960, 720

DEFAULT_MODULES = [
    (300, 130, 660, 185, "SWITCH-01", "switch", "U38-U40"),
    (300, 198, 660, 252, "SERVER-01", "server", "U34-U36"),
    (300, 265, 660, 319, "SERVER-02", "server", "U30-U32"),
    (300, 332, 660, 386, "PATCH-01", "patch_panel", "U26-U28"),
    (300, 399, 660, 453, "SERVER-03", "server", "U22-U24"),
    (300, 466, 660, 520, "PDU-01", "pdu", "U10-U12"),
    (300, 533, 660, 587, "SERVER-04", "server", "U06-U08"),
]


def _load_font(size: int = 18) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def render_synthetic_rack(
    scenario: str = "reference",
    *,
    brightness_delta: int = 0,
    shift_px: tuple[int, int] = (0, 0),
    blur_ksize: int = 0,
) -> tuple[Image.Image, list[dict[str, Any]]]:
    """Render a synthetic rack image and return (PIL.Image, ground_truth_boxes).

    Supported scenarios:
      - "reference": clean baseline rack with all 7 modules and 2 cables.
      - "normal": identical configuration to reference (for negative/sanity tests).
      - "inspection_demo": SERVER-03 missing, SERVER-02 amber LED, cable2 rerouted.
      - "missing_server": SERVER-03 removed (EMPTY SLOT).
      - "moved_cable": cable2 rerouted further right.
      - "swapped_label": SERVER-01 label changed to UNKNOWN-99.
      - "extra_device": extra rogue box drawn in lower rack area.
    """
    im = Image.new("RGB", (W, H), (16, 20, 30))
    d = ImageDraw.Draw(im)
    d.text((35, 22), "RACKSIGHT  |  SYNTHETIC DATA-CENTRE RACK", fill=(220, 230, 245), font=_load_font(22))

    # Rack outer frame
    x0, y0, x1, y1 = 250, 85, 710, 665
    d.rounded_rectangle((x0, y0, x1, y1), radius=16, fill=(43, 52, 65), outline=(137, 155, 180), width=7)
    d.rectangle((275, 110, 685, 640), fill=(22, 28, 39), outline=(85, 100, 120), width=3)

    # Side rails / U markings
    for y in range(125, 630, 42):
        d.line((283, y, 677, y), fill=(51, 62, 77), width=2)
        d.text((205, y + 5), f"{(630 - y) // 42 + 1:02d}U", fill=(145, 160, 180), font=_load_font(12))

    gt_boxes: list[dict[str, Any]] = [
        {"label": "rack_frame", "text": "RACK-01", "x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}
    ]

    for a, b, c, e, label, comp_type, _unit in DEFAULT_MODULES:
        is_missing = scenario in ("inspection_demo", "missing_server") and label == "SERVER-03"
        if is_missing:
            d.rectangle((a, b, c, e), fill=(14, 18, 27), outline=(95, 110, 130), width=2)
            d.text((a + 12, b + 17), "EMPTY SLOT", fill=(210, 155, 95), font=_load_font(17))
            gt_boxes.append({"label": "empty_slot", "text": "EMPTY SLOT", "x": a, "y": b, "width": c - a, "height": e - b})
            continue

        display_label = "UNKNOWN-99" if (scenario == "swapped_label" and label == "SERVER-01") else label
        fill = (64, 78, 96) if comp_type != "patch_panel" else (54, 66, 84)
        d.rounded_rectangle((a, b, c, e), radius=5, fill=fill, outline=(175, 190, 210), width=2)
        d.text((a + 12, b + 15), display_label, fill=(235, 240, 248), font=_load_font(15))

        for px in range(a + 160, c - 18, 24):
            d.rectangle((px, b + 15, px + 12, b + 35), fill=(25, 32, 43))
        for led in range(3):
            amber = scenario == "inspection_demo" and label == "SERVER-02" and led == 1
            col = (75, 220, 140) if led != 1 else ((235, 175, 65) if amber else (75, 170, 230))
            d.ellipse((c - 55 + led * 15, b + 18, c - 45 + led * 15, b + 28), fill=col)

        gt_boxes.append(
            {"label": comp_type, "text": display_label, "x": a, "y": b, "width": c - a, "height": e - b}
        )

    if scenario == "extra_device":
        ea, eb, ec, ee = 300, 595, 660, 632
        d.rounded_rectangle((ea, eb, ec, ee), radius=4, fill=(115, 58, 70), outline=(235, 145, 155), width=2)
        d.text((ea + 12, eb + 9), "ROGUE-DEV-01", fill=(250, 235, 235), font=_load_font(14))
        gt_boxes.append({"label": "unexpected_device", "text": "ROGUE-DEV-01", "x": ea, "y": eb, "width": ec - ea, "height": ee - eb})

    # Cable paths
    cable1 = [(668, 155), (745, 155), (745, 260), (770, 260)]
    cable2 = [(668, 285), (735, 285), (735, 440), (770, 440)]
    if scenario in ("inspection_demo", "moved_cable"):
        cable2 = [(668, 285), (790, 285), (790, 485), (770, 485)]
    d.line(cable1, fill=(60, 190, 245), width=8, joint="curve")
    d.line(cable2, fill=(245, 165, 65), width=8, joint="curve")
    gt_boxes.append({"label": "cable", "text": "CABLE-1", "x": 664, "y": 150, "width": 110, "height": 116})
    c2_w = 130 if scenario in ("inspection_demo", "moved_cable") else 110
    c2_h = 206 if scenario in ("inspection_demo", "moved_cable") else 162
    gt_boxes.append({"label": "cable", "text": "CABLE-2", "x": 664, "y": 280, "width": c2_w, "height": c2_h})

    d.text((60, 688), "DEMO ONLY — synthetic image, not real infrastructure or a fault report", fill=(155, 170, 190), font=_load_font(14))

    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    if shift_px != (0, 0):
        dx, dy = shift_px
        m = np.float32([[1, 0, dx], [0, 1, dy]])
        arr = cv2.warpAffine(arr, m, (W, H), borderMode=cv2.BORDER_REPLICATE)
    if brightness_delta != 0:
        arr = np.clip(arr.astype(np.int16) + brightness_delta, 0, 255).astype(np.uint8)
    if blur_ksize and blur_ksize >= 3 and blur_ksize % 2 == 1:
        arr = cv2.GaussianBlur(arr, (blur_ksize, blur_ksize), 0)

    out_im = Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGR2RGB))
    return out_im, gt_boxes


def generate_sample_and_synthetic_dataset(root_dir: Path) -> dict[str, Any]:
    """Generate bundled sample pair plus a small labelled synthetic dataset in common/data/."""
    sample_dir = root_dir / "common" / "data" / "sample"
    synth_dir = root_dir / "common" / "data" / "sample" / "synthetic_dataset"
    ann_dir = root_dir / "common" / "data" / "annotations"
    sample_dir.mkdir(parents=True, exist_ok=True)
    synth_dir.mkdir(parents=True, exist_ok=True)
    ann_dir.mkdir(parents=True, exist_ok=True)

    ref_im, ref_boxes = render_synthetic_rack("reference")
    insp_im, insp_boxes = render_synthetic_rack("inspection_demo")
    ref_im.save(sample_dir / "reference_rack.png")
    insp_im.save(sample_dir / "inspection_rack.png")

    scenarios = [
        ("pair_01_normal", "normal", 0, (0, 0), 0, "none", "no", "train"),
        ("pair_02_missing_server", "missing_server", 0, (0, 0), 0, "missing_component", "yes", "train"),
        ("pair_03_moved_cable", "moved_cable", 0, (0, 0), 0, "cable_reroute", "yes", "val"),
        ("pair_04_swapped_label", "swapped_label", 0, (0, 0), 0, "label_mismatch", "yes", "val"),
        ("pair_05_lighting_shift", "normal", 22, (0, 0), 0, "harmless_lighting", "no", "test"),
        ("pair_06_camera_shift", "missing_server", 0, (12, -8), 0, "missing_component_with_shift", "yes", "test"),
        ("pair_07_extra_device", "extra_device", 0, (0, 0), 0, "unexpected_component", "yes", "test"),
        ("pair_08_blur_normal", "normal", 0, (0, 0), 5, "harmless_blur", "no", "test"),
    ]

    manifest_rows = []
    box_rows = []
    for pair_id, scen, b_delta, shift, blur, change_type, rel, split in scenarios:
        obs_im, obs_boxes = render_synthetic_rack(scen, brightness_delta=b_delta, shift_px=shift, blur_ksize=blur)
        obs_rel = f"common/data/sample/synthetic_dataset/{pair_id}.png"
        obs_im.save(root_dir / obs_rel)
        manifest_rows.append(
            [
                pair_id,
                "SYNTH-LAB-01",
                "RACK-SYNTH-A",
                "common/data/sample/reference_rack.png",
                obs_rel,
                "2026-01-01T00:00:00Z",
                "SYNTHETIC-PIL-960x720",
                f"{W}x{H}",
                f"brightness_delta={b_delta},shift={shift},blur={blur}",
                change_type,
                "synthetic_generator",
                "synthetic_public",
                "MIT",
                split,
            ]
        )
        for idx, box in enumerate(obs_boxes, start=1):
            box_rows.append(
                [
                    pair_id,
                    obs_rel,
                    f"{pair_id}_b{idx:02d}",
                    box["x"],
                    box["y"],
                    box["width"],
                    box["height"],
                    box["label"],
                    rel,
                    "synthetic_generator",
                    5,
                    box["text"],
                ]
            )

    manifest_path = ann_dir / "synthetic_manifest.csv"
    with manifest_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "pair_id",
                "site_or_mock_id",
                "rack_id_pseudonym",
                "reference_path",
                "inspection_path",
                "capture_time_utc",
                "camera_id",
                "resolution",
                "lighting_notes",
                "change_type",
                "ground_truth_source",
                "permission_status",
                "image_license",
                "split",
            ]
        )
        w.writerows(manifest_rows)

    ann_path = ann_dir / "synthetic_annotations.csv"
    with ann_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "pair_id",
                "image_path",
                "region_id",
                "x",
                "y",
                "width",
                "height",
                "change_type",
                "relevant_change_yes_no",
                "annotator_id",
                "confidence_1_to_5",
                "notes",
            ]
        )
        w.writerows(box_rows)

    return {
        "sample_dir": str(sample_dir),
        "synthetic_dataset_dir": str(synth_dir),
        "manifest_path": str(manifest_path),
        "annotations_path": str(ann_path),
        "pair_count": len(manifest_rows),
        "reference_box_count": len(ref_boxes),
    }
