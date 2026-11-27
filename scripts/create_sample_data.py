"""Generate synthetic OSAT die AOI images, annotations, and wafer maps in common/data/."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.utilities.synthetic_wafer_generator import generate_sample_and_synthetic_dataset  # noqa: E402


def main() -> None:
    info = generate_sample_and_synthetic_dataset(ROOT)
    print(f"Created sample die images in: {info['sample_dir']}")
    print(f"Created synthetic OSAT dataset ({info['pair_count']} pairs, {info['annotation_count']} defect boxes)")
    print(f"Manifest: {info['manifest_path']}")


if __name__ == "__main__":
    main()
