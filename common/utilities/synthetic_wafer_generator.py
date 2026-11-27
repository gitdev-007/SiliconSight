"""Synthetic OSAT Semiconductor Die, Wire-Bond & Wafer-Map Generator for SiliconSight.

Creates deterministic, clearly labelled synthetic semiconductor AOI images and
wafer maps for teaching, benchmarking false-call ("overkill") reduction, and
testing yield analytics pipelines. Synthetic data does NOT represent actual
fab/OSAT production defect distributions.
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Any
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 640, 640


def _load_font(size: int = 14) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for name in ("DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def render_synthetic_die(
    scenario: str = "reference",
    *,
    brightness_delta: int = 0,
    shift_px: tuple[int, int] = (0, 0),
) -> tuple[Image.Image, list[dict[str, Any]]]:
    """Render a synthetic QFN/SiC packaged die with wire bonds and optional defects."""
    im = Image.new("RGB", (W, H), (18, 24, 38))
    d = ImageDraw.Draw(im)

    # Leadframe outer pads (left, right, top, bottom)
    lead_fingers: list[tuple[int, int, int, int]] = []
    for i in range(4):
        y = 185 + i * 75
        lead_fingers.append((48, y, 108, y + 32))
        lead_fingers.append((532, y, 592, y + 32))
        x = 185 + i * 75
        lead_fingers.append((x, 48, x + 32, 108))
        lead_fingers.append((x, 532, x + 32, 592))
    for lx0, ly0, lx1, ly1 in lead_fingers:
        d.rectangle((lx0, ly0, lx1, ly1), fill=(165, 175, 190), outline=(95, 105, 120), width=2)

    # Die attach pad & silicon/SiC die
    d.rectangle((140, 140, 500, 500), fill=(36, 48, 70), outline=(120, 140, 165), width=3)
    d.rectangle((170, 170, 470, 470), fill=(52, 74, 110), outline=(145, 175, 220), width=2)

    # Subtle active circuit grid on die
    for gx in range(205, 440, 38):
        d.line((gx, 200, gx, 440), fill=(64, 90, 132), width=1)
    for gy in range(200, 440, 38):
        d.line((205, gy, 440, gy), fill=(64, 90, 132), width=1)

    # Bond pads on die perimeter & gold wire bonds
    wire_pairs = []
    for i in range(4):
        y = 195 + i * 75
        wire_pairs.append(((182, y + 6), (108, y + 16)))   # left
        wire_pairs.append(((458, y + 6), (532, y + 16)))   # right
        x = 195 + i * 75
        wire_pairs.append(((x + 6, 182), (x + 16, 108)))   # top
        wire_pairs.append(((x + 6, 458), (x + 16, 532)))   # bottom

    defects: list[dict[str, Any]] = []
    for idx, (p_die, p_lead) in enumerate(wire_pairs):
        d.rectangle((p_die[0] - 7, p_die[1] - 7, p_die[0] + 7, p_die[1] + 7), fill=(235, 195, 75))
        if scenario in ("inspection_demo", "broken_wire") and idx == 3:
            # Broken/missing wire bond on right side
            mid = ((p_die[0] + p_lead[0]) // 2 - 8, (p_die[1] + p_lead[1]) // 2 + 10)
            d.line([p_die, mid], fill=(245, 200, 70), width=3)
            defects.append({
                "defect_type": "broken_wire_bond",
                "x": min(p_die[0], p_lead[0]) - 10,
                "y": min(p_die[1], p_lead[1]) - 15,
                "width": abs(p_lead[0] - p_die[0]) + 20,
                "height": 34,
                "is_real_defect": True,
            })
            continue
        d.line([p_die, p_lead], fill=(245, 200, 70), width=3)

    if scenario in ("inspection_demo", "surface_scratch", "rotation_scratch"):
        d.line([(245, 250), (385, 365)], fill=(235, 242, 255), width=4)
        d.line([(248, 253), (388, 368)], fill=(25, 35, 55), width=2)
        defects.append({
            "defect_type": "die_surface_scratch",
            "x": 238, "y": 244, "width": 156, "height": 130, "is_real_defect": True,
        })

    if scenario in ("inspection_demo", "solder_bridge"):
        d.ellipse((150, 260, 178, 345), fill=(210, 218, 228), outline=(245, 140, 140), width=2)
        defects.append({
            "defect_type": "solder_bridge_contamination",
            "x": 146, "y": 256, "width": 36, "height": 94, "is_real_defect": True,
        })

    if scenario == "edge_chipping":
        d.polygon([(470, 390), (435, 435), (470, 470)], fill=(18, 24, 38))
        defects.append({
            "defect_type": "die_edge_chipping",
            "x": 430, "y": 385, "width": 46, "height": 90, "is_real_defect": True,
        })

    if scenario == "dust_overkill":
        # Tiny harmless specular dust fleck (tests overkill/false-call filtering)
        d.ellipse((318, 318, 325, 325), fill=(215, 225, 240))

    d.text((16, 12), "SILICONSIGHT | SYNTHETIC OSAT DIE AOI", fill=(196, 181, 253), font=_load_font(14))
    d.text((16, H - 24), "SYNTHETIC DEMO ONLY - not real fab imagery", fill=(148, 163, 184), font=_load_font(12))

    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    if shift_px != (0, 0):
        m = np.float32([[1, 0, shift_px[0]], [0, 1, shift_px[1]]])
        arr = cv2.warpAffine(arr, m, (W, H), borderMode=cv2.BORDER_REPLICATE)
    if brightness_delta != 0:
        arr = np.clip(arr.astype(np.int16) + brightness_delta, 0, 255).astype(np.uint8)

    return Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGR2RGB)), defects


def generate_synthetic_wafer_map(pattern: str = "center", size: int = 32, seed: int = 42) -> np.ndarray:
    """Generate a synthetic binary wafer defect map (0=pass, 1=fail, -1=outside_wafer)."""
    rng = np.random.default_rng(seed)
    yy, xx = np.ogrid[:size, :size]
    center = (size - 1) / 2.0
    dist = np.sqrt((xx - center) ** 2 + (yy - center) ** 2)
    radius = size / 2.0 - 0.5
    wafer = np.where(dist <= radius, 0, -1)

    if pattern == "center":
        mask = (dist <= radius * 0.35) & (rng.random((size, size)) < 0.72)
    elif pattern == "edge_ring":
        mask = (dist >= radius * 0.78) & (dist <= radius) & (rng.random((size, size)) < 0.65)
    elif pattern == "scratch":
        mask = (np.abs((yy - center) - 0.7 * (xx - center)) < 1.3) & (dist <= radius) & (rng.random((size, size)) < 0.80)
    else:
        mask = (dist <= radius) & (rng.random((size, size)) < 0.03)

    wafer = np.where((wafer == 0) & mask, 1, wafer)
    return wafer.astype(np.int32)


def generate_sample_and_synthetic_dataset(root_dir: Path) -> dict[str, Any]:
    sample_dir = root_dir / "common" / "data" / "sample"
    synth_dir = sample_dir / "synthetic_dataset"
    wafer_dir = sample_dir / "wafer_maps"
    ann_dir = root_dir / "common" / "data" / "annotations"
    for d in (sample_dir, synth_dir, wafer_dir, ann_dir):
        d.mkdir(parents=True, exist_ok=True)

    ref_im, _ = render_synthetic_die("reference")
    insp_im, _ = render_synthetic_die("inspection_demo")
    ref_im.save(sample_dir / "reference_die.png")
    insp_im.save(sample_dir / "inspection_die.png")

    scenarios = [
        ("die_01_normal", "reference", 0, (0, 0), "normal", "no", "train"),
        ("die_02_broken_wire", "broken_wire", 0, (0, 0), "broken_wire_bond", "yes", "train"),
        ("die_03_surface_scratch", "surface_scratch", 0, (0, 0), "die_surface_scratch", "yes", "val"),
        ("die_04_solder_bridge", "solder_bridge", 0, (0, 0), "solder_bridge_contamination", "yes", "val"),
        ("die_05_lighting_overkill", "reference", 24, (0, 0), "harmless_lighting_overkill", "no", "test"),
        ("die_06_rotation_shift", "surface_scratch", 0, (8, -6), "scratch_with_die_shift", "yes", "test"),
        ("die_07_edge_chipping", "edge_chipping", 0, (0, 0), "die_edge_chipping", "yes", "test"),
        ("die_08_dust_overkill", "dust_overkill", 0, (0, 0), "harmless_dust_overkill", "no", "test"),
    ]

    manifest_rows = []
    ann_rows = []
    for pair_id, scen, b_delta, shift, defect_cat, is_real, split in scenarios:
        im, defects = render_synthetic_die(scen, brightness_delta=b_delta, shift_px=shift)
        rel_path = f"common/data/sample/synthetic_dataset/{pair_id}.png"
        im.save(root_dir / rel_path)
        manifest_rows.append([
            pair_id, "SYNTH-OSAT-01", "common/data/sample/reference_die.png", rel_path,
            f"brightness={b_delta},shift={shift}", defect_cat, is_real, "MIT", split,
        ])
        for idx, df in enumerate(defects, start=1):
            ann_rows.append([
                pair_id, rel_path, f"{pair_id}_d{idx:02d}",
                df["x"], df["y"], df["width"], df["height"], df["defect_type"], "yes",
            ])

    manifest_path = ann_dir / "synthetic_manifest.csv"
    with manifest_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pair_id", "osat_site_id", "reference_path", "inspection_path", "capture_notes", "defect_category", "is_real_defect", "license", "split"])
        w.writerows(manifest_rows)

    ann_path = ann_dir / "synthetic_annotations.csv"
    with ann_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pair_id", "image_path", "defect_id", "x", "y", "width", "height", "defect_type", "relevant_defect"])
        w.writerows(ann_rows)

    for pat in ("center", "edge_ring", "scratch", "random"):
        wmap = generate_synthetic_wafer_map(pat)
        np.save(wafer_dir / f"wafer_{pat}.npy", wmap)

    return {
        "sample_dir": str(sample_dir),
        "pair_count": len(manifest_rows),
        "annotation_count": len(ann_rows),
        "manifest_path": str(manifest_path),
        "annotations_path": str(ann_path),
    }
