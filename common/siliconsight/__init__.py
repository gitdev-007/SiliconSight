"""SiliconSight: AI-Driven Defect Inspection and Yield Analytics for Semiconductor Packaging (OSAT)."""
from .defect_classifier import ClassifiedDefect, DefectClassificationSummary, classify_defects
from .explainability import DefectExplanation, explain_defect, generate_defect_explanations
from .inspection import DefectRegion, DieInspectionResult, inspect_die_pair
from .reporting import build_report, image_png_bytes, report_html_bytes, report_json_bytes, sha256_image
from .wafer_analytics import WaferYieldAnalysis, analyze_wafer_map

__version__ = "0.1.0"

__all__ = [
    "DefectRegion",
    "DieInspectionResult",
    "inspect_die_pair",
    "ClassifiedDefect",
    "DefectClassificationSummary",
    "classify_defects",
    "WaferYieldAnalysis",
    "analyze_wafer_map",
    "DefectExplanation",
    "explain_defect",
    "generate_defect_explanations",
    "build_report",
    "report_json_bytes",
    "report_html_bytes",
    "image_png_bytes",
    "sha256_image",
]
