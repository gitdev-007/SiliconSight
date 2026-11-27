"""Mentor Submission Grader & Verification CLI for SiliconSight.

Run this on any mentee branch or Pull Request to test code, verify outputs,
and check whether the mentee filled out their SUBMISSION.md feedback report.

Usage:
    python scripts/grade_submission.py --week 1
    python scripts/grade_submission.py --all
    python scripts/grade_submission.py --week 2 --check-filled
"""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

WEEK_CONFIG = {
    1: {
        "folder": "WEEK_1_FOUNDATIONS_AND_DATA",
        "script": "WEEK_1_FOUNDATIONS_AND_DATA/src/week1_baseline.py",
        "tests": "WEEK_1_FOUNDATIONS_AND_DATA/tests",
    },
    2: {
        "folder": "WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION",
        "script": "WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/src/evaluate_week2.py",
        "tests": "WEEK_2_DEFECT_DETECTION_AND_CLASSIFICATION/tests",
    },
    3: {
        "folder": "WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY",
        "script": "WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/src/week3_yield_and_xai.py",
        "tests": "WEEK_3_YIELD_ANALYTICS_AND_EXPLAINABILITY/tests",
    },
    4: {
        "folder": "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT",
        "script": None,
        "tests": "WEEK_4_INTEGRATION_AND_FINAL_PRODUCT/tests",
    },
}


def _run(cmd: list[str]) -> tuple[int, str]:
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return proc.returncode, (proc.stdout + "\n" + proc.stderr).strip()


def _check_submission_filled(sub_path: Path) -> tuple[bool, str]:
    if not sub_path.exists():
        return False, f"Missing {sub_path.relative_to(ROOT)}"
    text = sub_path.read_text(encoding="utf-8")
    # Count non-empty bullet/table answers
    filled_lines = [
        ln.strip()
        for ln in text.splitlines()
        if ln.strip()
        and not ln.strip().startswith("#")
        and not ln.strip().startswith(">")
        and not ln.strip().startswith("|---")
        and ln.strip() not in ("1.", "2.", "3.", "4.", "-")
        and not ln.strip().endswith(":")
    ]
    if len(filled_lines) < 6:
        return False, "SUBMISSION.md looks mostly blank (mentee feedback not filled yet)."
    return True, "SUBMISSION.md present and populated."


def grade_week(week: int, check_filled: bool) -> bool:
    cfg = WEEK_CONFIG[week]
    print(f"\n=== Grading Week {week}: {cfg['folder']} ===")

    if cfg["script"]:
        rc, out = _run([sys.executable, cfg["script"]])
        status = "PASS" if rc == 0 else "FAIL"
        print(f"  [Script] {cfg['script']} -> {status}")
        if rc != 0:
            print(out)
            return False

    rc_test, out_test = _run([sys.executable, "-m", "pytest", cfg["tests"], "-v"])
    print(f"  [Tests]  {cfg['tests']} -> {'PASS' if rc_test == 0 else 'FAIL'}")
    if rc_test != 0:
        print(out_test)
        return False

    sub_path = ROOT / cfg["folder"] / "SUBMISSION.md"
    if check_filled:
        ok_sub, msg = _check_submission_filled(sub_path)
        print(f"  [Feedback] {msg}")
        if not ok_sub:
            return False
    else:
        print(f"  [Feedback] Template exists: {sub_path.exists()}")

    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Mentor submission grader for SiliconSight")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--week", type=int, choices=[1, 2, 3, 4], help="Week number to grade")
    group.add_argument("--all", action="store_true", help="Grade all 4 weeks")
    parser.add_argument(
        "--check-filled",
        action="store_true",
        help="Fail if SUBMISSION.md has not been filled out by the mentee",
    )
    args = parser.parse_args()

    weeks = [1, 2, 3, 4] if args.all else [args.week]
    all_ok = all(grade_week(w, args.check_filled) for w in weeks)

    if args.all:
        rc_root, out_root = _run([sys.executable, "-m", "pytest", "tests", "-v"])
        print(f"\n=== Core Tests (tests/) -> {'PASS' if rc_root == 0 else 'FAIL'} ===")
        if rc_root != 0:
            print(out_root)
            all_ok = False

    print("\nFINAL VERDICT:", "PASS" if all_ok else "NEEDS REVISION")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
