"""Root Streamlit launcher for RACKSIGHT.

Delegates directly to the Week 4 integrated enterprise application so both
`streamlit run app.py` and `streamlit run WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/final_application/app.py`
work seamlessly.
"""
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
COMMON = ROOT / "common"
if str(COMMON) not in sys.path:
    sys.path.insert(0, str(COMMON))

APP_PATH = ROOT / "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT" / "final_application" / "app.py"
runpy.run_path(str(APP_PATH), run_name="__main__")
