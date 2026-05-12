# Sample Data

This directory contains a synthetic schema example for event-level remote sensing retrieval.

The sample table is not real field data. It is provided only to document the expected shape of the public data interface.

Expected column groups:

- identifiers: `event_id`, `field_id`, `campaign_year`;
- location and timing: `latitude`, `longitude`, `sampling_date`, `s1_date`, `s2_date`;
- Sentinel-1 features: `s1_vv`, `s1_vh`, `s1_vv_vh_ratio`;
- Sentinel-2 features: `s2_b2`, `s2_b3`, `s2_b4`, `s2_b8`, `ndvi`, `evi`, `ndwi`;
- targets: `soil_moisture`, `lai`, `plant_height_cm`.

The full release will provide the reproducible data-preparation workflow and shareable processed tables where permitted.
