# Dataset collection and annotation plan

## Important reality

There is no data-centre-specific labelled dataset bundled with this repository. The included sample pair is synthetic. Students must build a small, permissioned dataset or clearly label a synthetic benchmark.

## Preferred data sources (in order)

1. **Synthetic rack images:** Use the bundled generator and create controlled changes. Best for testing the pipeline and teaching the concepts.
2. **Consented laboratory/mock rack images:** Photograph a lab rack or a mock server cabinet with written permission.
3. **Partner-provided data-centre images:** Only after a written data-sharing agreement and security review.
4. **Public datasets:** Check individual image and annotation licences before downloading, modifying or redistributing.

Open Images is a broad object-detection dataset, not a dedicated data-centre-rack inspection dataset. Its image and annotation licensing terms differ; verify the licence for every asset before use. See `docs/RESOURCES.md`.

## Capture protocol

- Capture the same rack face from a fixed marked position.
- Record camera model, lens, distance, angle, resolution, lighting and timestamp.
- Use consistent exposure and white balance when possible.
- Capture an approved/reference state and one or more inspection states.
- If a change is introduced for testing, record exactly what changed and where.
- Never photograph or publish production infrastructure without explicit permission.

## Data manifest fields

Use `data/templates/manifest_template.csv`.

Minimum fields: pair_id, site_or_mock_id, rack_id (pseudonymised), reference_path, inspection_path, capture_time, camera_id, lighting_notes, change_type, ground_truth_source, permission_status, licence, train_val_test_split.

## Annotation fields

Use `data/templates/annotations_template.csv`.

Record image path, region bounding box, change type, relevance, annotator, confidence and notes. Double-annotate a subset and resolve disagreements.

## Privacy and security

Before sharing any image, remove or obscure customer names, logos if restricted, serial numbers, asset tags, QR codes, IP addresses, network diagrams and other sensitive facility information. Public GitHub repositories must contain only synthetic or explicitly approved de-identified images.
