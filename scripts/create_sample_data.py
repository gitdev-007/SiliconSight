"""Generate the bundled synthetic rack images and small labelled dataset in common/data/."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.utilities.synthetic_generator import generate_sample_and_synthetic_dataset  # noqa: E402


def main() -> None:
    info = generate_sample_and_synthetic_dataset(ROOT)
    print(f"Created sample images in: {info['sample_dir']}")
    print(f"Created synthetic dataset ({info['pair_count']} pairs) in: {info['synthetic_dataset_dir']}")
    print(f"Manifest: {info['manifest_path']}")
    print(f"Annotations: {info['annotations_path']}")


if __name__ == "__main__":
    main()
