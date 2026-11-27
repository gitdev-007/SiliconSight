# Safety, scope and limitations

## What RACKSIGHT v0.1 can do

- Compare two images.
- Attempt approximate image alignment.
- Compute SSIM and a visual-difference heatmap.
- Highlight candidate image regions.
- Export a structured report and annotated image.

## What RACKSIGHT v0.1 cannot establish

- Whether a cable is electrically continuous.
- Whether a cable is connected to the correct live network port.
- Whether a server is functioning correctly.
- Whether an LED state is abnormal without a known device-specific specification and validated camera setup.
- Temperature, voltage, power, link status or hidden component state.
- Whether a data centre is safe, operationally healthy or ready for service.

## Why visual changes can be misleading

Lighting, reflections, camera position, focus, exposure, display changes, dust and normal maintenance can all produce image differences. Some faults are invisible in a photograph.

## Required human review

Every candidate region must be reviewed by a qualified operator. A production system would need controlled imaging, a validated dataset, a defined operational procedure, integration with inventory/DCIM/network systems and appropriate physical or electronic tests.

## Safe demonstration

Use the bundled synthetic images or a mock rack. Do not plug, unplug, move or touch live data-centre equipment. Do not use this prototype to guide live maintenance or safety decisions.
