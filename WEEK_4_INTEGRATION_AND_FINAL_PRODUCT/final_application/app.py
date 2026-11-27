"""SiliconSight Enterprise OSAT Defect Inspection & Yield Analytics App."""
from __future__ import annotations

from datetime import datetime, timezone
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

from siliconsight.reporting import image_png_bytes  # noqa: E402
from week4_pipeline import run_end_to_end_inspection  # noqa: E402

SAMPLE_DIR = ROOT / "common" / "data" / "sample"
SYNTH_DIR = SAMPLE_DIR / "synthetic_dataset"
WAFER_DIR = SAMPLE_DIR / "wafer_maps"

st.set_page_config(page_title="SiliconSight | OSAT AOI & Yield Analytics", page_icon="🔬", layout="wide")

st.markdown(
    """
    <style>
      .stApp { background: linear-gradient(180deg, #070b18 0%, #0d1326 100%); color: #e2e8f0; }
      [data-testid="stSidebar"] { background-color: #0b1021; border-right: 1px solid #2e1065; }
      .ss-banner {
        background: linear-gradient(90deg, #1e1b4b 0%, #311042 100%);
        border: 1px solid #6d28d9; border-radius: 12px; padding: 18px 24px; margin-bottom: 18px;
      }
      .ss-banner h1 { margin: 0; color: #f5f3ff; font-size: 1.9rem; }
      .ss-banner p { margin: 4px 0 0 0; color: #c4b5fd; font-size: 0.95rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="ss-banner">
      <h1>SiliconSight · Semiconductor AOI & Yield Analytics</h1>
      <p>WiDS 6.0 Research Prototype · Die & Wire-Bond Defect Classification, Overkill Filtering, Wafer-Map Yield & XAI</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.warning(
    "Epistemic Boundary: Optical AOI flags candidate surface/packaging anomalies for engineering review. "
    "It does NOT replace electrical parametric, continuity, or burn-in testing."
)

if "ss_history" not in st.session_state:
    st.session_state["ss_history"] = []


def _decode_upload(uploaded) -> np.ndarray:
    arr = np.frombuffer(uploaded.getvalue(), dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Could not decode {uploaded.name}")
    return img


with st.sidebar:
    st.header("AOI & Yield Controls")
    source_mode = st.radio("Die Image Source", ["Bundled Demo Die", "Synthetic OSAT Benchmark", "Upload Custom Die Images"], index=0)
    threshold = st.slider("SSIM Difference Threshold", 10, 100, 35, 1)
    min_area = st.slider("Minimum Defect Area (px)", 20, 1000, 90, 10)
    align_images = st.checkbox("Automatic ORB Die Alignment", value=True)
    normalize_lighting = st.checkbox("CLAHE Illumination Normalization", value=True)
    filter_overkill = st.checkbox("Filter AOI Overkill (False Calls)", value=True)
    wafer_choice = st.selectbox("Lot Wafer Map", ["wafer_center.npy", "wafer_edge_ring.npy", "wafer_scratch.npy", "wafer_random.npy"])

reference = observed = None
scenario_label = "custom"
if source_mode == "Bundled Demo Die":
    ref_p, obs_p = SAMPLE_DIR / "reference_die.png", SAMPLE_DIR / "inspection_die.png"
    if ref_p.exists() and obs_p.exists():
        reference, observed = cv2.imread(str(ref_p)), cv2.imread(str(obs_p))
        scenario_label = "bundled_demo_die"
elif source_mode == "Synthetic OSAT Benchmark":
    ref_p = SAMPLE_DIR / "reference_die.png"
    files = sorted(SYNTH_DIR.glob("*.png")) if SYNTH_DIR.exists() else []
    if ref_p.exists() and files:
        sel = st.selectbox("Select Synthetic Die Scenario", [f.name for f in files])
        reference, observed = cv2.imread(str(ref_p)), cv2.imread(str(SYNTH_DIR / sel))
        scenario_label = sel
else:
    c1, c2 = st.columns(2)
    with c1:
        f_ref = st.file_uploader("Upload Golden Reference Die", type=["png", "jpg", "jpeg"], key="ref_die")
    with c2:
        f_obs = st.file_uploader("Upload Inspected Die", type=["png", "jpg", "jpeg"], key="obs_die")
    if f_ref and f_obs:
        reference, observed = _decode_upload(f_ref), _decode_upload(f_obs)
        scenario_label = f_obs.name

wafer_map = np.load(WAFER_DIR / wafer_choice) if (WAFER_DIR / wafer_choice).exists() else None

if reference is not None and observed is not None:
    p1, p2 = st.columns(2)
    with p1:
        st.image(cv2.cvtColor(reference, cv2.COLOR_BGR2RGB), caption="Golden Reference Die", use_container_width=True)
    with p2:
        st.image(cv2.cvtColor(observed, cv2.COLOR_BGR2RGB), caption="Inspected Die", use_container_width=True)

    if st.button("Run AOI & Yield Inspection", type="primary", use_container_width=True):
        out = run_end_to_end_inspection(
            reference, observed, wafer_map=wafer_map,
            difference_threshold=threshold, min_region_area=min_area,
            align=align_images, normalize_lighting=normalize_lighting, filter_overkill=filter_overkill,
        )
        st.session_state["ss_output"] = out
        st.session_state["ss_history"].insert(0, {
            "timestamp_utc": datetime.now(timezone.utc).strftime("%H:%M:%S"),
            "scenario": scenario_label,
            "ssim": round(out["inspection"].ssim_score, 4),
            "true_defects": len(out["classification"].true_defects),
            "overkill_filtered": len(out["classification"].filtered_overkill),
            "status": out["classification"].overall_pass_fail,
            "latency_ms": out["report"]["timings_ms"]["total_pipeline_ms"],
        })

if "ss_output" in st.session_state:
    out = st.session_state["ss_output"]
    insp, cls, wy, exps = out["inspection"], out["classification"], out["wafer_yield"], out["explanations"]

    st.divider()
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("SSIM Similarity", f"{insp.ssim_score:.3f}")
    k2.metric("True Defects", str(len(cls.true_defects)))
    k3.metric("Overkill Filtered", str(len(cls.filtered_overkill)))
    k4.metric("Lot Wafer Yield", f"{wy.yield_percent:.1f}%" if wy else "N/A")
    k5.metric("Latency", f"{out['report']['timings_ms']['total_pipeline_ms']:.1f} ms")

    t1, t2, t3, t4, t5 = st.tabs(["Before & After AOI", "Defects & XAI", "Wafer-Map Yield", "Inspection History", "Export Reports"])
    with t1:
        v1, v2 = st.columns(2)
        with v1:
            st.image(cv2.cvtColor(out["side_by_side"], cv2.COLOR_BGR2RGB), caption="Golden vs. Classified Defects", use_container_width=True)
        with v2:
            st.image(cv2.cvtColor(insp.heatmap, cv2.COLOR_BGR2RGB), caption="SSIM Difference Heatmap", use_container_width=True)
    with t2:
        st.write(f"**Status:** `{cls.overall_pass_fail}`")
        st.dataframe([d.to_dict() for d in cls.true_defects + cls.filtered_overkill], use_container_width=True, hide_index=True)
        st.markdown("**XAI Local Evidence & Uncertainty**")
        st.dataframe([e.to_dict() for e in exps], use_container_width=True, hide_index=True)
    with t3:
        if wy and wafer_map is not None:
            w1, w2 = st.columns([1, 1])
            with w1:
                # Render crisp color-coded wafer map via OpenCV (0=pass green, 1=fail red, -1=outside navy)
                vis = np.full((*wafer_map.shape, 3), (15, 23, 42), dtype=np.uint8)
                vis[wafer_map == 0] = (52, 211, 153)
                vis[wafer_map == 1] = (239, 68, 68)
                vis_large = cv2.resize(vis, (384, 384), interpolation=cv2.INTER_NEAREST)
                st.image(vis_large, caption=f"{wafer_choice} ({wy.dominant_pattern}) — Green: Pass | Red: Fail", use_container_width=True)
            with w2:
                st.json(wy.to_dict())
    with t4:
        st.dataframe(st.session_state["ss_history"], use_container_width=True, hide_index=True)
    with t5:
        e1, e2, e3 = st.columns(3)
        with e1:
            st.download_button("Download JSON Report", out["json_bytes"], file_name="siliconsight_report.json", mime="application/json", use_container_width=True)
        with e2:
            st.download_button("Download HTML Report (Print to PDF)", out["html_bytes"], file_name="siliconsight_report.html", mime="text/html", use_container_width=True)
        with e3:
            st.download_button("Download Annotated Die PNG", image_png_bytes(cls.annotated_image), file_name="siliconsight_annotated.png", mime="image/png", use_container_width=True)
