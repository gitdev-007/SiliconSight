"""RACKSIGHT: WiDS 6.0 Guided Research Prototype for Visual Data-Centre Rack Inspection."""
from .inspection import DifferenceRegion, InspectionResult, inspect_pair
from .detection import DetectionResult, RackComponent, detect_rack_components, draw_detections
from .ocr import OCRLabel, OCRResult, extract_rack_labels
from .anomaly import AnomalyAnalysis, AnomalyFinding, analyze_anomalies
from .config_verifier import ConfigDiscrepancy, ConfigVerificationResult, load_rack_manifest, verify_configuration
from .explainability import RegionExplanation, explain_finding, generate_explanations
from .reporting import (
    build_enterprise_report,
    build_report,
    image_png_bytes,
    report_html_bytes,
    report_json_bytes,
    sha256_image,
)

__version__ = "0.2.0"

__all__ = [
    "DifferenceRegion",
    "InspectionResult",
    "inspect_pair",
    "RackComponent",
    "DetectionResult",
    "detect_rack_components",
    "draw_detections",
    "OCRLabel",
    "OCRResult",
    "extract_rack_labels",
    "AnomalyFinding",
    "AnomalyAnalysis",
    "analyze_anomalies",
    "ConfigDiscrepancy",
    "ConfigVerificationResult",
    "load_rack_manifest",
    "verify_configuration",
    "RegionExplanation",
    "explain_finding",
    "generate_explanations",
    "build_report",
    "build_enterprise_report",
    "report_json_bytes",
    "report_html_bytes",
    "image_png_bytes",
    "sha256_image",
]
