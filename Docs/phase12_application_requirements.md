# Phase 12 — Application Requirements Specification

**Project:** GeoAI Flood Risk Decision Agent  
**Study area:** Nairobi County, Kenya  
**Version:** 1.0  
**Status:** Session 1 requirements approved; Phase 12 remains in progress  
**Development environment:** Local Windows development and testing

---

## 1. Application purpose

The GeoAI Flood Risk Decision Agent is an interactive geospatial decision-support application designed to help county GIS and disaster-risk analysts explore relative flood susceptibility across Nairobi County, examine the factors influencing individual locations, and obtain transparent, evidence-based explanations to support spatial planning and risk-assessment discussions.

The application will reuse the existing analytical interpreter rather than implement a separate susceptibility calculation.

## 2. Intended users

**Primary users**
- County GIS analysts.
- County disaster-risk analysts.

**Potential secondary users**
- Urban planners and planning officers.
- Humanitarian and development organisations.
- GIS researchers and students.

## 3. First-release functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Display the Nairobi County study area. | Essential |
| FR-02 | Display the existing classified susceptibility raster. | Essential |
| FR-03 | Display a clear legend using existing classifications. | Essential |
| FR-04 | Allow direct map-based location selection. | Essential |
| FR-05 | Allow manual WGS 84 latitude/longitude entry. | Essential |
| FR-06 | Transform coordinates to EPSG:32737 for raster lookup. | Essential |
| FR-07 | Validate administrative boundaries and raster coverage. | Essential |
| FR-08 | Assess one location at a time. | Essential |
| FR-09 | Display the verified susceptibility score and class. | Essential |
| FR-10 | Display all five factor scores. | Essential |
| FR-11 | Display weighted contributions and the dominant factor. | Essential |
| FR-12 | Generate a deterministic natural-language explanation. | Essential |
| FR-13 | Display scientific assumptions and limitations. | Essential |
| FR-14 | Handle invalid inputs, missing data, and processing failures safely. | Essential |
| FR-15 | Allow selection of another location and obtain a new assessment. | Essential |

## 4. User journey

1. The analyst opens the application.
2. The analyst views the Nairobi County susceptibility map and legend.
3. The analyst selects a location on the map or enters WGS 84 coordinates.
4. The application validates the location and identifies the corresponding production raster cell.
5. The application invokes the existing interpreter workflow.
6. The application verifies the reconstructed susceptibility score.
7. The application presents the score, classification, factor evidence, weighted contributions, and explanation.
8. The analyst reviews the limitations and may select another location.

## 5. Assessment presentation

The first release will use one complete assessment view containing:
- Interactive Nairobi County map.
- Selected-location marker.
- Susceptibility score and existing classification.
- Five factor scores: elevation, slope, distance to rivers, land cover, and population.
- Weighted contribution analysis.
- Dominant factor.
- Deterministic interpretation.
- Scientific limitations and data cautions.

Factor scores and weighted contributions must be presented as separate quantities.

## 6. Map requirements

- Use the existing production susceptibility raster.
- Retain the existing susceptibility classification scheme and thresholds.
- Display the Nairobi County boundary and a clear legend.
- Display the currently selected location.
- Provide sufficient geographic context for spatial interpretation.

## 7. Spatial input and validation

- Accept map selections and manual WGS 84 latitude/longitude coordinates.
- Transform input coordinates into EPSG:32737.
- Use the production raster's georeferencing and grid to identify the corresponding cell.
- Reject locations outside Nairobi County.
- Distinguish locations without valid raster coverage from locations containing NoData.
- Never generate an assessment from an invalid cell.

## 8. Analytical integration

The application must reuse:
- The existing input loader and validation procedures.
- Existing production factor rasters.
- The existing susceptibility raster.
- `run_interpreter_workflow(model_inputs, row, column)`.

The interface must not independently recalculate the AHP model, modify analytical weights, or alter production susceptibility outputs.

Normal assessment results must only be displayed after successful reconstruction verification.

## 9. Error handling

The application must handle:
- Invalid coordinate formats.
- Locations outside Nairobi County.
- Locations without valid raster coverage.
- NoData cells.
- Missing or unreadable production data.
- Interpreter failures.
- Failed reconstruction verification.

Errors must be communicated clearly, without presenting misleading or unverified results.

## 10. Non-functional requirements

- **Accuracy:** Displayed results agree with the existing analytical interpreter.
- **Reliability:** Invalid inputs and failed verification do not produce normal assessments.
- **Performance:** Load and validate production inputs once per application session where appropriate.
- **Usability:** Provide a straightforward workflow for GIS analysts.
- **Transparency:** Explain the meaning and limitations of the susceptibility index.
- **Reproducibility:** Document dependencies, setup, and application execution.
- **Maintainability:** Keep the user interface separate from the analytical engine.

## 11. Proposed technology direction

Preferred initial combination for evaluation:
- Streamlit — application interface.
- Folium — interactive map.
- Streamlit-Folium integration — map interaction.
- GeoPandas, Rasterio, and PyProj — geospatial processing.
- Existing interpreter modules — analytical interpretation.

Streamlit and Folium are the preferred starting combination, subject to evaluation during Phase 12. The final technology decision will be documented after the UX and technical evaluation.

## 12. Development environment

- Initial development and testing will take place locally on the user's Windows computer.
- The existing GitHub repository remains the project source of truth.
- Deployment and hosting decisions are reserved for Phase 15.

## 13. First-release exclusions

The following are outside the essential first-release scope:
- User authentication and accounts.
- Simultaneous multiple-location comparisons.
- Bulk CSV assessment.
- PDF report generation.
- Automated evacuation recommendations.
- Real-time rainfall and river monitoring.
- Machine-learning retraining.
- Native mobile application development.

These may be reconsidered after essential application delivery.

## 14. Acceptance criteria

The first application release must demonstrate:
1. Successful application startup using documented instructions.
2. Correct Nairobi County map and classified susceptibility display.
3. Correct map-based location selection.
4. Correct WGS 84 coordinate transformation and raster lookup.
5. Correct rejection of outside-boundary and NoData locations.
6. Successful integration with the existing interpreter.
7. Agreement between verified interpreter results and production susceptibility values.
8. Correct display of all five factor scores and weighted contributions.
9. Correct deterministic explanation.
10. Successful repeat-location selection.
11. Safe handling of missing data and failed verification.
12. Clear communication of scientific limitations.
13. No unintended modification of production analytical outputs.

## 15. Scientific guardrails

The application must consistently communicate that:
- The model produces a relative flood-susceptibility index.
- It is not calibrated flood probability.
- It is not a real-time flood forecast.
- Population is an exposure-related factor, not a physical flood-generating mechanism.
- The existing UNOSAT May 2024 comparison has temporal and reference-data limitations and did not establish the expected positive relationship.
- Computational reconstruction verification does not establish predictive accuracy.

No analytical changes should be made simply to obtain more favourable validation results.

---

## Session 1 completion record

**Completed:** Primary users, application purpose, first-release scope, user journey, assessment layout, map presentation, location-selection methods, spatial validation requirements, analytical integration, error handling, non-functional requirements, proposed technology direction, local development approach, and acceptance criteria.

**Confirmed design decisions:**
- Primary audience: county GIS and disaster-risk analysts.
- One complete assessment view with map and selected-location interpretation together.
- Both map selection and manual WGS 84 latitude/longitude entry.
- One location assessed at a time, with repeat selection supported.
- Existing classified susceptibility map and existing classification thresholds.
- Local Windows development and testing first; deployment reserved for Phase 15.

**Next:** Phase 12 Session 2 — Application Screen Layout and UX Wireframe.

**Status:** Session 1 complete. Phase 12 remains in progress; application implementation has not started.
