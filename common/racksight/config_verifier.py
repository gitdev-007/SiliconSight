"""Reference configuration verification for RACKSIGHT.

Compares observed component detections and OCR-extracted labels against an
expected rack manifest JSON file.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Any

from .detection import DetectionResult
from .ocr import OCRResult


@dataclass
class ExpectedAsset:
    asset_id: str
    component_type: str
    rack_unit: str
    required: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ConfigDiscrepancy:
    discrepancy_type: str
    asset_id: str
    expected: str
    observed: str
    severity: str
    explanation: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ConfigVerificationResult:
    rack_id: str
    total_expected: int
    matched_count: int
    missing_assets: list[str]
    unexpected_assets: list[str]
    discrepancies: list[ConfigDiscrepancy]
    compliance_ratio: float
    unknown_states: list[str]

    def summary(self) -> dict[str, Any]:
        return {
            "rack_id": self.rack_id,
            "total_expected": self.total_expected,
            "matched_count": self.matched_count,
            "missing_assets": self.missing_assets,
            "unexpected_assets": self.unexpected_assets,
            "compliance_ratio": round(float(self.compliance_ratio), 4),
            "discrepancies": [d.to_dict() for d in self.discrepancies],
            "unknown_states": self.unknown_states,
        }


def load_rack_manifest(path: str | Path) -> dict[str, Any]:
    """Load a rack manifest JSON file."""
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def verify_configuration(
    manifest: dict[str, Any],
    detection_result: DetectionResult,
    ocr_result: OCRResult,
) -> ConfigVerificationResult:
    """Compare OCR-extracted labels and detected components against a reference manifest."""
    rack_id = str(manifest.get("rack_id", "UNKNOWN-RACK"))
    expected_raw = manifest.get("expected_components", [])
    expected_assets = [
        ExpectedAsset(
            asset_id=str(item["asset_id"]),
            component_type=str(item.get("component_type", "unknown")),
            rack_unit=str(item.get("rack_unit", "unknown")),
            required=bool(item.get("required", True)),
        )
        for item in expected_raw
    ]

    observed_texts = {lbl.text.strip().upper(): lbl for lbl in ocr_result.labels if lbl.text.strip()}
    expected_ids = {a.asset_id.strip().upper() for a in expected_assets}

    matched = 0
    missing: list[str] = []
    discrepancies: list[ConfigDiscrepancy] = []

    for asset in expected_assets:
        key = asset.asset_id.strip().upper()
        if key in observed_texts:
            matched += 1
        else:
            missing.append(asset.asset_id)
            discrepancies.append(
                ConfigDiscrepancy(
                    discrepancy_type="missing_expected_asset",
                    asset_id=asset.asset_id,
                    expected=f"{asset.component_type} @ {asset.rack_unit}",
                    observed="not_detected_by_ocr",
                    severity="high" if asset.required else "medium",
                    explanation=f"Expected label '{asset.asset_id}' was not observed in the inspection image.",
                )
            )

    unexpected: list[str] = []
    ignored_tokens = {"EMPTY SLOT"}
    for text_key, lbl in observed_texts.items():
        if text_key in ignored_tokens:
            continue
        if text_key not in expected_ids:
            unexpected.append(lbl.text)
            discrepancies.append(
                ConfigDiscrepancy(
                    discrepancy_type="unexpected_or_mismatched_label",
                    asset_id=lbl.text,
                    expected="not_in_manifest",
                    observed=f"detected_at_y={lbl.y}",
                    severity="medium",
                    explanation=f"Observed label '{lbl.text}' is not listed in the reference manifest.",
                )
            )

    for comp in detection_result.components:
        if comp.label == "unexpected_device":
            discrepancies.append(
                ConfigDiscrepancy(
                    discrepancy_type="unexpected_hardware_region",
                    asset_id=comp.component_id,
                    expected="none",
                    observed=f"bbox=({comp.x},{comp.y},{comp.width},{comp.height})",
                    severity="high",
                    explanation="Visual detector flagged an uncatalogued module region.",
                )
            )

    total = len(expected_assets)
    compliance = (matched / float(total)) if total > 0 else 1.0

    return ConfigVerificationResult(
        rack_id=rack_id,
        total_expected=total,
        matched_count=matched,
        missing_assets=missing,
        unexpected_assets=unexpected,
        discrepancies=discrepancies,
        compliance_ratio=round(compliance, 4),
        unknown_states=[
            "electrical_continuity: unknown (visual inspection only)",
            "network_link_status: unknown (visual inspection only)",
            "internal_equipment_health: unknown (visual inspection only)",
        ],
    )
