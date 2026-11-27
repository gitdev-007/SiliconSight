"""RACKSIGHT Enterprise Visual Rack Inspection Platform (Week 4 Final Application)."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import cv2
import numpy as np
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
COMMON = ROOT / "common"
WEEK4_SRC = ROOT / "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT" / "src"
for p in (str(ROOT), str(COMMON), str(WEEK4_SRC)):
    if p not in sys.path:
        sys.path.insert(0, p)

from racksight.config_verifier import load_rack_manifest  # noqa: E402
from racksight.reporting import image_png_bytes  # noqa: E402
from week4_pipeline import run_end_to_end_inspection  # noqa: E402

SAMPLE_DIR = ROOT / "common" / "data" / "sample"
SYNTH_DIR = SAMPLE_DIR / "synthetic_dataset"
DEFAULT_MANIFEST = ROOT / "common" / "config" / "rack_manifest.example.json"

st.set_page_config(
    page_title="RACKSIGHT | Enterprise Infrastructure Visual Inspection",
    page_icon="🖥️",
    layout="wide",
)

# Dark Navy & Violet Enterprise Theme
st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(180deg, #070b18 0%, #0d1326 100%);
        color: #e2e8f0;
      }
      [data-testid="stSidebar"] {
        background-color: #0b1021;
        border-right: 1px solid #2e1065;
      }
      .racksight-banner {
        background: linear-gradient(90deg, #1e1b4b 0%, #311042 100%);
        border: 1px solid #6d28d9;
        border-radius: 12px;
        padding: 18px 24px;
        margin-bottom: 18px;
      }
      .racksight-banner h1 {
        margin: 0;
        color: #f5f3ff;
        font-size: 1.9rem;
        letter-spacing: 0.04em;
      }
      .racksight-banner p {
        margin: 4px 0 0 0;
        color: #c4b5fd;
        font-size: 0.95rem;
      }
      .sev-high { color: #f87171; font-weight: 700; }
      .sev-medium { color: #fbbf24; font-weight: 700; }
      .sev-low { color: #34d399; font-weight: 700; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="racksight-banner">
      <h1>RACKSIGHT · Visual Infrastructure Inspection</h1>
      <p>WiDS 6.0 Research Prototype · Alignment, Component Detection, OCR, Anomaly Scoring & Configuration Verification</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.warning(
    "Epistemic Scope Notice: RACKSIGHT analyses visible image evidence only. "
    "It does NOT verify electrical continuity, cable pinout, network link status, or internal hardware health."
)

if "inspection_history" not in st.session_state:
    st.session_state["inspection_history"] = []


def _decode_upload(uploaded) -> np.ndarray:
    arr = np.frombuffer(uploaded.getvalue(), dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Could not decode uploaded image: {uploaded.name}")
    return img


with st.sidebar:
    st.header("Inspection Controls")
    source_mode = st.radio(
        "Input Source",
        ["Bundled Demo Pair", "Synthetic Benchmark Pair", "Upload Custom Images"],
        index=0,
    )
    threshold = st.slider("SSIM Difference Threshold", 10, 100, 38, 1)
    min_area = st.slider("Minimum Region Area (px)", 25, 3000, 180, 25)
    align_images = st.checkbox("Automatic ORB Alignment", value=True)
    normalize_lighting = st.checkbox("CLAHE Illumination Normalization", value=False)
    prefer_ext_ocr = st.checkbox("Use External Tesseract OCR (if installed)", value=False)
    st.divider()
    manifest_file = st.file_uploader("Optional Rack Manifest JSON", type=["json"], key="manifest_json")

reference = observed = None
pair_label = "custom_upload"

if source_mode == "Bundled Demo Pair":
    ref_p = SAMPLE_DIR / "reference_rack.png"
    obs_p = SAMPLE_DIR / "inspection_rack.png"
    if ref_p.exists() and obs_p.exists():
        reference = cv2.imread(str(ref_p))
        observed = cv2.imread(str(obs_p))
        pair_label = "bundled_demo"
    else:
        st.error("Bundled sample images not found. Run `python scripts/create_sample_data.py`.")
elif source_mode == "Synthetic Benchmark Pair":
    ref_p = SAMPLE_DIR / "reference_rack.png"
    synth_files = sorted(SYNTH_DIR.glob("*.png")) if SYNTH_DIR.exists() else []
    if ref_p.exists() and synth_files:
        selected = st.selectbox("Select Synthetic Scenario", [f.name for f in synth_files])
        reference = cv2.imread(str(ref_p))
        observed = cv2.imread(str(SYNTH_DIR / selected))
        pair_label = selected
    else:
        st.error("Synthetic dataset not found. Run `python scripts/create_sample_data.py`.")
else:
    up1, up2 = st.columns(2)
    with up1:
        f_ref = st.file_uploader("Upload Reference Rack Image", type=["png", "jpg", "jpeg", "webp"], key="ref_up")
    with up2:
        f_obs = st.file_uploader("Upload Inspection Rack Image", type=["png", "jpg", "jpeg", "webp"], key="obs_up")
    if f_ref and f_obs:
        try:
            reference = _decode_upload(f_ref)
            observed = _decode_upload(f_obs)
            pair_label = f"{f_ref.name} vs {f_obs.name}"
        except ValueError as exc:
            st.error(str(exc))

manifest_data = load_rack_manifest(DEFAULT_MANIFEST) if DEFAULT_MANIFEST.exists() else None
if manifest_file is not None:
    try:
        manifest_data = json.loads(manifest_file.getvalue().decode("utf-8"))
    except Exception as exc:
        st.sidebar.error(f"Invalid manifest JSON: {exc}")

if reference is not None and observed is not None:
    p1, p2 = st.columns(2)
    with p1:
        st.image(cv2.cvtColor(reference, cv2.COLOR_BGR2RGB), caption="Reference Rack Image", use_container_width=True)
    with p2:
        st.image(cv2.cvtColor(observed, cv2.COLOR_BGR2RGB), caption="Inspection Rack Image", use_container_width=True)

    if st.button("Run Full Inspection Pipeline", type="primary", use_container_width=True):
        with st.spinner("Running alignment, SSIM, component detection, OCR, anomaly & config verification..."):
            output = run_end_to_end_inspection(
                reference,
                observed,
                manifest=manifest_data,
                difference_threshold=threshold,
                min_region_area=min_area,
                align=align_images,
                normalize_lighting=normalize_lighting,
                prefer_external_ocr=prefer_ext_ocr,
            )
            st.session_state["week4_output"] = output
            st.session_state["inspection_history"].insert(
                0,
                {
                    "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                    "scenario": pair_label,
                    "ssim": round(output["inspection"].ssim_score, 4),
                    "anomaly_score": output["anomaly"].overall_anomaly_score,
                    "findings": len(output["anomaly"].findings),
                    "compliance": output["config_verification"].compliance_ratio if output["config_verification"] else "N/A",
                    "latency_ms": output["report"]["timings_ms"]["total_pipeline_ms"],
                },
            )

if "week4_output" in st.session_state:
    out = st.session_state["week4_output"]
    insp = out["inspection"]
    det = out["detection"]
    ocr = out["ocr"]
    anom = out["anomaly"]
    cfg = out["config_verification"]
    exps = out["explanations"]
    report = out["report"]

    st.divider()
    st.subheader("Executive Inspection Dashboard")
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("SSIM Similarity", f"{insp.ssim_score:.3f}")
    k2.metric("Anomaly Score", f"{anom.overall_anomaly_score:.3f}")
    k3.metric("Flagged Findings", str(len(anom.findings)))
    k4.metric("Manifest Compliance", f"{cfg.compliance_ratio * 100:.0f}%" if cfg else "N/A")
    k5.metric("Pipeline Latency", f"{report['timings_ms']['total_pipeline_ms']:.1f} ms")
    st.caption(f"Alignment: `{insp.alignment_method}` | Detector: `{det.detector_backend}` | OCR: `{ocr.engine_used}`")

    tab_vis, tab_det, tab_anom, tab_cfg, tab_hist, tab_exp = st.tabs(
        [
            "Before & After Visuals",
            "Components & OCR",
            "Anomaly & XAI",
            "Config Verification",
            "Inspection History",
            "Export Reports",
        ]
    )

    with tab_vis:
        v1, v2 = st.columns(2)
        with v1:
            st.image(cv2.cvtColor(out["side_by_side"], cv2.COLOR_BGR2RGB), caption="Before vs. After Flagged Regions", use_container_width=True)
        with v2:
            st.image(cv2.cvtColor(out["heatmap_overlay"], cv2.COLOR_BGR2RGB), caption="SSIM Difference Heatmap Overlay", use_container_width=True)

    with tab_det:
        d1, d2 = st.columns([3, 2])
        with d1:
            st.image(cv2.cvtColor(det.annotated_image, cv2.COLOR_BGR2RGB), caption="Detected Rack Components & Cables", use_container_width=True)
        with d2:
            st.markdown("**Detected Components**")
            st.dataframe([c.to_dict() for c in det.components], use_container_width=True, hide_index=True)
            st.markdown("**Extracted OCR Labels**")
            st.dataframe([l.to_dict() for l in ocr.labels], use_container_width=True, hide_index=True)

    with tab_anom:
        st.markdown(f"**Overall Status:** `{anom.status}`")
        if anom.findings:
            st.dataframe([f.to_dict() for f in anom.findings], use_container_width=True, hide_index=True)
            st.markdown("**Explainable AI (XAI) Region Evidence & Uncertainty**")
            st.dataframe([e.to_dict() for e in exps], use_container_width=True, hide_index=True)
        else:
            st.success("No anomaly regions exceeded current thresholds.")

    with tab_cfg:
        if cfg:
            c1, c2 = st.columns(2)
            with c1:
                st.write("**Missing Expected Assets:**", cfg.missing_assets or "None")
                st.write("**Unexpected Labels:**", cfg.unexpected_assets or "None")
            with c2:
                st.write("**Unverified States (Visual Only):**")
                for u in cfg.unknown_states:
                    st.write(f"- {u}")
            if cfg.discrepancies:
                st.dataframe([d.to_dict() for d in cfg.discrepancies], use_container_width=True, hide_index=True)
        else:
            st.info("No rack manifest loaded.")

    with tab_hist:
        st.dataframe(st.session_state["inspection_history"], use_container_width=True, hide_index=True)

    with tab_exp:
        e1, e2, e3 = st.columns(3)
        with e1:
            st.download_button(
                "Download JSON Report",
                out["json_bytes"],
                file_name="racksight_enterprise_report.json",
                mime="application/json",
                use_container_width=True,
            )
        with e2:
            st.download_button(
                "Download HTML Report (Print to PDF)",
                out["html_bytes"],
                file_name="racksight_enterprise_report.html",
                mime="text/html",
                use_container_width=True,
            )
        with e3:
            st.download_button(
                "Download Annotated PNG",
                image_png_bytes(insp.annotated_observed),
                file_name="racksight_annotated.png",
                mime="image/png",
                use_container_width=True,
            )
        with st.expander("Preview Full JSON Payload"):
            st.json(report)
else:
    st.info("Select an image source in the sidebar and click **Run Full Inspection Pipeline**.")
