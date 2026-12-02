# Phase 12 — Technical Architecture and Feasibility

**Status:** Session 4 completed; architecture approved  
**Project:** GeoAI Flood Risk Decision Agent  
**Study area:** Nairobi County, Kenya  
**Primary analytical CRS:** EPSG:32737  
**Development target:** Local Windows development and testing  
**Implementation status:** Not started

---

## 1. Purpose

This document records the approved technical architecture for the first user-facing release of the GeoAI Flood Risk Decision Agent.

The architecture connects the existing production geospatial data and deterministic interpreter to a local interactive application. It is designed to preserve the analytical work completed in Phases 1–11, avoid duplicating analytical calculations, and support the requirements, wireframe, and interaction behaviour approved in Phase 12 Sessions 1–3.

This is an architecture specification, not evidence that the application has already been implemented or tested.

## 2. Approved architecture decisions

### Decision 1 — Overall architecture

Use a modular, single-process Streamlit application for the first release, with Folium and Streamlit-Folium providing the interactive map experience.

The existing deterministic interpreter remains the sole analytical engine. The application coordinates user interaction, location validation, workflow invocation, and presentation; it does not recreate the susceptibility model.

### Decision 2 — Application module structure

The application will have five responsibility-focused modules:

| Module | Responsibility |
|---|---|
| `app.py` | Streamlit entry point, screen layout, and coordination of the application flow |
| `map_view.py` | Folium map, display-only susceptibility overlay, county boundary, legend, and map-click capture |
| `location_service.py` | Coordinate validation and transformation, boundary checks, production-raster coverage checks, and analytical cell identification |
| `assessment_service.py` | Invocation of the existing interpreter, reconstruction-verification gate, and preparation of verified results for presentation |
| `results_view.py` | Presentation of the susceptibility score/class, factor scores, weighted contributions, dominant factor, explanation, and relevant limitations |

The existing `src/interpreter/` package remains separate and unchanged. The application imports and reuses its established components and workflow.

### Decision 3 — Geospatial data loading and caching

The application must load and validate its required production datasets before enabling assessment. These include the classified susceptibility raster, the five factor rasters, the Nairobi County boundary, and the spatial metadata required for correct coordinate and cell handling.

Use Streamlit resource caching (`st.cache_resource`) for reusable geospatial resources, avoiding repeated expensive initialization during subsequent assessments. The cache lifecycle and scope must be configured deliberately for the selected Streamlit version: the default resource cache may be shared across sessions and must not be assumed to be session-isolated.

Resource handles must be treated as read-only. Do not allow one user's interaction or an application operation to mutate a cached production dataset. Avoid unnecessary duplicate loading of large rasters.

Initialization must fail clearly if required data are missing, unreadable, spatially incompatible, or otherwise invalid. The application must not silently substitute data or modify production inputs.

### Decision 4 — Application state

Use `st.session_state` for temporary interaction and assessment state, including:

- Current pending WGS 84 latitude and longitude.
- Corresponding projected coordinates in EPSG:32737.
- Validated production-raster row and column.
- Current selection marker and selection status.
- Assessment processing status.
- Verified assessment results.
- Validation and processing error messages.

Keep session state separate from resource caching. A new selection replaces the pending selection; beginning an assessment clears previous results; results are exposed only after successful verification. Clearing the assessment resets the selection and result state without requiring production data to be reloaded.

### Decision 5 — Map rendering and raster handling

Use Folium for the interactive map, with Streamlit-Folium connecting map interaction to the Streamlit application.

Display the existing classified susceptibility surface with its five established classes, thresholds, and colours, together with the Nairobi County boundary, persistent legend, navigation controls, and selected-location marker.

The displayed susceptibility layer may be reprojected and resampled to an appropriate display resolution to improve browser rendering. This is a visualization-only derivative. It must not replace, overwrite, or become an analytical input in place of the original production raster.

The original production raster remains authoritative for all analytical cell selection and assessment.

### Decision 6 — Coordinate transformation and analytical cell identification

Both map-click selection and manual WGS 84 coordinate entry must follow the same location-validation pathway.

For a map click:

1. Capture the clicked geographic latitude and longitude from the map interaction event.
2. Validate that the coordinates are numeric, finite, and within valid WGS 84 latitude/longitude ranges.
3. Transform the coordinates from EPSG:4326 to EPSG:32737 using PyProj.
4. Check the transformed location against the Nairobi County boundary.
5. Use the original production raster's georeferencing and Rasterio to identify the corresponding production row and column.
6. Check production-raster coverage and the cell's validity/NoData status.
7. Enable explicit assessment only after validation succeeds.

The display raster's pixel indices must never be used to identify the analytical cell. Reprojection, resampling, resolution changes, grid origin, and alignment can make display-grid indices differ from production-grid indices. Geographic coordinates captured from the click are the bridge between the display and the original production grid.

The application must not infer a precise analytical cell from a display pixel. Both map-click and manual-coordinate selection must resolve to the same original production grid.

### Decision 7 — Error handling and reliability

Implement explicit error handling at three levels:

| Level | Examples | Required behaviour |
|---|---|---|
| Data initialization | Missing/unreadable raster, invalid boundary, incompatible CRS | Prevent assessment and show a clear initialization error |
| Location validation | Invalid coordinates, outside Nairobi County, outside valid raster coverage, NoData cell | Reject the location and explain the specific reason |
| Assessment execution | Interpreter exception, reconstruction mismatch, unexpected processing failure | Show failure status; do not expose unverified or stale results |

User-facing messages should be understandable and should not expose unnecessary Python tracebacks. Technical details should be retained through appropriate application logging for debugging.

NoData must never be silently converted to zero. A failed new assessment must not leave a previous location's result appearing current.

### Decision 8 — Interpreter integration and results

The existing interpreter is the sole source of analytical calculations and deterministic explanations.

The `assessment_service.py` module will:

1. Receive a validated production-raster row and column.
2. Invoke the existing reusable interpreter workflow with the already loaded model inputs.
3. Receive the interpreter's factor evidence, weighted contributions, reconstructed score, verification outcome, dominant factor, and deterministic explanation.
4. Require successful reconstruction verification before returning displayable results.
5. Pass the verified result structure to `results_view.py`.

The interface must not independently recalculate susceptibility scores, factor scores, weighted contributions, dominant factors, or explanations.

The results presentation must keep factor scores distinct from weighted contributions. It must use actual values returned by the interpreter and the existing production classification, not illustrative or independently derived values.

### Decision 9 — Testing boundaries and protection of existing analytics

Testing will cover four areas:

| Testing area | Required coverage |
|---|---|
| Location service | Coordinate validation/transformation, boundary checks, production cell identification, raster coverage, and NoData |
| Map interface | Susceptibility overlay and legend, map clicks, coordinate capture, marker behaviour, and display preparation |
| Assessment service | Correct interpreter invocation, result handling, reconstruction-verification gate, and safe failure behaviour |
| Full application | End-to-end selection, validation, assessment, results presentation, repeat selection, and clearing |

The following protection rules apply:

1. Existing interpreter regression tests must continue to pass.
2. The application must reuse the existing production rasters and analytical modules.
3. Application development and tests must not modify production rasters, AHP weights, susceptibility outputs, or scientific assumptions.
4. A failed reconstruction check must prevent results from being displayed.
5. Use temporary test data, controlled fixtures, or mocks where appropriate; do not use production outputs as writable test targets.
6. Test display-raster preparation separately from analytical processing.

## 3. Approved application flow

The approved high-level workflow is:

```text
Application starts
       |
       v
Load and validate production geospatial resources
       |
       v
Display Nairobi boundary and classified susceptibility map
       |
       v
User selects location on map OR enters WGS 84 coordinates
       |
       v
Validate coordinates and transform EPSG:4326 -> EPSG:32737
       |
       v
Check county boundary and original production-raster coverage
       |
       v
Identify production row/column and reject NoData
       |
       v
User explicitly confirms assessment
       |
       v
Clear previous result and show processing state
       |
       v
Call existing deterministic interpreter workflow
       |
       v
Check reconstruction verification
       |
       +---- Failure ----> Show error; display no assessment result
       |
       v
Return verified result to results presentation
       |
       v
User may select another location or clear assessment
```

The map's display-only raster is used for visualization and interaction context. The clicked geographic coordinates—not display pixel indices—are passed to the location service. The location service resolves the analytical cell against the original production raster.

## 4. Responsibility boundaries

The architecture maintains three distinct concerns:

- **Presentation:** Streamlit and Folium display controls, map layers, markers, status, and returned results.
- **Application coordination:** location and assessment services validate requests, manage the user workflow, and enforce the verification gate.
- **Analysis:** the existing interpreter and production datasets remain responsible for analytical evidence, weighting, reconstruction, and explanation.

This separation allows map layout or presentation changes without changing the analytical engine. It also allows location and application behaviour to be tested independently of the full interface.

## 5. Scientific and operational guardrails

The application must preserve the established interpretation of the model:

- The output is a relative flood-susceptibility index, not a calibrated flood probability.
- It is not a real-time flood forecast or a complete flood-risk assessment.
- Population is an exposure-related factor, not a physical flood-generating mechanism.
- The limitations and inconclusive/negative finding from the May 2024 UNOSAT comparison must remain visible and must not be tuned away.
- Successful numerical reconstruction demonstrates computational consistency, not predictive accuracy.

The first release remains a local Windows application. Deployment is reserved for Phase 15. The first release does not introduce accounts, a database, persistent assessment history, bulk assessment, live monitoring, or model retraining.

## 6. Implementation status and next phase

All nine Session 4 architecture decisions have been approved and are recorded here. Phase 12 is still in progress until its remaining requirements and design work are completed and accepted.

No application code has been implemented as part of this session. Phase 13 will implement the approved architecture only after the Phase 12 design gate is complete.

## 7. Session 4 acceptance record

Session 4 is complete when this document is committed and synchronized with the repository. The approved decisions are:

1. Modular, single-process Streamlit application with Folium mapping.
2. Five responsibility-focused application modules; existing interpreter kept separate.
3. Validated, reusable geospatial resources with deliberate cache lifecycle and read-only handling.
4. Streamlit Session State for temporary selection and assessment state.
5. Display-only reprojection/resampling of the classified map; original production raster retained for analysis.
6. PyProj and Rasterio resolve clicked or manually entered coordinates to the original production grid.
7. Explicit initialization, location-validation, and assessment-execution error handling.
8. Existing interpreter is the sole analytical engine; only verified results are presented.
9. Four testing areas and six protection rules preserve the analytical baseline.
