# Phase 13 — Session 6: Interpreter Integration and Assessment Results

**Status: Complete**

## Session goal

Connect the validated application location to the existing production interpreter, display its verified susceptibility assessment and factor explanations, and confirm that the interface does not retain stale results when the selected location changes.

The session integrates the application with the existing interpreter. It does not modify, regenerate, or recalibrate the analytical model or production inputs.

## Implementation

### `src/app/assessment_service.py`

Implemented the application service that:

- Loads the authoritative interpreter inputs through a cached resource loader.
- Accepts only a successful spatial-validation result.
- Checks the result structure and requires `valid is True` and `status == "valid"`.
- Validates that row and column are integer indices, excluding Boolean values.
- Rejects negative indices.
- Passes the validated production raster row and column to the existing `run_interpreter_workflow`.

The service uses the production cell identified by the location-validation stage. It does not derive analytical indices from the reprojected display map.

### `src/app/results_view.py`

Implemented the assessment-results presentation using the existing interpreter workflow output.

The results view presents:

- Score-verification status.
- Stored and reconstructed susceptibility scores.
- Absolute reconstruction difference and configured tolerance.
- Ranked weighted factor contributions.
- Overall interpretation and dominant factor.
- The distinction between physical susceptibility factors and population-related exposure.
- The interpreter's stated limitations.

If score verification fails, the view presents diagnostic information and does not present the result as a verified assessment.

### `src/app/app.py`

Connected the location-validation interface, explicit assessment action, and results view.

The application:

- Presents an **Assess selected location** action only for a successfully validated location.
- Runs the interpreter only after the user explicitly requests an assessment.
- Stores the latest assessment in Streamlit session state.
- Clears the previous assessment when a new location is selected.
- Displays the current assessment through the results view.
- Clears a failed or interrupted assessment rather than retaining an older result as though it belonged to the current selection.

## Local application verification

The user launched the Streamlit application locally and successfully assessed a valid Nairobi location.

The displayed result included:

| Assessment property | Observed result |
|---|---:|
| Selected latitude | -1.2864 |
| Selected longitude | 36.8172 |
| Production raster row | 453 |
| Production raster column | 566 |
| Projected CRS | EPSG:32737 |
| Cell-centre easting | 257097.556 m |
| Cell-centre northing | 9857701.435 m |
| Susceptibility index | 0.753914 |
| Reconstructed score | 0.75391442 |
| Absolute difference | 0.0000000000 |
| Verification tolerance | 0.00001 |
| Verification status | Passed |
| Largest weighted contribution | Distance to rivers |
| Largest weighted contribution value | 0.408627 |

The selected WGS 84 coordinate and the projected cell-centre coordinate describe different things: the former is the user-selected point, while the latter is the centre of the production raster cell selected for analysis.

The results view displayed the factor-contribution interpretation and the model limitations. Population was correctly described as an exposure-related consideration rather than a physical flood-generating mechanism.

## Manual interaction tests

The user completed both browser checks against the running local application.

### Test 1 — Reject a location outside Nairobi County

**Action:** The user entered coordinates in Kiambu County and submitted the location for validation.

**Observed result:**

- The application rejected the location.
- It displayed that the location is outside Nairobi County.
- It instructed the user to enter coordinates within Nairobi County.
- The location was not eligible for assessment.

**Result: PASS — user-confirmed browser test.**

### Test 2 — Clear an old assessment after selecting a new location

**Action:** The user assessed a valid Nairobi location, then selected a different location.

**Observed result:**

- The previous assessment disappeared after the new location was entered.
- The previous score was not left on screen as though it belonged to the newly selected location.
- The new location could be validated and assessed as a separate action.

**Result: PASS — user-confirmed browser test.**

## Code and environment checks

The following commands were run locally:

```powershell
python -m compileall -q .\src\app
python -c "from src.app.assessment_service import assess_validated_location; from src.app.results_view import render_assessment_results; print('Assessment integration imports: PASS')"
git diff --check
git diff --exit-code -- .\src\interpreter\
```

Observed output included:

```text
Assessment integration imports: PASS
```

The Git whitespace check completed without a reported error. The interpreter diff check produced no differences. Git also printed a Windows LF-to-CRLF working-copy notice for `src/app/app.py`; this is a line-ending notice, not a compilation failure.

The browser assessment and two interaction tests were manually verified by the user. This session did not add a dedicated automated test suite for the new assessment service or results view; broader application integration testing remains part of the subsequent quality phase.

## Analytical and data-protection boundaries

- The existing `src/interpreter` implementation remains unchanged.
- The original production rasters, AHP weights, classification thresholds, and analytical calculations remain unchanged.
- The assessment service passes the validated production row and column to the existing interpreter workflow.
- The display map is not used to derive analytical cell indices.
- Population remains identified as an exposure-related factor, not a physical flood-generating mechanism.
- The displayed index is a relative susceptibility score, not a calibrated flood probability, operational forecast, or warning.
- The existing limitations and external-comparison caveats remain applicable.

## Acceptance

**Session 6 accepted:** the Streamlit application successfully invokes the existing interpreter for a validated Nairobi production cell, displays a score-verified assessment and its interpretation, rejects an outside-county location, and clears an earlier assessment when a new location is selected. Compilation and integration-import checks passed, and no interpreter changes were detected.

Phase 13 continues with the remaining application interaction, integration-quality, and closeout work.
