# Energy-Based Transformer for Remote Sensing Retrieval

> Public repository scaffold for a submitted research project. The full training code, preprocessing scripts, trained model checkpoints, and reproducibility package will be released after acceptance of the associated research paper.

This project investigates an energy-based transformer framework for field-scale retrieval of wheat biophysical and soil variables from multimodal remote sensing observations. The work combines Sentinel-1 SAR, Sentinel-2 optical features, and field survey measurements to estimate variables such as soil moisture, leaf area index, and plant height.

The repository is currently structured as a professional preview of the research software. It documents the modeling design, expected data format, planned reproducibility workflow, and representative figures, while keeping the complete implementation private during peer review.

## Research Focus

The central idea is to move beyond standard regression-only retrieval models by learning a compatibility function between remote sensing observations and target variable states. The model assigns lower energy to physically and statistically consistent observation-target tuples and higher energy to mismatched or corrupted tuples.

The proposed system includes:

- multimodal temporal feature processing for Sentinel-1 and Sentinel-2 observations;
- transformer-based fusion of SAR, optical, and phenological information;
- multi-target regression for agronomic and soil variables;
- an energy head for compatibility scoring;
- iterative refinement of target estimates using learned energy feedback;
- comparison against conventional machine learning and deep learning baselines.

## Architecture Preview

![Iterative energy-based transformer architecture](docs/figures/architecture_iterative_ebt.png)

The model family uses separate encoders for SAR and optical observations, a fusion transformer for cross-modal interaction, and task heads for both target prediction and energy scoring. The energy component is trained to distinguish valid field observation-target combinations from corrupted or mismatched alternatives.

## Workflow Overview

![Remote sensing workflow](docs/figures/workflow_iterative_ebt.png)

The broader workflow covers remote sensing data preparation, field-event matching, quality control, modeling, baseline comparison, and map-level inference. The final public release will include scripts for each reproducible stage that can be shared without restricted data.

## Study Context

![Study area](docs/figures/study_area.png)

The case study is organized around field-level wheat observations linked with satellite acquisitions. The processing workflow is designed for geospatial data handling, remote sensing feature extraction, temporal matching, quality control, and model-ready tabular dataset construction.

## Example Energy Landscape

![Energy landscape example](docs/figures/energy_landscape_example.png)

The energy landscape is used as a diagnostic view of how the model scores candidate target states. Lower-energy regions indicate target combinations that are more compatible with the observed multimodal input.

## Repository Status

This repository is intentionally staged.

| Component | Current status |
| --- | --- |
| README and documentation | Available |
| Architecture and workflow figures | Available |
| Sample data schema | Available |
| Minimal illustrative PyTorch skeleton | Available |
| Full preprocessing pipeline | To be released after paper acceptance |
| Full model implementation | To be released after paper acceptance |
| Experiment configs and trained checkpoints | To be released after paper acceptance where permitted |
| Reproducibility notebooks | To be released after paper acceptance |

## Planned Repository Structure

```text
.
|-- README.md
|-- configs/
|   |-- README.md
|   `-- example_config.yaml
|-- docs/
|   |-- method_overview.md
|   |-- release_policy.md
|   `-- figures/
|-- examples/
|   |-- README.md
|   `-- energy_transformer_skeleton.py
|-- notebooks/
|   `-- README.md
|-- sample_data/
|   |-- README.md
|   `-- sample_event_table.csv
|-- src/
|   `-- README.md
`-- tests/
    `-- README.md
```

After acceptance, the `src/`, `configs/`, `notebooks/`, and `tests/` directories will be populated with the complete research implementation and reproducibility assets.

## Data Modalities

The research workflow uses event-level records that link field measurements with temporally matched satellite observations.

Expected feature groups include:

- Sentinel-1 SAR: VV, VH, and derived SAR ratios or temporal summaries;
- Sentinel-2 optical: spectral bands and vegetation/water indices such as NDVI, EVI, and NDWI;
- field survey targets: soil moisture, leaf area index, plant height, and related agronomic measurements;
- metadata: acquisition dates, sampling dates, field identifiers, geolocation, and campaign year.

Only a small synthetic schema example is included at this stage. Raw satellite products, field survey files, private working tables, and model checkpoints are not included in the preview release.

## Technical Scope

The complete release is planned to document practical experience across:

- PyTorch model development for transformer and energy-based learning;
- remote sensing data preparation for Sentinel-1 SAR and Sentinel-2 optical imagery;
- geospatial processing, event matching, and field-level feature construction;
- supervised and energy-based multi-target regression;
- model evaluation, ablation studies, and diagnostic figure generation.

## Illustrative Code

The file `examples/energy_transformer_skeleton.py` contains a compact PyTorch example showing the main software pattern: branch encoders, transformer fusion, target embedding, regression head, energy scoring, and margin-based energy loss. It is not the full research implementation.

## Intended Use

This repository is meant to demonstrate the research direction, software organization, and engineering scope of the project before the full release. It is suitable for:

- understanding the proposed energy-based transformer design;
- reviewing the expected data schema;
- seeing how the public codebase will be organized;
- tracking the release of code after paper acceptance.

It is not yet suitable for reproducing the submitted experiments.

## Citation

A citation entry will be added when the paper is accepted or available online.

## License

No open-source license is applied to the full research implementation at this preview stage. Documentation and illustrative examples are provided for evaluation and discussion only. A final license will be selected before the full code release.

## Release Note

The full code will be made publicly available upon acceptance of the associated research paper.
