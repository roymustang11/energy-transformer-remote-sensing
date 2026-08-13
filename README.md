# Energy-Based Transformer for Remote Sensing Retrieval

> **Repository under active development**
>
> This repository accompanies the research project **“An Iterative Energy-Based Multimodal Transformer for Joint Retrieval of Wheat Soil Moisture, Leaf Area Index, and Plant Height From Sentinel-1 and Sentinel-2 Observations.”**
>
> The complete research code and reproducibility package will be released following acceptance/publication of the associated paper.

This project develops an **iterative energy-based multimodal Transformer (iEBT)** for joint retrieval of wheat **soil moisture (SM), leaf area index (LAI), and plant height (PH)** using Sentinel-1 SAR, Sentinel-2 optical observations, and temporal/phenological predictors.

## Research Focus

The framework combines:

- Sentinel-1 SAR and Sentinel-2 optical observations;
- temporal and phenological predictors;
- multimodal Transformer fusion;
- joint prediction of SM, LAI, and PH;
- learned observation-state compatibility through an energy function;
- iterative energy-based refinement of initial predictions;
- field-grouped, cross-site, and cross-campaign evaluation.

## Study Overview

The study uses **700 field-satellite observations** collected from **45 agricultural fields across 10 sampling sites** in Varanasi, India.

| Campaign | Sites | Fields | Observations |
| --- | --- | --- | ---: |
| 2019–2020 | S01–S03 | F01–F20 | 184 |
| 2023 | S04–S07 | F21–F32 | 325 |
| 2024 | S08–S10 | F33–F45 | 191 |
| **Total** | **S01–S10** | **F01–F45** | **700** |

## Architecture Preview

![Iterative energy-based transformer architecture](docs/figures/architecture_iterative_ebt.png)

The model uses separate encoders for SAR, optical, and temporal inputs, followed by Transformer-based multimodal fusion. An initial joint `[SM, LAI, PH]` estimate is subsequently refined by minimizing a learned observation-state compatibility energy.

## Workflow Overview

![Remote sensing workflow](docs/figures/workflow_iterative_ebt.png)

The workflow includes satellite preprocessing, field-satellite temporal matching, predictor construction, quality control, model training, validation, ablation experiments, and retrieval diagnostics.

## Study Area

![Study area](docs/figures/study_area.png)

Field observations were collected from wheat-growing areas across 10 sampling sites (S01–S10) within Varanasi district, Uttar Pradesh, India.

## Example Energy Landscape

![Energy landscape example](docs/figures/energy_landscape_example.png)

Lower-energy regions represent candidate crop states with greater learned compatibility with the corresponding multimodal observations.

## Data Modalities

The final predictor set includes:

- **Sentinel-1:** VV, VH, and VV/VH ratio;
- **Sentinel-2:** B2–B8, B8A, B11, B12, NDVI, EVI, NDRE, and NDMI;
- **Temporal predictors:** satellite acquisition offsets and season-relative phenological information;
- **Targets:** soil moisture, leaf area index, and plant height.

## Evaluation

The study includes:

- five-fold **field-grouped cross-validation**;
- **leave-one-site-out** validation;
- **leave-one-campaign-out** validation;
- SAR/optical modality ablation;
- refinement-depth experiments;
- terminal-energy retrieval diagnostics.

## Repository Status

| Component | Status |
| --- | --- |
| README and documentation | Available |
| Architecture and workflow figures | Available |
| Study-area figure | Available |
| Sample data schema | Available |
| Illustrative PyTorch skeleton | Available |
| Full preprocessing pipeline | In development |
| Full model implementation | In development |
| Experiment configurations | In development |
| Reproducibility notebooks | In development |
| Trained checkpoints | Planned where permitted |

## Repository Structure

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

## Illustrative Code

`examples/energy_transformer_skeleton.py` provides a compact PyTorch example of the main model components. It is **not the complete implementation used for the manuscript experiments**.

## Code and Data Availability

The complete preprocessing, training, evaluation, and reproducibility code will be released through this repository following acceptance/publication of the associated paper.

A sample data schema is currently provided. Field-observation data are not publicly distributed at this stage but may be made available **upon reasonable request and subject to applicable institutional, project, and data-sharing restrictions**.

Data, code, or research-material requests can be submitted through the repository **Issues** page.

## Intended Use

The current repository is intended to:

- document the research methodology;
- provide representative figures and example code;
- describe the expected data structure; and
- track development of the full reproducibility release.

The current version is **not yet intended to reproduce the complete manuscript results**.

## Citation

A formal citation and BibTeX entry will be added when the associated paper is publicly available.

## License

A final open-source license will be selected before release of the complete research implementation. Third-party datasets and satellite products remain subject to their respective licenses.

## Release Note

**Current status:** Active development.

The complete research implementation and reproducibility package will be released following acceptance/publication of the associated paper.
