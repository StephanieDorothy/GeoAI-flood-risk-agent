# Phase 12 — Session 5: Production Data and Interpreter Integration Inventory

**Status:** Completed  
**Scope:** Read-only inventory and integration verification  
**Date:** 3 December 2026

## 1. Session objective

Verify the authoritative production datasets, existing interpreter interface, application source structure, and availability of the proposed application dependencies before beginning Phase 13 implementation.

This session is an inventory and integration-design activity. It does not implement the application or modify analytical outputs.

## 2. Authoritative project configuration

The project configuration defines:
- Geographic input CRS: EPSG:4326
- Official analysis CRS: EPSG:32737
- Nairobi analysis boundary: `data/analysis/boundaries/Nairobi_boundary_32737.gpkg`

The configured Nairobi boundary file was confirmed to exist.

## 3. Verified interpreter datasets

The existing interpreter imports `FACTOR_FILES`, `FACTOR_ORDER`, and `OUTPUT_FILE` from `src/flood_factors/mcda_flood_susceptibility.py`.

All five authoritative factor rasters were confirmed to exist:

| Factor | Authoritative path | Status |
|---|---|---|
| Elevation | `data/analysis/aligned/elevation_score.tif` | Exists |
| Slope | `data/analysis/aligned/slope_score.tif` | Exists |
| Distance to rivers | `data/analysis/aligned/distance_to_rivers_score.tif` | Exists |
| Land cover | `data/analysis/aligned/landcover_score.tif` | Exists |
| Population | `data/analysis/aligned/population_score.tif` | Exists |

The continuous susceptibility raster was confirmed to exist at:

`data/analysis/mcda/flood_susceptibility.tif`

The Nairobi boundary and all six raster files were present during inspection.

### Continuous and classified susceptibility

The interpreter loads the continuous susceptibility raster for analytical score verification. The classified susceptibility map is intended for visual presentation using the existing classification thresholds. It must not replace the continuous raster as the analytical source.

The application must not regenerate, reclassify, or modify production rasters during an individual location assessment.

## 4. Existing interpreter integration interface

### Input loading

The existing function is `load_model_inputs()`. It returns a validated `ModelInputs` object containing the five factor arrays, continuous susceptibility array, common valid-data mask, AHP weights and consistency ratio, raster spatial metadata, NoData value, valid-cell count, authoritative paths, model metadata, and maximum reconstruction error.

The loader checks raster readability, single-band structure, CRS, NoData declaration and value, float32 data type, spatial-grid alignment, factor score ranges, output-mask agreement, model metadata, AHP metadata, and reconstruction against the stored susceptibility output.

The loader is read-only and does not regenerate or modify model rasters.

### Reusable interpretation workflow

The existing function is:

`run_interpreter_workflow(model_inputs, row, column)`

It accepts a previously loaded and validated `ModelInputs` object and zero-based raster row and column indices. It returns a structured dictionary containing:
- `selection`
- `evidence`
- `contributions`
- `verification`
- `explanation`

The workflow coordinates the existing cell-selection, factor-evidence, weighted-contribution, score-verification, and deterministic-explanation components.

It deliberately does not call `load_model_inputs()`. Its documented design is to load and validate the model once, then reuse those inputs for multiple cell interpretations.

### Application integration decision

Phase 13 must:
1. Load and validate production model inputs during application initialization.
2. Retain the validated inputs for reuse during the application session.
3. Validate the selected geographic location.
4. Transform the location to the project CRS and identify its cell using authoritative raster georeferencing.
5. Pass the validated `ModelInputs` object and selected row/column to the existing interpreter workflow.
6. Display results only after checking the verification status.

The application must not independently calculate factor scores, weighted contributions, susceptibility scores, dominant factors, or deterministic explanations.

The map-display raster must not be used to derive analytical row and column indices. The authoritative analytical raster grid remains the source of cell selection.

## 5. Application source structure

The `src/app` directory exists but contained no files during this inspection. The application modules specified in the Phase 12 technical architecture therefore remain to be implemented in Phase 13.

The existing `src/interpreter/` modules are present and remain separate from the future application layer.

## 6. Application dependency readiness

The current `requirements.txt` was inspected. These proposed application packages were not installed in the active virtual environment:

| Package | Status |
|---|---|
| Streamlit | Not installed |
| Folium | Not installed |
| Streamlit-Folium | Not installed |

These packages will need to be evaluated and added deliberately during Phase 13. No dependency was installed and no requirements file was changed during this session.

## 7. Confirmed integration constraints

- Preserve the existing interpreter as the sole analytical engine.
- Load and validate model inputs once, then reuse them.
- Keep application code separate from `src/interpreter/`.
- Use EPSG:32737 for analytical cell selection.
- Use the authoritative raster transform and dimensions for row/column selection.
- Keep the classified map as a presentation layer, retaining existing classification thresholds.
- Use the continuous susceptibility raster for analytical verification.
- Preserve NoData as invalid data; never interpret it as zero.
- Do not display results that have failed verification.
- Do not modify production rasters, AHP weights, analytical calculations, or scientific assumptions.
- Protect the existing interpreter regression tests and analytical baseline.

## 8. Session outcome

The production factor rasters, continuous susceptibility raster, and Nairobi boundary were confirmed to exist at their authoritative configured paths.

The interpreter's input-loading and reusable workflow interfaces were inspected and documented.

The application directory is empty, and the proposed Streamlit, Folium, and Streamlit-Folium packages are not installed. These are known implementation prerequisites for Phase 13.

**Session 5 is complete as an inventory and integration-verification session.**

No application implementation, production-data modification, analytical recalculation, or dependency installation was performed.

## 9. Next phase

Phase 12 requirements, UX, interaction, architecture, and integration inventory are now documented through Sessions 1–5.

The next work is Phase 13: implement the first-release local application according to the approved specifications, preserving the existing interpreter and production analytical baseline.
