# Data Folder (`common/data/`)

- `sample/`: synthetic rack images (`reference_rack.png`, `inspection_rack.png`) and `synthetic_dataset/` created by `scripts/create_sample_data.py`.
- `annotations/`: CSV templates (`manifest_template.csv`, `annotations_template.csv`) and generated synthetic ground-truth (`synthetic_manifest.csv`, `synthetic_annotations.csv`).
- `raw/` and `processed/`: empty folders for locally stored data; intentionally git-ignored for private data.

> **Disclaimer:** Synthetic images are included for teaching and pipeline verification only. They do **not** represent real data-centre failure conditions. Never commit confidential facility images to a public repository.
