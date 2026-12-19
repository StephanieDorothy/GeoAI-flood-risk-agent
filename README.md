# GeoAI Flood Risk Decision Agent

A Python-based geospatial analysis and spatial decision-support project for relative flood-susceptibility mapping in Nairobi County, Kenya.

The project integrates **GIS, remote sensing, terrain analysis, hydrological processing, raster analysis, factor standardization, spatial alignment, Multi-Criteria Decision Analysis (MCDA), Analytic Hierarchy Process (AHP), sensitivity analysis, uncertainty assessment, external validation, QGIS verification, and GeoAI-oriented interpretation** into a reproducible geospatial workflow.

The project deliberately distinguishes between building a technically reproducible model and demonstrating that the model accurately represents real-world flood occurrence.

**Live application:** [Open the GeoAI Flood Risk Decision Agent](https://geoai-flood-risk-agent-dpoubkqxcbojvllwmzm7wc.streamlit.app/). The deployed Streamlit application supports Nairobi County susceptibility-map exploration, manual WGS84 coordinate entry, map-click location selection, spatial validation, and interpreter-backed location assessments with numerical score verification. Its output is a relative MCDA susceptibility index, not a calibrated flood probability or operational forecast.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Project Vision](#project-vision)
3. [Project Goal and Objectives](#project-goal-and-objectives)
4. [Study Area](#study-area)
5. [Project Status](#project-status)
6. [Project Roadmap](#project-roadmap)
7. [Phases 1–3: Data Acquisition, Validation, and Preparation](#phases-13-data-acquisition-validation-and-preparation)
8. [Phase 4: Terrain and Hydrological Analysis](#phase-4-terrain-and-hydrological-analysis)
9. [Phase 5: Flood-Conditioning Factors](#phase-5-flood-conditioning-factors)
10. [Phase 6: Factor Standardization](#phase-6-factor-standardization)
11. [Phase 7: Spatial Alignment](#phase-7-spatial-alignment)
12. [Phase 8: MCDA Flood-Susceptibility Modelling](#phase-8-mcda-flood-susceptibility-modelling)
13. [Phase 8: Model Outputs and Statistics](#phase-8-model-outputs-and-statistics)
14. [Phase 9: Spatial Diagnostics and Analytical Assessment](#phase-9-spatial-diagnostics-and-analytical-assessment)
15. [Phase 9: Sensitivity and Robustness](#phase-9-sensitivity-and-robustness)
16. [Phase 9: UNOSAT External Validation](#phase-9-unosat-external-validation)
17. [Phase 9: Statistical Evaluation](#phase-9-statistical-evaluation)
18. [Phase 9: Scientific Interpretation](#phase-9-scientific-interpretation)
19. [Model Strengths and Limitations](#model-strengths-and-limitations)
20. [Phase 10: GeoAI Interpretation and Decision Support](#phase-10-geoai-interpretation-and-decision-support)
21. [Phase 11: Production Raster Integration and Validation](#phase-11-production-raster-integration-and-validation)
22. [Application Development and Release Roadmap: Phases 12–16](#application-development-and-release-roadmap-phases-1216)
23. [Technologies](#technologies)
24. [Development Environment](#development-environment)
25. [Repository Structure](#repository-structure)
26. [Analytical Data Flow](#analytical-data-flow)
27. [Getting Started](#getting-started)
28. [Reproducing the Core Workflow](#reproducing-the-core-workflow)
29. [Data and Reproducibility Policy](#data-and-reproducibility-policy)
30. [Validation Philosophy](#validation-philosophy)
31. [Additional Research Directions](#additional-research-directions)
32. [Project Development Philosophy](#project-development-philosophy)
33. [Author](#author)
34. [License](#license)

---

# Project Overview

The **GeoAI Flood Risk Decision Agent** is a modular Python-based geospatial analysis project focused on flood susceptibility and spatial decision support in Nairobi County, Kenya.

The workflow transforms heterogeneous spatial datasets into standardized and spatially aligned factors, combines those factors using AHP-weighted MCDA, produces a continuous susceptibility surface, classifies the results, and evaluates the model's behaviour using spatial diagnostics, sensitivity analysis, uncertainty assessment, and external reference data.

The project combines:

- Digital Elevation Model (DEM) processing
- Terrain and slope analysis
- Hydrological processing
- River-network and distance-to-rivers analysis
- Land-cover information
- Population-related exposure information
- Raster and vector processing
- Factor standardization and reclassification
- Spatial alignment and resampling
- Analytic Hierarchy Process (AHP)
- Multi-Criteria Decision Analysis (MCDA)
- Relative flood-susceptibility classification
- Independent numerical validation
- Sensitivity and uncertainty assessment
- UNOSAT-based external comparison
- QGIS visual verification
- Scientific interpretation and documentation
- A foundation for future GeoAI-assisted spatial queries

The goal is not simply to produce a flood map. It is to develop a **transparent, reproducible, interpretable, and extensible geospatial decision-support workflow**.

## Project Vision

The long-term vision is to demonstrate how conventional GIS, Python, remote sensing, spatial analysis, and GeoAI-oriented interpretation can be integrated into a decision-support system.

The intended progression is:

```text
Raw Geospatial Data
        |
        v
Data Validation
        |
        v
Analysis-Ready Data
        |
        v
Terrain and Hydrological Analysis
        |
        v
Flood-Conditioning Factors
        |
        v
Factor Standardization
        |
        v
Spatial Alignment
        |
        v
AHP-Weighted MCDA
        |
        v
Relative Susceptibility Surface
        |
        v
Spatial Diagnostics and External Validation
        |
        v
Scientific Interpretation
        |
        v
Deterministic GeoAI-Oriented Interpretation
        |
        v
Production Integration and Validation
        |
        v
Future User-Facing Spatial Decision Support
```

The project is developed incrementally so that each stage can be tested, interpreted, documented, and improved independently.

---

# Project Goal and Objectives

The primary goal is to develop a reproducible geospatial modelling and decision-support workflow that can:

1. Acquire and inspect relevant geospatial datasets.
2. Validate source data before analysis.
3. Prepare analysis-ready spatial data.
4. Perform terrain and hydrological processing.
5. Derive flood-conditioning factors.
6. Standardize heterogeneous factors to comparable modelling scores.
7. Align factors to a common spatial grid.
8. Assign and validate MCDA weights using AHP.
9. Produce a continuous relative flood-susceptibility surface.
10. Classify susceptibility scores into five relative categories.
11. Independently validate computational outputs.
12. Investigate spatial patterns and factor influence.
13. Test sensitivity to changes in factor weights.
14. Assess uncertainty and limitations.
15. Compare model outputs with suitable independent reference information.
16. Communicate the scientific meaning and limitations of the results.
17. Establish a foundation for future GeoAI-assisted spatial interpretation.

---

# Study Area

## Nairobi County, Kenya

The project focuses on Nairobi County, Kenya.

The study area provides an opportunity to investigate spatial variation in terrain, river proximity, land cover, and population distribution within an urban environment.

The analysis incorporates spatial factors representing both environmental conditions and population-related exposure. These dimensions must be interpreted carefully because population exposure is not the same as the physical processes that generate flooding.

## Coordinate Reference System

The principal modelling coordinate reference system is:

```text
EPSG:32737
WGS 84 / UTM Zone 37 South
```

A projected coordinate system supports distance calculations, raster processing, terrain analysis, spatial overlays, and cell-based modelling using metric units.

---

# Project Status

## Current project status: Phases 1–15 completed; Phase 16 underway

Phases 1–8 established the core geospatial processing and AHP-weighted MCDA modelling workflow. Phase 9 completed the spatial diagnostics, sensitivity and robustness analysis, uncertainty assessment, UNOSAT external comparison, statistical evaluation, scientific interpretation, and documentation. Phase 10 completed the deterministic interpretation layer, component and integration testing, and technical documentation.

Phase 11 — Production Raster Integration and End-to-End Validation — is complete. Sessions 1–7 established and tested production-raster loading, single-cell and multi-cell interpretation, input failure handling, CLI success/failure behaviour, Rasterio/NumPy compatibility, and a reusable interpreter workflow. The final interpreter regression suite passed 121 tests with deprecation warnings treated as errors. The production CLI passed against the five factor rasters and stored susceptibility output, with 553,860 common valid cells and zero reported reconstruction error. The P10, P50, and P90 production-cell workflows also passed score reconstruction. The input-loader module achieved 86% coverage; this is module-specific, not whole-project coverage. Phase 11 acceptance is documented in the [production integration report](Docs/phase11_production_raster_integration.md).

Phase 12 — Application Requirements and UX Design — is complete (Sessions 1–5). Phase 13 — User-Facing Spatial Decision-Support Application — is complete and formally closed after Session 8 integration testing. Phase 14 — End-to-End Testing, Quality and Usability — was completed and formally closed on 17 December 2026. Sessions 1–4 established the testing strategy and added automated assessment-service, results-view, Streamlit interaction, map-view, and spatial-resource initialization tests. Session 5 completed two real browser assessments at different Nairobi locations, verified interpreter score reconstruction, confirmed result explanations and limitations, and completed final regression checks. The final regression suite reported **185 passed and 15 subtests passed, with zero failures**. Python compilation and Git whitespace checks passed. The [Phase 14 Session 5 end-to-end validation and closeout report](Docs/phase14_session5_end_to_end_validation_and_phase_closeout.md) records the final evidence, alongside the [Session 1 testing strategy](Docs/phase14_session1_end_to_end_testing_strategy_and_coverage_matrix.md), [Session 2 test report](Docs/phase14_session2_assessment_service_and_results_view_testing.md), [Session 3 application interaction test report](Docs/phase14_session3_streamlit_application_interaction_testing.md), and [Session 4 map and spatial resource test report](Docs/phase14_session4_map_view_and_spatial_resource_initialization_testing.md).

### Completed phases

- Phase 1 — Data Acquisition
- Phase 2 — Data Validation
- Phase 3 — Analysis-Ready Data
- Phase 4 — Terrain and Hydrological Analysis
- Phase 5 — Flood-Conditioning Factors
- Phase 6 — Factor Standardization
- Phase 7 — Spatial Alignment and MCDA Preparation
- Phase 8 — MCDA Flood-Susceptibility Modelling
- Phase 9 — Spatial Diagnostics, Sensitivity, Uncertainty, External Validation, and Scientific Synthesis
- Phase 10 — Deterministic GeoAI Interpretation, Integration Testing, and Documentation
- Phase 11 — Production Raster Integration, Reusable Workflow, End-to-End Validation, and Documentation
- Phase 12 — Application Requirements, UX Design, Technical Architecture, and Production Data/Interpreter Inventory
- Phase 13 — User-Facing Streamlit Decision-Support Application
- Phase 14 — End-to-End Testing, Quality and Usability
- Phase 15 — Deployment and Reproducible Delivery

### Phase 9 analytical activities completed

- Susceptibility-class distribution analysis
- Spatial-pattern and cohesion analysis
- River-proximity relationship assessment
- Terrain analysis
- Land-cover analysis
- Population-related exposure assessment
- Factor influence analysis
- Sensitivity and robustness analysis
- Uncertainty assessment
- UNOSAT reference-data inspection and preparation
- External spatial validation
- Statistical evaluation
- Scientific interpretation
- Model strengths and limitations assessment
- Final conclusions and documentation handoff preparation

### Current project position

| Phase | Description | Status |
|---|---|---|
| 1 | Data acquisition | Completed |
| 2 | Data validation | Completed |
| 3 | Analysis-ready data | Completed |
| 4 | Terrain and hydrological analysis | Completed |
| 5 | Flood-conditioning factors | Completed |
| 6 | Factor standardization | Completed |
| 7 | Spatial alignment | Completed |
| 8 | MCDA susceptibility modelling | Completed |
| 9 | Spatial diagnostics, sensitivity, uncertainty, external validation, and synthesis | Completed |
| 10 | Deterministic GeoAI interpretation, testing, and documentation | Completed |
| 11 | Production raster integration and end-to-end validation | Completed — Sessions 1-7 accepted |
| 12 | Application requirements, UX design, technical architecture, and production data/interpreter inventory | Completed — Sessions 1-5 accepted |
| 13 | User-facing Streamlit decision-support application | Completed — Sessions 1-8 accepted |
| 14 | End-to-end testing, quality and usability | Completed — Sessions 1–5 accepted; closed 17 December 2026 |
| 15 | Deployment and reproducible delivery | Completed — public Streamlit deployment and live workflow verification, 19 December 2026 |
| 16 | Documentation, demonstration and portfolio finalization | In progress |

**Important:** The current model is a relative susceptibility framework. The UNOSAT comparison did not demonstrate the expected positive relationship between higher susceptibility scores and observed flooding in the evaluated May 2024 reference sample. The model is not presented as a calibrated or validated, generalizable flood-prediction system.

---

# Project Roadmap

```text
PHASE 1
Data Acquisition
        |
        v
PHASE 2
Data Validation
        |
        v
PHASE 3
Analysis-Ready Data
        |
        v
PHASE 4
Terrain and Hydrological Analysis
        |
        v
PHASE 5
Flood-Conditioning Factors
        |
        v
PHASE 6
Factor Standardization
        |
        v
PHASE 7
Spatial Alignment
        |
        v
PHASE 8
MCDA Flood-Susceptibility Modelling
        |
        v
PHASE 9
Spatial Assessment, Robustness,
Uncertainty and External Validation
        |
        v
PHASE 9
Scientific Synthesis and Documentation
        |
        v
PHASE 10
Deterministic GeoAI Interpretation
        |
        v
PHASE 11 (COMPLETED)
Production Raster Integration and
End-to-End Validation
        |
        v
PHASE 12 (COMPLETED)
Application Requirements and UX Design
        |
        v
PHASE 13 (COMPLETED)
User-Facing Decision-Support Application
(Streamlit + interactive mapping)
        |
        v
PHASE 14 (COMPLETED — 17 DECEMBER 2026)
End-to-End Testing, Quality and Usability
        |
        v
PHASE 15 (COMPLETED — 19 DECEMBER 2026)
Deployment and Reproducible Delivery
        |
        v
PHASE 16 (IN PROGRESS)
Documentation, Demonstration and
Professional Portfolio Finalization
```

Phases 1–15 are complete. Phase 12 established the application requirements, approved UX and interaction behaviour, technical architecture, and production data/interpreter integration inventory. Phase 13 delivered the local Streamlit decision-support application with production susceptibility mapping, map/manual location selection, spatial validation, interpreter-backed assessments, score-verified results, and clear/reassess/retry interactions. Session 8 completed integration verification: source compilation passed, the automated suite reported 138 passed and 3 subtests passed, Git whitespace validation passed, the application launched successfully, and the user confirmed the end-to-end browser checks. The error/retry interaction had already been verified during Session 7. Phase 13 is accepted and closed; its record is documented in [Phase 13 Session 8 — Integration Testing and Phase Closeout](Docs/phase13_session8_integration_testing_and_phase_closeout.md).

Phase 14 — End-to-End Testing, Quality and Usability — was completed and formally closed on 17 December 2026. Sessions 1–4 established the coverage strategy and added automated tests for the assessment service, results presentation, Streamlit interactions, map rendering and spatial-resource initialization. Session 5 completed two real browser assessments at different valid Nairobi locations. Both passed numerical score reconstruction verification; selecting the second location cleared the previous result. The user confirmed that factor contributions, interpretation and scientific limitations were visible. The final regression suite reported **185 passed and 15 subtests passed, with zero failures**. Python compilation and Git whitespace validation passed. The complete evidence is recorded in the [Phase 14 Session 5 end-to-end validation and closeout report](Docs/phase14_session5_end_to_end_validation_and_phase_closeout.md).

Phase 15 — Deployment and Reproducible Delivery — was completed on 19 December 2026. The application was deployed publicly on Streamlit Community Cloud using Python 3.12 and the pinned project requirements. The deployed interface passed the five initial presentation checks. Both manual WGS84 coordinate entry and map-click selection completed live location assessments. For both locations, the stored production susceptibility score and independently reconstructed weighted score agreed with a reported absolute difference of 0.0000000000, within the configured 1.00e-05 tolerance. The live deployment and verification evidence are recorded in [Phase 15 — Deployment and Live Application Verification](Docs/phase15_deployment_and_live_application_verification.md).

Phase 16 — Documentation, Demonstration and Professional Portfolio Finalization — is now in progress.

---

# Phases 1–3: Data Acquisition, Validation, and Preparation

## Phase 1 — Data Acquisition

The project established its initial geospatial inputs, including data representing:

- Digital elevation
- Administrative boundaries
- Land cover
- Population
- River networks

These datasets provide the source information for subsequent spatial processing and modelling.

## Phase 2 — Data Validation

The source datasets were inspected before analytical use.

Validation considered relevant properties such as:

- File availability and readability
- Coordinate reference systems
- Spatial extent
- Raster dimensions and resolution
- Data types
- NoData behaviour
- Vector geometry
- Spatial coverage
- Dataset integrity

The governing principle is:

> Data should be validated before it is analysed.

## Phase 3 — Analysis-Ready Data

The validated inputs were organized into a consistent spatial framework suitable for terrain analysis, hydrological processing, factor derivation, and subsequent raster modelling.

The projected modelling CRS is EPSG:32737.

---

# Phase 4: Terrain and Hydrological Analysis

Phase 4 derived terrain and hydrological information from the elevation data and related spatial inputs.

The processing workflow used Python geospatial tools and WhiteboxTools.

## Terrain products

- Elevation
- Slope
- Aspect

## Hydrological products

- Flow direction
- Flow accumulation
- Stream network
- Watershed-related analysis products

A stream network was generated using a flow-accumulation threshold of 1,000.

These outputs provided the terrain and hydrological foundation for the flood-conditioning factors.

---

# Phase 5: Flood-Conditioning Factors

Five factors were established for the MCDA framework.

| Factor | Role in the current model |
|---|---|
| Elevation | Terrain-related susceptibility representation |
| Slope | Terrain steepness representation |
| Distance to rivers | Hydrological-proximity representation |
| Land cover | Surface and land-cover characteristics || Population | Population-related exposure consideration |
These factors represent different environmental and exposure dimensions. They do not collectively constitute a complete dynamic simulation of flooding.

## Elevation

Elevation was standardized using the model's defined inverse relationship, under which lower elevation receives a higher score.

This is a modelling assumption and should not be interpreted as a universal rule that every lower-elevation location is more flood-prone.

## Slope

Slope was derived from terrain analysis and standardized using the project's defined inverse relationship, with lower slopes receiving higher scores.

The relationship is an explicit model assumption, not a complete representation of runoff or inundation dynamics.

## Distance to rivers

The river network was rasterized and used to calculate distance to rivers.

The river-processing workflow reported 655 river features.

Distance to rivers was standardized using an inverse relationship, so locations closer to mapped rivers receive higher scores.

## Land cover

Land cover was treated as a categorical factor. Its classes were reclassified to modelling scores rather than processed as though the category codes were continuous measurements.

The assigned scores represent relative modelling assumptions, not observed flood probabilities.

## Population

Population was included as a population-related exposure factor.

Population can help describe where people may be present, but it is not a direct physical mechanism that generates flooding. Its role must remain distinct from physical susceptibility and hazard.

---

# Phase 6: Factor Standardization

The five factors originate from different units, value ranges, and meanings. They therefore required standardization before being combined.

Continuous factors were transformed according to the project's defined relationships, while categorical land-cover data were reclassified using a class-to-score mapping.

The intended modelling scale was 0–1.

| Factor | Standardization approach | Intended relationship |
|---|---|---|
| Elevation | Inverse min-max normalization | Lower elevation receives a higher score |
| Slope | Inverse min-max normalization | Lower slope receives a higher score |
| Distance to rivers | Inverse min-max normalization | Closer river proximity receives a higher score |
| Population | Positive normalization | Higher population receives a higher exposure score |
| Land cover | Categorical reclassification | Class-specific scores |

Standardization was separated from spatial alignment so that numerical transformation and raster-grid compatibility could be validated independently.

The scores express the defined modelling relationships. They are not calibrated probabilities of flooding.

---

# Phase 7: Spatial Alignment

Phase 7 prepared the standardized factors for cell-by-cell MCDA.

All factors needed to represent the same geographic location at corresponding row and column positions. A common numerical scale alone is insufficient for raster overlay.

The reference grid was defined by the standardized elevation raster.

## Reference-grid properties

```text
CRS:
EPSG:32737

Width:
1603 columns

Height:
1019 rows

Pixel resolution:
Approximately 30.8655168 metres
```

The alignment workflow checked:

- CRS
- Dimensions
- Resolution
- Spatial transform
- Grid origin
- Spatial extent
- Pixel-to-coordinate relationship
- Valid-cell coverage

Already aligned factors were preserved, while incompatible factors were resampled using methods appropriate to their data type.

The alignment validation reported 76 of 76 checks passed.
This provided the common spatial framework for Phase 8.

---

# Phase 8: MCDA Flood-Susceptibility Modelling

**Status: Completed**

Phase 8 combined the five aligned standardized factors into a continuous susceptibility surface using AHP-weighted Multi-Criteria Decision Analysis.

## AHP-derived factor weights

The model uses the following approximate weights:

| Factor | Weight |
|---|---:|
| Distance to rivers | 0.4353 |
| Elevation | 0.1869 |
| Slope | 0.1869 |
| Land cover | 0.1286 |
| Population | 0.0624 |

The weights express the relative importance assigned to each factor within the selected MCDA framework.

They should not be interpreted as empirical causal effects or independently measured predictive feature importance.

## MCDA workflow

```text
Five Aligned Standardized Factors
                |
                v
       AHP Pairwise Matrix
                |
                v
          Factor Weights
                |
                v
      AHP Consistency Check
                |
                v
        Weighted MCDA Overlay
                |
                v
 Continuous Susceptibility Surface
                |
                v
     Independent MCDA Validation
                |
                v
      Five-Class Classification
                |
                v
 Independent Classification Validation
                |
                v
        QGIS Visual Verification
```

The MCDA implementation and its principal computational validation checks passed.

## Classification

The continuous susceptibility surface was classified into five quantile-based categories:

1. Very Low
2. Low
3. Moderate
4. High
5. Very High

Each class represents 20% of the valid classified cells.

This quantile classification is useful for relative ranking and spatial interpretation. It does not establish absolute flood probability.

---

# Phase 8: Model Outputs and Statistics

## Continuous susceptibility raster

Primary output:

`data/analysis/mcda/flood_susceptibility.tif`

| Property | Value |
|---|---|
| CRS | EPSG:32737 |
| Width | 1,603 cells |
| Height | 1,019 cells |
| Pixel resolution | Approximately 30.8655168 m |
| Valid cells | 553,860 |
| NoData value | -9999 |
| Minimum | 0.483158 |
| Mean | 0.772901 |
| Median | 0.783512 |
| Maximum | 0.932311 |

## Classified susceptibility raster

Primary output:
`data/analysis/mcda/flood_susceptibility_classified.tif`
The classified raster contains five relative susceptibility classes, with class identifier 0 used for NoData.

## Phase 8 validation

The implemented checks included:

- AHP consistency validation
- MCDA output validation
- Independent reproduction of the MCDA calculation
- Classification validation
- Independent reproduction of the classification
- QGIS visual verification

The successful checks establish computational consistency within the tested workflow. They do not independently establish predictive accuracy against real-world flooding.

---

# Phase 9: Spatial Diagnostics and Analytical Assessment

**Status: Completed — analytical assessment, external validation, scientific synthesis, and documentation.**

Phase 9 investigated how the model behaves spatially and how its assumptions influence its outputs.

The objective was to move beyond producing a susceptibility map and evaluate the characteristics and limitations of the resulting surface.

## Susceptibility-class distribution

The five quantile classes each contained 110,772 valid cells, equivalent to 20% of the classified population of valid cells.

This confirms the expected class balance produced by the quantile classification method. It does not demonstrate that the classes have equal observed flood rates.

## Spatial cohesion

The eight-neighbour cohesion analysis reported:

| Metric | Value |
|---|---:|
| Overall cohesion | 0.716721 |
| Very Low cohesion | 0.831075 |
| Low cohesion | 0.645321 |
| Moderate cohesion | 0.639933 |
| High cohesion | 0.670073 |
| Very High cohesion | 0.795077 |

The maximum isolated-cell share was approximately 3.341%, for the Moderate class. The diagnostic categorized the overall pattern as having minor fragmentation.

These findings indicate that the model produces spatially structured susceptibility patterns. Spatial cohesion is a property of the model's output, not evidence that the output correctly identifies flood locations.

## Factor influence

The factor weights indicate that distance to rivers is the most heavily weighted component of the current MCDA model.

Elevation and slope have equal approximate weights, followed by land cover and population.

The sensitivity analysis further indicates that changes to river-distance weighting can have a substantial effect on class assignments.

The interpretation of factor influence is therefore conditional on the selected factors, transformations, and AHP weighting assumptions.

## Population exposure

Population is included as an exposure-related factor. It should not be treated as a direct physical flood-generation mechanism.

Future decision-support work should distinguish the physical susceptibility of a location from the people and assets potentially exposed there.

---

# Phase 9: Sensitivity and Robustness

The sensitivity analysis tested 11 scenarios: the baseline model and scenarios that perturbed factor weights by approximately ±10%.

The analysis used 553,860 common valid cells, representing approximately 33.907% of the full raster grid.

The maximum absolute difference between the reconstructed and baseline susceptibility surfaces was approximately:

```text
0.000000029880
```

This supports numerical consistency in the reconstruction test.

## Selected sensitivity findings

| Perturbation | Approximate same-class agreement with baseline |
|---|---:|
| Distance-to-rivers weight increased by 10% | 79.77% |
| Slope weight perturbation | Approximately 95% |
| Elevation weight perturbation | Approximately 92% |

The results show that robustness is factor-dependent. In the reported scenarios, the river-distance weight has a greater effect on susceptibility classification than the tested slope or elevation perturbations.

These experiments evaluate sensitivity to selected weighting assumptions. They do not establish predictive accuracy or prove that the baseline weights are optimal.

---

# Phase 9: UNOSAT External Validation

## Purpose

The external validation compared the susceptibility model with prepared UNOSAT flood extent observations associated with satellite imagery acquired on 1 May 2024.

This analysis asked whether locations receiving higher model susceptibility scores also corresponded to observed flood extent within the available reference-data domain.

External validation is different from computational validation: a model can calculate its scores correctly while failing to show the expected relationship with observed flooding.

## Reference data

The primary local flood extent layer is:

`PL_20240501_FloodExtent_Nairobi_Kiambu.shp`

The reference-data workflow included:

1. Inspecting the available reference files and metadata.
2. Preparing the flood geometry.
3. Inspecting the observation domain.
4. Accounting for cloud-obstruction information.
5. Intersecting the reference coverage with the valid model footprint.
6. Rasterizing the flood geometry.
7. Aligning the reference raster with the MCDA grid.
8. Distinguishing flood, non-flood, and unobserved cells.
9. Performing spatial and statistical evaluation.

The prepared reference raster is:

`results/phase9_validation/external_validation/unosat_flood_reference_aligned.tif`

The source metadata indicates that confidence was still to be evaluated and that field validation had not yet been completed. This uncertainty is relevant to the interpretation of the results.

## Raster preparation checks

The prepared flood geometry covered approximately 18.34 km² within the valid MCDA footprint. The rasterized flood area was approximately 18.29 km², with about 99.73% of the flood geometry retained in the rasterization diagnostic.

The reference raster was aligned with the model grid using EPSG:32737, 1,603 columns, 1,019 rows, and a resolution of approximately 30.8655168 metres.

These checks support the technical compatibility of the comparison. They do not establish that the reference dataset is complete or error-free.

## Observation domain

The aligned reference contained:

| Metric | Value |
|---|---:|
| Total grid cells | 1,633,457 |
| Observed validation cells | 228,194 |
| Observation coverage of total grid | 13.970% |
| Observed flood cells | 19,201 |
| Observed non-flood cells | 208,993 |
| Observed flood rate | 8.4143% |

The valid observation domain covers only a subset of the model grid. Results must therefore be interpreted as applying to the observed portion of the study area rather than to every modelled cell.

Coverage also varies across susceptibility classes, which complicates direct comparison between classes.

## Observed flood rate by susceptibility class

| Class | Observed cells | Flood cells | Observed flood rate |
|---|---:|---:|---:|
| Very Low | 242 | 10 | 4.13% |
| Low | 25,800 | 3,366 | 13.05% |
| Moderate | 54,963 | 6,441 | 11.72% |
| High | 53,379 | 5,456 | 10.22% |
| Very High | 93,810 | 3,928 | 4.19% |

The observed flood rates do not increase consistently with susceptibility class. The Very High class has a lower observed flood rate than the Low, Moderate, and High classes.

## Area-normalized comparison

The combined High and Very High classes contained approximately 48.87% of the observed flood cells while representing approximately 64.50% of the observed validation domain.

Their observed flood rate was approximately 6.38%, compared with an overall observed-domain flood rate of approximately 8.41%.

The combined Very Low, Low, and Moderate classes contained approximately 51.13% of the observed flood cells while representing approximately 35.50% of the observed validation domain.

The observed flood rate in the combined High and Very High classes (approximately 6.38%) was about 0.76 times the overall observed-domain flood rate (approximately 8.41%). This area-normalized enrichment ratio is below 1 and does not indicate concentration of observed flooding in the higher susceptibility classes.

The area-normalized analysis therefore did not show the expected concentration of observed flooding in the combined High and Very High classes.

Differences in observation coverage alone did not explain the mismatch.

---

# Phase 9: Statistical Evaluation

Statistical tests were used to examine the relationship between model scores, susceptibility classes, and the prepared UNOSAT reference.

These tests provide complementary evidence. None should be interpreted in isolation as proof of causal relationships or general predictive performance.

## Categorical association

The chi-square test reported:

| Metric | Result |
|---|---:|
| Chi-square statistic | 3904.254376 |
| Degrees of freedom | 4 |
| Cramér's V | 0.130803 |
| Minimum expected cell count | Approximately 20.36 |
The chi-square result indicates an association between the categorical variables in the observed sample. Cramér's V indicates that the magnitude of the categorical association is modest.

Statistical association does not mean the model correctly ranks flood locations.

## Continuous score comparison

The continuous susceptibility scores were lower on average in observed flood cells than in observed non-flood cells.

| Metric | Result |
|---|---:|
| Mean score in flood cells | 0.806270 |
| Mean score in non-flood cells | 0.828836 |
| Difference in means, flood minus non-flood | -0.022566 |
| Median score in flood cells | 0.802959 |
| Median score in non-flood cells | 0.838924 |
| Difference in medians, flood minus non-flood | -0.035965 |
| Mann–Whitney U statistic | 1,427,526,874.5 |
| Rank-biserial correlation | -0.288527 |

The negative mean and median differences indicate that observed flood cells tended to have lower susceptibility scores in this reference sample.

## Rank correlation and discrimination

| Metric | Result |
|---|---:|
| Spearman rank correlation | -0.138730 |
| ROC AUC | 0.355737 |

The Spearman correlation is negative, indicating a weak negative monotonic relationship in the observed sample.

The ROC AUC is below 0.5, indicating reverse-direction discrimination in this particular reference sample.

This is a material negative validation finding. It does not establish that the MCDA approach is universally unsuitable for flood susceptibility assessment, but it does mean that the current model formulation did not demonstrate the expected positive event-level discrimination against this reference.

## Statistical interpretation limitations

Spatial observations may be dependent because neighbouring raster cells can have similar geographic and environmental characteristics. Conventional statistical tests can overstate the amount of independent evidence when spatial dependence is not addressed.

The results also depend on the event, the observation domain, the reference-data quality, the selected model factors, and the implemented weighting assumptions.

The statistical evaluation should therefore be interpreted together with the effect sizes, relationship directions, coverage diagnostics, and reference-data limitations.

---

# Phase 9: Scientific Interpretation

Phase 9 distinguishes four different dimensions of model evaluation.

| Dimension | Finding |
|---|---|
| Computational consistency | Principal model and raster compatibility checks passed |
| Internal spatial behaviour | The susceptibility surface is spatially structured and interpretable |
| Sensitivity and robustness | Results are sensitive to some factor-weight assumptions, particularly river distance |
| External event-level agreement | The UNOSAT comparison did not demonstrate the expected positive susceptibility–flood relationship |

The distinction is important because a model can be computationally consistent and spatially coherent without accurately representing observed flood occurrence.


## What the current model can support

The current model can be used as an exploratory relative susceptibility mapping and spatial-analysis framework. Its outputs can support investigation of how the selected factor assumptions translate into spatial patterns.

The model can also serve as a foundation for learning, methodological experimentation, and future decision-support development.

## What the current model cannot yet claim

The current evidence does not justify describing the model as:

- A validated flood prediction system
- A calibrated flood-probability model
- A generalizable predictor across flood events
- A dynamic rainfall–runoff or hydraulic simulation
- An empirically proven ranking of causal flood drivers

The UNOSAT comparison is one event-level assessment using a reference product with documented limitations. Additional independent observations and further investigation are needed before broader predictive claims can be supported.

## Plausible areas for further investigation

Future research may examine:

- The relationship between static susceptibility factors and the timing and dynamics of a specific flood event.
- The representation of drainage, runoff, river discharge, and other physical processes.
- The suitability of the current factor transformations and weighting assumptions.
- Reference-data uncertainty, spatial coverage, and acquisition timing.
- The effect of spatial dependence on validation metrics.
- Performance across multiple independent flood events.

These are hypotheses and research directions, not established explanations for the observed mismatch.

The existing validation findings are retained as evidence. The model weights and classification thresholds have not been changed merely to improve agreement with the reference event.

---

# Model Strengths and Limitations

## Strengths

### Reproducible processing

The project uses modular Python workflows, explicit raster alignment, validation scripts, and documented processing decisions.

### Multiple-factor integration

Five factors are integrated through an AHP-weighted MCDA framework, creating an interpretable composite surface.

### Spatial interpretability

The continuous and classified rasters allow spatial patterns to be inspected and investigated in GIS software.

### Sensitivity assessment

The 11-scenario analysis provides evidence about the effects of selected weight perturbations and identifies factor-dependent model stability.

### External comparison

The project goes beyond internal numerical checks by comparing the model against independent flood extent information.

### Transparent interpretation

The project reports the negative-direction validation findings and distinguishes technical correctness from predictive performance.

## Limitations

### Event-level validation mismatch

The evaluated UNOSAT reference sample did not support the expected positive relationship between higher susceptibility scores and observed flooding.

### Limited event coverage

One reference event cannot establish generalization across other floods, seasons, or flood mechanisms.

### Incomplete observation coverage

The valid observation domain covers approximately 13.97% of the full raster grid, and coverage differs by susceptibility class.

### Preliminary reference status

The UNOSAT layer's metadata states that confidence was to be evaluated and that field validation had not yet been completed.

### Static model representation

The current model does not dynamically simulate rainfall, runoff, river discharge, drainage capacity, or floodwater movement.

### Weighting assumptions

AHP weights reflect the chosen MCDA framework and are not proof of empirical causal effects.

### Exposure versus physical susceptibility

Population represents an exposure-related consideration rather than a direct physical flood-generation mechanism.

### No probability calibration

The continuous MCDA scores are relative indices, not calibrated probabilities of flooding.

## Overall model assessment

The current project demonstrates a reproducible and interpretable geospatial MCDA workflow with internal diagnostics, sensitivity analysis, uncertainty assessment, and transparent external validation.

However, the UNOSAT comparison identifies a substantial limitation in the expected event-level relationship between susceptibility and observed flooding.

The most defensible current description is:

> An exploratory AHP-weighted MCDA framework for relative flood-susceptibility mapping and spatial decision support in Nairobi County, with documented internal diagnostics and external validation findings that identify priorities for further development.

---

# Phase 10: GeoAI Interpretation and Decision Support

**Status: Deterministic interpreter implemented and integration-tested.**

## 10.1 Overview and Scope Confirmation

Phase 10 develops a deterministic interpretation layer for the flood susceptibility model. Its purpose is to explain the stored MCDA susceptibility result for a selected raster cell using the five model factors and their authoritative AHP weights.

The interpreter reads and validates existing model outputs. It does not regenerate the flood susceptibility model, alter the AHP weights, or modify the Phase 8 and Phase 9 analytical results.

The implementation focuses on transparent numerical evidence, reproducibility, input validation, and traceable explanations.

### Phase 10 implementation breakdown

| Subphase | Activity | Recorded status |
|---|---|---|
| 10.1 | Project audit and scope confirmation | Completed |
| 10.2 | Deterministic interpreter design | Completed |
| 10.3 | Read and validate model inputs | Completed |
| 10.4 | Raster-cell selection | Completed |
| 10.5 | Five-factor evidence extraction | Completed |
| 10.6 | Weighted contribution calculation | Completed |
| 10.7 | Susceptibility-score reconstruction and verification | Completed |
| 10.8 | Deterministic explanation generation | Completed |
| 10.9 | Integration testing and validation | Completed |
| 10.10 | Documentation and repository integration | Completed |

The numbered subphases above describe the implementation sequence. The following sections provide the technical explanation of the completed components and safeguards.

## 10.2 Implemented Components

The deterministic interpreter is implemented in `src/interpreter/`.
| Component | Module | Responsibility |
|---|---|---|| Input validation | `input_loader.py` | Loads and validates model factors, susceptibility, grid properties, masks, and AHP metadata. |
| Cell selection | `cell_selector.py` | Selects a valid raster cell and determines its map coordinates. |
| Factor evidence | `factor_evidence.py` | Extracts the five factor scores for the selected cell. |
| Weighted contributions | `weighted_contributions.py` | Calculates each factor's weighted contribution using the authoritative AHP weights. |
| Score verification | `score_verification.py` | Reconstructs the susceptibility score and compares it with the stored result. |
| Explanation generation | `explanation_generator.py` | Produces a deterministic explanation from validated factor evidence and score verification. |

## 10.3 Interpretation Workflow

The interpreter follows this sequence:

1. Load the existing model inputs.
2. Validate raster dimensions, CRS, resolution, NoData values, factor ranges, valid-cell masks, and AHP metadata.
3. Select a valid raster cell.
4. Extract the five factor scores for that cell.
5. Calculate the weighted contribution of each factor.
6. Reconstruct the susceptibility score.
7. Compare the reconstructed score with the stored susceptibility value.
8. Generate a deterministic explanation from the validated evidence.

The workflow rejects invalid inputs and prevents unsupported interpretations from being presented as verified results.

## 10.4 Model Factors and Interpretation

The interpreter uses the following five factors:

- Elevation
- Slope
- Distance to rivers
- Land cover
- Population

The authoritative AHP weights used by the interpreter are:

| Factor | Weight |
|---|---:|
| Elevation | 0.1868744589 |
| Slope | 0.1868744589 |
| Distance to rivers | 0.4352900433 |
| Land cover | 0.1285887446 |
| Population | 0.0623722944 |
| **Total** | **1.0000000001 (rounding)** |

The reported AHP consistency ratio is approximately 0.02695, below the commonly used 0.10 screening threshold. This indicates acceptable consistency of the pairwise comparison matrix; it does not establish empirical validity of the weights or predictive performance.

Population is treated as an exposure-related factor rather than a direct physical flood-susceptibility indicator. This distinction is maintained in the explanation output.

The interpreter uses the authoritative AHP weights established during the earlier analytical phases. It does not independently estimate or modify those weights.

## 10.5 Numerical Verification and Safeguards

The implementation includes safeguards for:

- Raster grid and metadata consistency.
- Missing, invalid, non-finite, and out-of-range factor values.
- Invalid raster-cell coordinates and NoData cells.
- Consistency between selected-cell evidence and model inputs.
- Correct calculation of weighted factor contributions.
- Reconstruction of the stored susceptibility score.
- Verification tolerance of `1e-5`.
- Withholding contribution rankings and dominant-factor claims when score verification fails.

A failed verification does not become a successful explanation. The implementation retains the distinction between numerical evidence and verified interpretation.

## 10.6 Testing and Validation

Phase 10 includes dedicated unit tests for the six interpreter components and an integration test module.

The integration tests cover:

1. Successful execution of the complete interpreter workflow.
2. Reconstruction of the stored susceptibility score from weighted contributions.
3. Rejection of an invalid raster cell.
4. Withholding contribution rankings when verification fails.
5. Reproducibility of repeated deterministic explanations.

**Most recent regression result:** 93 tests passed, with zero failures and zero errors, across eight interpreter and production-integration test modules. The run treated `DeprecationWarning` as an error. It included the dedicated production integration test covering three real raster cells.

The tests exercise component behaviour, synthetic integration, production input loading, and selected real production-cell workflows. They do not constitute exhaustive validation of every raster cell or demonstrate predictive accuracy.

The NumPy 2.5 deprecation warning associated with Rasterio raster reading was resolved by upgrading Rasterio to 1.5.2. The production raster read and regression suite both passed with deprecation warnings treated as errors.

## 10.7 Scientific Interpretation and Limitations

The susceptibility output is a relative MCDA index. It is not a calibrated flood probability, a flood forecast, or a hydraulic simulation.

The interpreter explains the model's stored numerical results; it does not establish that those results accurately predict future flood events.

Phase 9 validation against the UNOSAT May 2024 reference data identified important limitations, including the temporal mismatch between the 2021 model inputs and the 2024 reference event. The validation results did not establish strong predictive performance.

These findings remain part of the project's scientific limitations and are not changed by the implementation of Phase 10.

## 10.8 Scope and Future Development

The completed Phase 10 implementation establishes a deterministic interpretation foundation.

Natural-language interaction, conversational GIS queries, interactive user interfaces, and additional decision-support features remain future development work. They should build on the validated deterministic interpreter rather than replace its numerical safeguards.

## 10.9 Integration Testing and Validation

Phase 10 integration testing verifies that the deterministic interpreter components work together, that the weighted contributions reconstruct the stored susceptibility score within the configured tolerance, and that invalid cells or failed verification do not produce unsupported contribution rankings.

The last recorded full regression suite passed with 92 tests, with zero failures and zero errors. The integration tests use controlled synthetic raster arrays and do not replace end-to-end testing with production rasters. This result is a recorded project result and has not been rerun as part of this README update.

## 10.10 Documentation and Repository Integration

The Phase 10 technical documentation records the interpreter design, input validation, cell selection, factor evidence, weighted contributions, score verification, deterministic explanation generation, and integration testing.

The README and technical documentation describe the same completed deterministic interpretation scope. The repository structure shown below is representative; the live repository remains authoritative for the exact tracked file inventory.

### Phase 10 completion summary

The six interpreter components, their dedicated unit tests, the integration test module, and the Phase 10 technical documentation were implemented. At the Phase 10 handoff, the next planned stage was Phase 11: Production Raster Integration and End-to-End Validation; Phase 11 has since been completed.

---
# Phase 11: Production Raster Integration and Validation

Phase 11 connects the deterministic interpreter to the actual production factor and susceptibility rasters and tests the complete data-to-explanation workflow.

### Completed sessions

**Session 1 — Production raster audit**
- Audited five factor-score rasters and the stored susceptibility output.
- Confirmed common CRS, dimensions, resolution, bounds, data type, NoData value, and valid-data mask.
- Confirmed 553,860 common valid cells and zero mask mismatch.
- Passed production input-loader validation and score reconstruction.

**Session 2 — Real-cell interpretation**
- Ran the complete interpreter for production cell row 509, column 801.
- Extracted five factor scores, calculated weighted contributions, reconstructed the stored score, and generated a deterministic explanation.
- Passed 81 component regression tests and five production-data rejection checks.

**Session 3 — Multi-cell production validation**
- Added `tests/test_phase11_multiple_real_cells.py`.
- Passed complete interpretation for unique low P10, median P50, and high P90 production cells.
- Reconstructed all three stored scores with zero reported absolute difference.
- Passed 92 regression tests and the dedicated three-cell production integration test.

Run the dedicated production-data integration test from the repository root:

```powershell
python -m unittest tests.test_phase11_multiple_real_cells -v
```

**Session 4 — Rasterio compatibility:** Resolved the NumPy 2.5 raster-reading deprecation warning by upgrading Rasterio to 1.5.2.

**Session 5 — Production input failure cases:** Expanded the input-loader test module to 31 tests, measured 86% module coverage, and passed the 118-test interpreter suite with deprecation warnings treated as errors. Three production-cell workflows passed with zero reported reconstruction difference.

**Session 6 — CLI validation:** Added two CLI tests for successful reporting and loader-failure propagation. The complete interpreter suite passed 120 tests with deprecation warnings treated as errors. The production CLI passed against the five factor rasters and stored susceptibility output: 553,860 common valid cells, all validation checks passed, and maximum reconstruction error was 0.000000000000. No model files were modified.

**Session 7 — Reusable interpreter workflow:** Added `src/interpreter/workflow.py` with `run_interpreter_workflow(model_inputs, row, column)`, coordinating cell selection, factor evidence, weighted contributions, score verification, and deterministic explanation. Updated synthetic integration and production multi-cell tests to use this shared entry point. Six synthetic workflow tests and the production P10/P50/P90 test passed. The complete interpreter regression suite passed 121 tests with deprecation warnings treated as errors. Production input loading remains outside the reusable workflow, allowing validated model inputs to be reused across requests. No production analytical outputs or AHP weights were modified.

### Phase 11 completion status

**Phase 11 is complete and accepted.** Sessions 1–7 completed production-raster integration, failure handling, CLI validation, reusable workflow implementation, production multi-cell validation, regression testing, and documentation. The complete interpreter suite passed 121 tests with deprecation warnings treated as errors. Successful computational validation does not establish predictive flood accuracy.

Detailed session evidence is recorded in [the Phase 11 production integration report](Docs/phase11_production_raster_integration.md).

---

# Technologies

The project uses the following principal technologies and libraries across its geospatial workflow:

| Technology | Role in the project |
|---|---|
| Python | Main programming and analytical environment |
| GeoPandas | Vector data processing |
| Rasterio | Raster input, output, alignment, and analysis |
| NumPy and Pandas | Numerical arrays and tabular data handling |
| Shapely and PyProj | Geometry operations and coordinate transformations |
| Fiona | Geospatial vector data access |
| WhiteboxTools | Terrain and hydrological processing |
| QGIS | GIS inspection and visual verification |
| Git and GitHub | Version control and project documentation |
| Python `unittest` | Automated unit and integration testing |

The installed versions should be taken from the project's `requirements.txt` and the active environment rather than inferred from this summary.

# Development Environment

The documented development workflow uses Python in a Windows environment with PowerShell and a project-local virtual environment named `.venv`.

Create and activate the environment from the repository root:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

Install the project's declared dependencies with:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
Python and package versions can change as the project evolves. The `requirements.txt` file and the environment used for a particular test run are the authoritative records of dependencies.

---

# Repository Structure
The repository is organized around source code, technical documentation, automated tests, configuration, and analytical data directories.

The following structure highlights the principal project components. Individual files and subdirectories may evolve as development continues.

```text
GeoAI-flood-risk-agent/
|
|-- README.md
|-- requirements.txt
|-- .gitignore
|
|-- Docs/
|   |-- methodology.md
|   |-- datasets.md
|   |-- environment.md
|   |-- decisions.md
|   |-- troubleshooting.md
|   |-- phase9_final_conclusions.md
|   |-- phase9_model_strengths_and_limitations.md
|   |-- unosat_reference_data.md
|   |
|   |-- phase10_interpreter_design.md
|   |-- phase10_input_validation.md
|   |-- phase10_cell_selection.md
|   |-- phase10_factor_evidence.md
|   |-- phase10_weighted_contributions.md
|   |-- phase10_score_verification.md
|   |-- phase10_deterministic_explanation.md
|   |-- phase10_integration_testing.md
   |-- phase11_production_raster_integration.md
|
|-- src/
|   |-- config.py
|   |-- main.py
|   |-- spatial_engine.py
|   |-- data_loader.py
|   |-- data_loader_osm.py
|   |-- geoai_interpreter.py
|   |
|   |-- interpreter/
|   |   |-- __init__.py
|   |   |-- input_loader.py
|   |   |-- cell_selector.py
|   |   |-- factor_evidence.py
|   |   |-- weighted_contributions.py
|   |   |-- score_verification.py
|   |   |-- explanation_generator.py
|   |
|   |-- flood_factors/
|   |   |-- align_standardized_factors.py
|   |   |-- mcda_flood_susceptibility.py
|   |   |-- classify_flood_susceptibility.py
|   |
|   |-- validation/
|   |   |-- validate_aligned_factors.py
|   |   |-- validate_mcda_output.py
|   |   |-- validate_classified_susceptibility.py
|   |   |-- prepare_unosat_flood_reference.py
|   |   |-- validate_susceptibility_against_unosat.py
|   |   |-- evaluate_unosat_statistical_validation.py
|   |
|   |-- utils/
|       |-- normalization.py
|
|-- tests/
|   |-- test_input_loader.py
|   |-- test_cell_selector.py
|   |-- test_factor_evidence.py
|   |-- test_weighted_contributions.py
|   |-- test_score_verification.py
|   |-- test_explanation_generator.py
|   |-- test_interpreter_integration.py
   |-- test_phase11_multiple_real_cells.py
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- analysis/
|       |-- standardized/
|       |-- aligned/
|       |-- mcda/
|
|-- (generated results and local virtual environment are not part of the tracked source tree)
```

This is a representative structure, not a guarantee that every listed file or directory exists in precisely that location. The local repository remains authoritative.

The `Docs/` directory contains the project's technical and analytical documentation. The `src/interpreter/` directory contains the six deterministic interpretation components, while `tests/` contains their dedicated unit tests and the integration test module.

Generated datasets, analytical rasters, temporary files, and the Python virtual environment are local or generated resources and are excluded from routine source and documentation commits unless there is a specific reason to version an artifact. In particular, `results/` and `.venv/` should not be presented as tracked repository directories.

# Analytical Data Flow

The project separates data preparation, spatial analysis, susceptibility modelling, validation, and deterministic interpretation.

The main analytical flow is:

```text
Raw and Prepared Inputs
        |
        v
Input Validation
        |
        v
Terrain and Hydrological Processing
        |
        v
Flood-Conditioning Factors
        |
        v
Factor Standardization
        |
        v
Spatial Alignment
        |
        v
AHP Weighting and Consistency Check
        |
        v
MCDA Susceptibility Surface
        |
        v
Classification and Validation
        |
        v
Phase 9 Spatial Diagnostics
        |
        v
Sensitivity and Uncertainty Assessment
        |
        v
UNOSAT External Validation
        |
        v
Scientific Interpretation and Documentation
        |
        v
Phase 10 Deterministic Interpretation
        |
        v
Selected-Cell Factor Evidence
        |
        v
Weighted Contribution Calculation
        |
        v
Susceptibility Score Reconstruction
        |
        v
Deterministic Explanation
```

The analytical data flow is supported by the following principal output directories:

```text
data/analysis/
        |
        |-- standardized/
        |       |
        |       v
        |   Comparable factor scores
        |
        |-- aligned/
        |       |
        |       v
        |   MCDA-ready spatial factors
        |
        |-- mcda/
                |
                |-- flood_susceptibility.tif
                |
                |-- flood_susceptibility_classified.tif
```

Phase 10 reads existing model outputs and interprets the evidence associated with a selected valid raster cell. It does not regenerate the susceptibility surface or modify the earlier analytical results. Phase 11 is intended to connect this deterministic interpreter to the actual production rasters and verify the complete data-to-explanation path.

The project separates raw data, standardized factors, aligned factors, MCDA outputs, validation products, and interpretation logic to make the workflow easier to inspect and reproduce.

# Getting Started

## 1. Clone the repository

```powershell
git clone https://github.com/StephanieDorothy/GeoAI-flood-risk-agent.git
```

## 2. Enter the project directory

```powershell
cd GeoAI-flood-risk-agent
```

## 3. Create a virtual environment
```powershell
python -m venv .venv
```

## 4. Activate the environment on Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, follow the appropriate Python and Windows environment guidance for your machine rather than changing system security settings unnecessarily.

## 5. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Some workflows also require local datasets and external GIS software, including QGIS or WhiteboxTools. Cloning the repository alone does not supply excluded source datasets or generated analytical rasters.

Run project scripts from the repository root so that configured project-relative paths resolve correctly.

---

# Reproducing the Core Workflow

The core processing sequence is:

```text
Prepared Inputs
       |
       v
Input Validation
       |
       v
Terrain and Hydrological Processing
       |
       v
Flood-Conditioning Factors
       |
       v
Standardization
       |
       v
Spatial Alignment
       |
       v
AHP Weighting and Consistency Check
       |
       v
MCDA Susceptibility Surface
       |
       v
Independent MCDA Validation
       |
       v
Quantile Classification
       |
       v
Classification Validation
       |
       v
QGIS Visual Verification
       |
       v
Phase 9 Spatial Diagnostics
       |
       v
Sensitivity and Uncertainty Assessment
       |
       v
External Validation
       |
       v
Scientific Interpretation
       |
       v
Phase 10 Deterministic Interpretation
       |
       v
Integration and Regression Testing
```

## Reproducing Phase 7

From the project root:

```powershell
python src/flood_factors/align_standardized_factors.py
```

Then validate the aligned factors:

```powershell
python src/validation/validate_aligned_factors.py
```

The recorded Phase 7 validation result was 76 of 76 checks passed.

## Reproducing Phase 8

Generate the continuous MCDA susceptibility surface:

```powershell
python src/flood_factors/mcda_flood_susceptibility.py```

Validate the MCDA output:

```powershell
python src/validation/validate_mcda_output.py
```

Generate the classified susceptibility surface:

```powershell
python src/flood_factors/classify_flood_susceptibility.py
```

Validate the classification:

```powershell
python src/validation/validate_classified_susceptibility.py
```

The continuous and classified rasters can then be opened in QGIS for visual inspection.

## Reproducing Phase 9

Phase 9 includes spatial diagnostics, sensitivity analysis, external validation, and statistical evaluation.

Its scripts are maintained under the project's validation directory. The UNOSAT workflow requires the relevant reference data, prepared observation domain, and upstream analytical outputs.

The exact execution sequence should follow the existing script dependencies and Phase 9 documentation. Validation scripts should be run only when their required inputs and upstream outputs are available.

**Important:** Reproducing the core MCDA calculation is not the same as reproducing the external validation. The latter also requires the relevant reference data and prepared observation domain.

## Testing Phase 10

Phase 10 provides a deterministic interpretation layer through six components in `src/interpreter/`.

Activate the project virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Run the dedicated integration tests:

```powershell
python -m unittest tests.test_interpreter_integration -v
```

Run the complete regression test suite:

```powershell
python -m unittest discover -s tests -v
```

The most recent full regression result was 93 tests passed, with zero failures and zero errors. The suite was run with deprecation warnings treated as errors and included the production multi-cell integration test.

The integration tests use controlled synthetic raster arrays to validate component orchestration, numerical reconstruction, invalid-cell handling, failed-verification behaviour, and deterministic output.

They do not constitute a full production-raster validation or demonstrate predictive accuracy against observed flood events. Production input loading is tested separately by the input-loader unit tests.


# Data and Reproducibility Policy

The repository prioritizes reproducible source code and documentation while keeping large or generated data products out of routine commits.

## Normally tracked

- Python source code
- Validation scripts
- Configuration
- Documentation
- README
- Dependency definitions
- Reproducible processing logic

## Normally excluded from Git commits

- `results/`
- Generated analytical rasters
- Large processed datasets
- Temporary processing files
- Local virtual environments
- Machine-specific files

This follows the project's established workflow of pushing source code and documentation while keeping generated results outside the Git commit.

## Reproducibility principles

1. Preserve original data separately from derived products.
2. Avoid unnecessarily overwriting intermediate analytical outputs.
3. Keep processing stages modular.
4. Validate outputs before moving to dependent stages.
5. Use QGIS for visual verification where appropriate.
6. Document methodological decisions.7. Use version control for source code and documentation.
8. Keep relative paths wherever practical.
9. Preserve negative and inconclusive validation findings.
10. Do not adjust the model merely to obtain a more favourable result against one reference event.

---

# Validation Philosophy

The project separates several kinds of validation because they answer different questions.

| Validation type | Question |
|---|---|
| Input validation | Are the input files readable and suitable for processing? |
| Spatial compatibility | Do rasters share the required spatial grid and alignment? |
| Computational validation | Does the implementation calculate the intended outputs consistently? |
| Internal spatial diagnostics | What spatial patterns does the model produce? |
| Sensitivity analysis | How do selected changes in model assumptions affect outputs? |
| External validation | Do model outputs correspond to independent observations? |
| Scientific interpretation | What conclusions are justified by the evidence? |

Passing computational validation does not guarantee external predictive validity.

Likewise, statistical significance does not automatically demonstrate useful predictive discrimination, causal influence, or generalization to other events.

The project reports these distinctions explicitly.

---

# Application Development and Release Roadmap: Phases 12–16

Phases 1–14 are complete. Phase 15 — Deployment and Reproducible Delivery — is the next planned phase. Phase 11 integrated the production factor and susceptibility rasters, strengthened input and CLI failure handling, resolved the observed Rasterio/NumPy compatibility warning, and introduced a reusable interpretation workflow. The complete interpreter suite passed 121 tests with deprecation warnings treated as errors. The input-loader module achieved 86% coverage; this figure is module-specific. The production CLI and P10/P50/P90 production-cell workflows passed with zero reported reconstruction difference. Phase 11 closure is recorded in the [production integration report](Docs/phase11_production_raster_integration.md). The local Streamlit application was delivered and Phase 13 was formally closed on 14 December 2026.

## Phase 11 completion record

Phase 11 — Production Raster Integration and End-to-End Validation — is complete. Its objectives were to validate the production raster inputs, connect the deterministic interpreter to real production data, verify score reconstruction at selected cells, exercise relevant failure paths, and document the integration evidence.

Sessions 1–7 completed the production raster audit, real-cell interpretation, P10/P50/P90 production validation, input-loader failure-case testing, Rasterio/NumPy compatibility correction, CLI success/failure validation, and reusable workflow integration. The complete interpreter suite passed **121 tests** with deprecation warnings treated as errors. The production CLI passed with 553,860 common valid cells and zero reported reconstruction error. The reusable workflow passed six synthetic integration tests and the production multi-cell test.

The 86% coverage figure applies only to `src/interpreter/input_loader.py`. Phase 11 acceptance demonstrates computational and software integration consistency, not predictive flood accuracy. The model remains a relative susceptibility index, not a calibrated flood probability or operational forecast. Full acceptance evidence is available in the [Phase 11 production integration report](Docs/phase11_production_raster_integration.md).

## Development and release status

Phases 12 (requirements and UX design), 13 (the local Streamlit/Folium application), and 14 (end-to-end testing, quality and usability) are complete. Phase 14 was formally closed on 17 December 2026 after automated application-layer testing, two successful real browser assessments at different locations, score-verification checks, and final regression validation. Phases 15–16 are planned and have not started. The roadmap below records completed implementation evidence and the remaining release work; future phases must only be marked complete when their deliverables and acceptance checks have actually been met.

### Delivered first-release user experience

The first-release application supports the following workflow:

1. View an interactive map of Nairobi County and the available relative flood-susceptibility surface.
2. Select a location on the map or provide geographic coordinates.
3. Identify the corresponding raster cell and check that it is valid for interpretation.
4. Request an interpretation using the existing reusable workflow.
5. View the stored susceptibility score and its relative classification, where the required classified output is available.
6. Inspect the five factor scores and their weighted contributions.
7. Read a deterministic explanation showing how the selected cell's score is composed.
8. Review relevant data-quality information, scientific limitations, and uncertainty qualifications.

The application must communicate that the current MCDA output is a **relative susceptibility index**, not a calibrated flood probability, real-time forecast, or complete measure of flood risk. Population remains an exposure-related factor and must not be presented as a physical flood-generating mechanism.

### Implemented application architecture

The interface should remain separate from the analytical engine:

- **Streamlit:** user interface, controls, map interaction, and presentation of results.
- **Folium with Streamlit-Folium:** interactive geospatial map presentation.
- **Rasterio and GeoPandas:** access to and handling of raster and vector data.
- **Existing deterministic interpreter:** validated input data, cell selection, factor evidence, weighted contributions, score verification, and explanation generation.
- **Reusable workflow entry point:** `run_interpreter_workflow(model_inputs, row, column)` in `src/interpreter/workflow.py`, which coordinates the interpretation components for a selected raster cell.

The interface should call the reusable workflow rather than duplicate or reimplement its analytical logic. Production model inputs should be loaded and validated through the established input-loading process, then reused for requests where appropriate. The application must not silently alter the production rasters, model weights, or scientific assumptions.

### Phase 12 — Application Requirements and UX Design

**Purpose:** Define exactly who the application serves, what decisions it supports, and what a successful first release must do before writing interface code.

Planned work:
- Identify intended users and practical use cases for Nairobi County spatial decision support.
- Define the first-release scope and explicitly exclude unsupported claims such as real-time flood forecasting or calibrated flood probability.
- Map the user journey: open the map, select a location or enter coordinates, validate the location, request interpretation, and understand the result.
- Evaluate Streamlit for the interface and Folium or PyDeck for interactive mapping.
- Define the application architecture, data-loading approach, interface layout, and acceptance criteria.

**Phase 12 deliverables:** documented user requirements, user journey, interface sketch or wireframe, selected technology decisions with rationale, and a scoped implementation plan.

**Acceptance gate:** The first-release requirements and architecture are clear enough to implement without duplicating or changing the analytical engine.

**Session 1 completed — Application Requirements Specification:** The primary audience is county GIS and disaster-risk analysts. The approved first-release scope is one complete assessment view, map selection or WGS 84 latitude/longitude entry, one location assessed at a time with repeat selection, the existing classified susceptibility map and thresholds, verified interpreter-based explanations, and local Windows development/testing before deployment in Phase 15. The formal requirements, user journey, functional and non-functional requirements, error handling, acceptance criteria, and scientific guardrails are recorded in [Phase 12 Application Requirements](Docs/phase12_application_requirements.md).

**Session 2 completed — Application Screen Layout and UX Wireframe:** The approved design uses a two-column desktop-first layout with a 65% map and 35% assessment panel. It defines map and coordinate-based location selection, the four-part assessment presentation, the existing five-class map legend, scientific limitations, safe error handling, repeat-location behaviour, responsive layouts, future map-layout flexibility, initial screen state, navigation controls, and professional visual styling. The approved wireframe is documented in [Phase 12 UX Wireframe](Docs/phase12_ux_wireframe.md).

**Session 3 completed — Detailed Interaction and Application Behaviour Specification:** Twenty interaction decisions were approved and documented. The specification defines confirmation-based map and coordinate selection, WGS 84 to EPSG:32737 transformation, ordered boundary/raster/NoData validation, status messages, processing controls, verified success, failure and retry behaviour, new-location selection, clearing an assessment, coordinate presentation, and first-release interaction guardrails. The approved specification is documented in [Phase 12 Interaction Specification](Docs/phase12_interaction_specification.md).

**Session 4 completed — Technical Architecture and Feasibility:** Nine architecture decisions were approved. The specification defines the modular Streamlit/Folium application, five application modules, reusable read-only geospatial resources, Streamlit Session State, display-only raster reprojection/resampling, coordinate-to-production-grid handling, three-level error handling, reuse of the existing interpreter with a verification gate, and four testing areas with six analytical-protection rules. The approved architecture is documented in [Phase 12 Technical Architecture](Docs/phase12_technical_architecture.md).

**Session 5 completed — Production Data and Interpreter Integration Inventory:** The five authoritative factor rasters, continuous susceptibility raster, and Nairobi boundary were confirmed at their configured paths. The existing `load_model_inputs()` and `run_interpreter_workflow(model_inputs, row, column)` interfaces were inspected and confirmed as the intended read-only integration path. The `src/app` directory is currently empty, and Streamlit, Folium, and Streamlit-Folium are not installed. These are Phase 13 implementation prerequisites. The inventory is documented in [Phase 12 Data and Interpreter Inventory](Docs/phase12_data_and_interpreter_inventory.md).

**Phase 12 status:** Sessions 1–5 are complete and documented. Requirements, UX, interaction behaviour, technical architecture, and production data/interpreter integration inventory are established. Phase 12 is complete; the approved application was implemented and integrated during Phase 13.

### Phase 13 — User-Facing Spatial Decision-Support Application

**Session 1 completed — Development Environment and Application Foundation:** Installed and verified Streamlit 1.68.0, Folium 0.20.0, and Streamlit-Folium 0.28.1 in the existing project virtual environment; added the direct dependencies to `requirements.txt`; and created the initial six-module package under `src/app/`. The six core geospatial package versions remained unchanged, all application modules compiled, dependency health passed, and the existing interpreter was not modified. The session record is documented in [Phase 13 Session 1 — Environment and Application Foundation](Docs/phase13_session1_environment_and_application_foundation.md).


**Session 2 completed — Initial Streamlit Application Shell:** Built and launched the initial Streamlit interface in the existing project environment. The page renders the project title and purpose, the approved approximately 65% map / 35% assessment desktop layout, map and assessment placeholders, and the scientific disclaimer with model limitations. The local browser rendering was visually verified. This is a presentation shell only; production map integration, location selection, and interpreter-backed assessment remain future work. The session record is documented in [Phase 13 Session 2 — Initial Streamlit Application Shell](Docs/phase13_session2_initial_streamlit_application_shell.md).


**Session 3 completed — Production Susceptibility Map Integration:** Inspected the continuous and classified production rasters and Nairobi boundary, then independently verified the classified raster's zero-valued NoData mask, five valid class values, matching valid-data mask, CRS, dimensions, and transform. Implemented a display-only WGS 84 classified raster layer with nearest-neighbour resampling, application-side class colours, transparent NoData cells, and the Nairobi boundary outline. Integrated the Folium map into the existing Streamlit layout and visually verified the running application. Compilation, dependency health, Git whitespace, and interpreter-protection checks passed. The production analytical rasters and interpreter were not changed. The session record is documented in [Phase 13 Session 3 — Production Susceptibility Map Integration](Docs/phase13_session3_production_susceptibility_map_integration.md).


**Session 4 completed — Map and Manual Location Selection:** Implemented map-click capture through Streamlit-Folium and manual WGS 84 latitude/longitude entry using one shared pending-selection state. Both methods display the selected coordinates and marker, switching methods replaces the pending selection, and invalid numeric or out-of-range coordinates are rejected. Coordinate parser tests passed and the user reported all eight browser interaction checks passed. No assessment is triggered. Full boundary, production-raster coverage and NoData validation, coordinate-to-production-cell resolution, and interpreter integration remain future work. The session record is documented in [Phase 13 Session 4 — Location Selection](Docs/phase13_session4_location_selection.md).

**Session 5 completed — Spatial Location Validation:** Implemented ordered WGS 84 parsing, EPSG:4326-to-EPSG:32737 transformation, Nairobi boundary coverage, original continuous production-raster extent, and valid-data/NoData checks. Analytical row and column indices are resolved from the original production raster transform, never from the display raster. The focused standard-library test suite passed all 17 tests, including outside-boundary, outside-raster, NoData, and boundary-edge cases. A representative real Nairobi location (-1.2864, 36.8172) passed against production data and resolved to row 453, column 566. The user visually verified the validation result in the running Streamlit application. Compilation, dependency, whitespace, and interpreter-protection checks passed; no assessment or score is generated in this session. The session record is documented in [Phase 13 Session 5 — Spatial Location Validation](Docs/phase13_session5_spatial_location_validation.md).


**Session 6 completed — Interpreter Integration and Assessment Results:** Connected validated production-cell selections to the existing interpreter through the application assessment service. Added a results view for score-verification status, stored and reconstructed scores, weighted factor contributions, interpretation, and limitations. The user confirmed a successful Nairobi assessment and browser checks for rejecting an outside-Nairobi location and clearing a stale result after selecting a new location. The interpreter and production analytical inputs were not changed. The session record is documented in [Phase 13 Session 6 — Interpreter Integration and Assessment Results](Docs/phase13_session6_interpreter_integration_and_assessment_results.md).

**Session 7 completed — Results, Clear and Retry Interactions:** Added a clear-results control that preserves the selected location, supports reassessment of the same location, clears stale results when a new location is selected, and offers a retry action after an assessment failure. The user confirmed the requested local browser interaction checks passed. Only the application entry point was changed; the interpreter, assessment service, results view, and production analytical inputs were not modified. The session record is documented in [Phase 13 Session 7 — Results, Clear and Retry Interactions](Docs/phase13_session7_results_clear_and_retry_interactions.md).

**Session 8 completed — Integration Testing and Phase Closeout:** Python source compilation passed; the automated suite reported 138 passed and 3 subtests passed with no failures; Git whitespace validation passed; the local Streamlit application launched successfully; and the user confirmed the valid-assessment, clear/reassess, location-change, and invalid-location browser workflows. The error/retry interaction had already been verified during Session 7. Six untracked local files were preserved and excluded from the documentation update. No interpreter, production raster, AHP weight, or model calculation was changed. Phase 13 is accepted and closed. The closeout record is documented in [Phase 13 Session 8 — Integration Testing and Phase Closeout](Docs/phase13_session8_integration_testing_and_phase_closeout.md).

**Purpose (achieved):** Build the first working application on top of the completed geospatial engine.

**Delivered scope:**
- Implemented the Streamlit interface and interactive Nairobi County susceptibility map.
- Added map-click and WGS 84 coordinate-based location selection.
- Transformed and validated selected locations against the Nairobi boundary and original production raster, including valid-cell and NoData checks.
- Loaded and reused production model inputs through the established input-loading process.
- Connected valid selections to `run_interpreter_workflow(model_inputs, row, column)` without duplicating analytical calculations.
- Presented score-verified susceptibility results, factor contributions, deterministic interpretation, and scientific limitations.
- Added clear, reassessment, location-change and retry interactions.

**Phase 13 outcome:** Delivered and accepted. The local application connects map/manual location selection to spatial validation and the existing production interpreter, presents score-verified results and limitations, and supports clear, reassessment and retry interactions. Phase 13 was formally closed after Session 8 integration checks on 14 December 2026. See the [Phase 13 closeout record](Docs/phase13_session8_integration_testing_and_phase_closeout.md).

### Phase 14 — End-to-End Testing, Quality and Usability

**Purpose:** Verify that the complete user-facing experience behaves correctly, not just that individual Python modules pass tests.

**Progress and acceptance as of 17 December 2026 — Phase 14 completed:**

- **Session 1 completed:** reviewed the existing tests and application architecture, established the coverage matrix, recorded the 138-test / 3-subtest baseline, and prioritized application-layer gaps. See the [Session 1 testing strategy](Docs/phase14_session1_end_to_end_testing_strategy_and_coverage_matrix.md).
- **Session 2 completed:** added `tests/test_assessment_service.py` and `tests/test_results_view.py` to test validation, interpreter handoff, score-verification gating, result rendering and limitations. The full regression suite reported **158 passed, 15 subtests passed, zero failures**. See the [Session 2 test report](Docs/phase14_session2_assessment_service_and_results_view_testing.md).
- **Session 3 completed:** added seven Streamlit application interaction tests and corrected the assessment-failure rerun behaviour so the retry action appears immediately. The full regression suite reported **165 passed, 15 subtests passed, zero failures**. The user confirmed the main browser interactions, including clearing stale results when selecting a different location. See the [Session 3 application interaction test report](Docs/phase14_session3_streamlit_application_interaction_testing.md).
- **Session 4 completed:** added 20 tests for map rendering and spatial-resource initialization, including missing resources, invalid spatial metadata, NoData handling, boundary validation and read-only masks. The full regression suite reported **185 passed, 15 subtests passed, zero failures**. See the [Session 4 map and spatial resource test report](Docs/phase14_session4_map_view_and_spatial_resource_initialization_testing.md).
- **Session 5 completed:** completed two real browser assessments at different valid Nairobi locations. The first resolved to production raster cell row 453, column 566, with susceptibility index 0.753914 and reconstructed score 0.75391442. The second resolved to row 355, column 909, with index 0.882261 and reconstructed score 0.88226062. Both assessments passed score verification within the 1.00e-05 tolerance. Selecting the second location cleared the previous assessment. The user confirmed the factor contributions, interpretation and scientific limitations were visible. Final regression reported **185 passed and 15 subtests passed, zero failures**; Python compilation and `git diff --check` passed. See the [Session 5 end-to-end validation and Phase 14 closeout report](Docs/phase14_session5_end_to_end_validation_and_phase_closeout.md).

**Session 6 disposition:** No separate technical test remained after the Session 5 acceptance work. Formal review and documentation closeout were included in Session 5; no unperformed Session 6 is claimed.

**Phase 14 deliverable:** completed. The application has automated application-layer coverage, documented real browser journeys, verified interpreter-consistent results and visible scientific limitations.

**Acceptance gate:** Met on 17 December 2026. The end-to-end user journey was demonstrated at two different locations, numerical outputs passed reconstruction verification, known limitations were visible, and the final regression and quality checks passed.

### Phase 15 — Deployment and Reproducible Delivery

**Purpose:** Make the application accessible in a controlled, repeatable way.

Planned work:
- Evaluate an appropriate deployment target based on data size, access requirements, cost, and maintenance.
- Prepare reproducible environment and dependency instructions.
- Define how required geospatial data are supplied, stored, and accessed, respecting data licensing and repository size.
- Configure deployment settings safely and avoid committing secrets or private credentials.
- Deploy the application if a suitable and sustainable option is available.
- Run a post-deployment smoke test and document any operational constraints.

**Phase 15 deliverable:** a reproducible deployment package and, where feasible, an accessible working demonstration.

**Acceptance gate:** Another person can follow the setup or access instructions and use the application without undocumented local assumptions.

### Phase 16 — Documentation, Demonstration and Professional Portfolio Finalization

**Purpose:** Turn the completed technical work into a clear, credible professional project that can be evaluated by GIS, geospatial analysis, and GeoAI audiences.

Planned work:
- Finalize the README with the project purpose, architecture, workflow, technologies, setup, usage, results, and limitations.
- Document the application architecture and how it calls the reusable interpreter.
- Prepare concise user instructions and technical/reproducibility documentation.
- Capture clear application screenshots and prepare a short demonstration where useful.
- Review repository organization, commit history, licensing/data acknowledgements, and release materials.
- Prepare a portfolio case study describing the problem, methods, implementation, validation evidence, limitations, and lessons learned.
- Prepare concise project evidence suitable for GitHub and professional profiles.

**Phase 16 deliverable:** a polished, reproducible GitHub project with professional documentation and demonstrable portfolio evidence.

**Acceptance gate:** A technical reviewer can understand the problem, inspect the methods and evidence, run or view the application, and distinguish demonstrated capabilities from limitations.

### Essential completion path and optional enhancements

**Essential for the first complete project release:** Phases 12–16 above — requirements and design, working application, end-to-end testing, reproducible deployment or demonstration, and professional documentation/portfolio presentation.

**Optional future research and enhancements — not blockers for the first release:**
- Add independent flood reference observations from additional events.
- Investigate the mismatch observed in the May 2024 UNOSAT comparison.
- Evaluate alternative factor representations and defensible weighting strategies.
- Incorporate suitable dynamic information such as rainfall, antecedent wetness, river discharge, or drainage characteristics, if reliable data are available.
- Further separate physical susceptibility, hazard, exposure, and overall risk.
- Explore more comprehensive uncertainty analysis and probability calibration only if suitable observations and independent evaluation support it.

These enhancements should be considered as separately scoped research work. They must not delay the first complete application release or be presented as implemented capabilities.

**Scientific guardrail for every future phase:** The current MCDA output remains a relative susceptibility index, not a calibrated flood probability, real-time forecast, or complete measure of flood risk. Population remains an exposure-related factor, not a physical flood-generating mechanism. The negative or inconclusive findings from the existing UNOSAT comparison must remain visible and must not be tuned away to make the application appear more predictive.

**Roadmap status (17 December 2026):** Phases 1–14 are complete. Phase 14 was formally accepted and closed after two successful real browser assessments, score-verification checks, a final regression of 185 passed and 15 subtests passed, and successful compilation and whitespace validation. Phases 15–16 are planned and have not started.
## Additional Research Directions

- Obtaining independent reference observations for additional flood events.
- Investigating the causes of the observed mismatch between susceptibility scores and the May 2024 flood reference.
- Evaluating alternative factor representations and defensible weighting strategies.
- Incorporating suitable dynamic information, such as rainfall, antecedent wetness, river discharge, and drainage characteristics.
- Separating physical susceptibility, hazard, exposure, and overall risk.
- Evaluating uncertainty and spatial dependence more comprehensively.
- Considering probability calibration only if suitable observations and independent evaluation support it.
- Developing human-readable explanations and spatial queries that communicate uncertainty responsibly.

These are future research directions rather than capabilities already demonstrated by the current model.

Any future model revision should be documented, tested, and evaluated using a defensible validation strategy. A single event should not be used both to tune the model and to claim independent predictive performance.

---

# Project Development Philosophy

This project is being developed as more than a collection of GIS scripts.

It aims to demonstrate an end-to-end professional geospatial workflow involving:

```text
Data Acquisition
       |
       v
Data Validation
       |
       v
Spatial Preparation
       |
       v
Terrain and Hydrological Analysis
       |
       v
Factor Construction
       |
       v
Standardization and Alignment
       |
       v
MCDA Modelling
       |
       v
Independent Validation
       |
       v
Sensitivity and Uncertainty
       |
       v
Scientific Interpretation
       |
       v
GeoAI Development
       |
       v
Decision Support
```

The guiding principles are:

- Reproducibility
- Spatial correctness
- Explicit methodological decisions
- Automated validation
- Visual verification
- Modular code
- Clear documentation
- Version control
- Explainability
- Honest interpretation of negative findings
- Progressive quality assurance

The project deliberately separates model generation, validation, and interpretation so that a successful computational result is never automatically treated as proof of real-world predictive performance.

---

# Author

**Dorothy Stephanie**

GIS | Remote Sensing | Spatial Data Science | Python for Geospatial Analysis | GeoAI

GitHub: [StephanieDorothy](https://github.com/StephanieDorothy)

---

# License

This project is developed for educational, research, portfolio, and professional-development purposes.

The repository's source code, methodology, and documentation demonstrate reproducible geospatial analysis, spatial modelling, validation, and decision-support development. Any formal open-source licensing terms should be defined by the repository's actual license file.

---

# Project Status at a Glance

```text
GEOAI FLOOD RISK DECISION AGENT
Study Area: Nairobi County, Kenya
Analysis CRS: EPSG:32737

Phase 1   Data Acquisition                  COMPLETED
Phase 2   Data Validation                   COMPLETED
Phase 3   Analysis-Ready Data               COMPLETED
Phase 4   Terrain and Hydrological Analysis COMPLETED
Phase 5   Flood-Conditioning Factors        COMPLETED
Phase 6   Factor Standardization            COMPLETED
Phase 7   Spatial Alignment                 COMPLETED
Phase 8   MCDA Susceptibility Modelling     COMPLETED
Phase 9   Diagnostics and External
          Validation                        COMPLETED
Phase 9   Final Documentation and Handoff   COMPLETED
Phase 10  Deterministic Interpretation      COMPLETED
Phase 10  Integration Testing               COMPLETED
Phase 10  Documentation and Integration      COMPLETED

Phase 11  Production Raster Integration      COMPLETED - SESSIONS 1-7 ACCEPTED
          and End-to-End Validation

CURRENT STATUS:
Phases 1–14 are complete.
Phase 14 — End-to-End Testing, Quality and Usability — COMPLETED and formally closed on 17 December 2026.
The final Phase 14 regression suite reports 185 passed and 15 subtests passed, with zero failures.
The local application displays the production susceptibility map, supports map/manual location selection, validates locations against the original production data, invokes the existing interpreter, displays verified assessment results, and supports clear, reassessment, and retry interactions. Phase 13 integration testing and closeout are documented in Docs/phase13_session8_integration_testing_and_phase_closeout.md.
Phase 11 acceptance is documented in Docs/phase11_production_raster_integration.md.
Phase 12 Session 5 inventory is documented in Docs/phase12_data_and_interpreter_inventory.md.

PHASE 10 STATUS:
Deterministic interpretation, regression testing, and technical
documentation are complete.

PHASE 11 ACCEPTANCE:
Sessions 1–7 completed. The reusable workflow, production CLI, production multi-cell checks, and complete 121-test interpreter regression suite passed. No production analytical outputs or AHP weights were modified.

PHASE 12 ACCEPTANCE:
Sessions 1–5 completed. Requirements, UX, interaction behaviour, architecture and production data/interpreter integration inventory accepted.

PHASE 13 ACCEPTANCE:
Sessions 1–8 completed. The local Streamlit/Folium application was integrated with spatial validation and the existing interpreter. Phase 13 closeout was accepted on 14 December 2026.

PHASE 14 ACCEPTANCE:
Sessions 1–5 completed and Phase 14 formally closed on 17 December 2026. Automated coverage includes assessment-service, results-view, Streamlit interaction, map-view and spatial-resource initialization tests. Two real browser assessments at different locations completed successfully; both passed score reconstruction verification, and selecting a new location cleared the previous result. The user confirmed that factor contributions, interpretation and scientific limitations were visible. Final regression: 185 passed, 15 subtests passed, zero failures. Python compilation and Git whitespace checks passed. No production analytical inputs, AHP weights or interpreter calculations were changed during the validation.
```

**Scientific qualification:** The current MCDA scores are relative susceptibility indices, not calibrated flood probabilities. The evaluated UNOSAT comparison did not demonstrate the expected positive relationship between higher susceptibility scores and observed flooding. The temporal mismatch between the 2021 model inputs and the May 2024 reference data is also an important limitation. These findings remain part of the project's documented evidence and guide future development.