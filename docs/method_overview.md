# Method Overview

This project develops an energy-based transformer for multimodal remote sensing retrieval. The goal is to estimate field-scale crop and soil variables from matched Sentinel-1, Sentinel-2, and ground-truth observations.

## Problem Setting

Each training example is an event-level record:

```text
(Sentinel-1 features, Sentinel-2 features, event metadata) -> target variables
```

Primary target variables include soil moisture, leaf area index, and plant height. The modeling challenge is that satellite observations are noisy, temporally imperfect, and cross-modal relationships vary across field conditions and crop growth stages.

## Model Concept

The model learns both predictions and compatibility scores:

```text
y_hat = f_theta(x_sar, x_optical, metadata)
E = E_theta(x_sar, x_optical, y)
```

where lower energy indicates a more compatible observation-target tuple.

The energy score is trained using positive tuples from matched field observations and negative tuples generated through target shuffling, corruption, or mismatching. A margin-based objective encourages the model to assign lower energy to valid tuples than to invalid tuples.

## Main Components

- SAR encoder for Sentinel-1 features.
- Optical encoder for Sentinel-2 bands and indices.
- Fusion transformer for cross-modal interaction.
- Regression heads for target prediction.
- Target embedding network for candidate target vectors.
- Energy head for compatibility scoring.
- Optional iterative refinement loop that updates initial predictions by minimizing learned energy.

## Evaluation Plan

The full release will include comparisons against:

- Random Forest;
- gradient boosting;
- multilayer perceptron;
- temporal transformer without energy loss;
- SAR-only and optical-only ablations;
- energy-based transformer variants.

Metrics will be reported target-wise using RMSE, MAE, R2, and residual diagnostics.
