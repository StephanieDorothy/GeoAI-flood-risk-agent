# Phase 14 Session 1 — End-to-End Testing Strategy and Coverage Matrix

**Date:** 15 December 2026  
**Project:** GeoAI Flood Risk Decision Agent  
**Branch reviewed:** `main`  
**Session status:** Coverage review completed; no application or analytical code changed.

## 1. Session objective

Establish an evidence-based testing strategy for Phase 14 by reviewing the current automated tests and the Streamlit application on GitHub `main`. Identify what is already covered, what has only been checked manually, and where additional automated tests would reduce meaningful release risk.

## 2. Baseline

The user ran the existing test suite locally on 15 December 2026:

- **138 passed**
- **3 subtests passed**
- **0 failures**
- **22.93 seconds**

This is the Phase 14 regression baseline. It confirms the existing suite passes; it does not by itself establish that every Streamlit interaction or production resource-loading path has been tested.

## 3. Current coverage matrix

| Area | Existing evidence | Status | Phase 14 action |
|---|---|---|---|
| WGS 84 coordinate parsing | Valid values, missing/empty values, non-numeric values, geographic range limits, NaN and infinities in `tests/test_location_service.py` | Covered | Retain regression coverage |
| Spatial location validation | Valid point, outside Nairobi boundary, outside raster, NoData and boundary-edge behavior using synthetic resources | Covered | Add production-resource initialization checks where appropriate |
| Production spatial-resource initialization | `load_location_resources()` validates boundary and continuous raster metadata, geometry, CRS, NoData and valid cells; no dedicated tests for these initialization/error paths were identified in the reviewed test suite | Gap | Test missing, invalid and unreadable resources with isolated temporary fixtures/mocks |
| Raster-cell selection | Valid cell, negative/out-of-bounds indices, non-integer/boolean indices and invalid mask cell in `tests/test_cell_selector.py` | Covered | Retain regression coverage |
| Deterministic interpreter workflow | Successful integration, invalid cell, failed score verification, withheld ranking and deterministic explanation in `tests/test_interpreter_integration.py` | Covered | Preserve as protected analytical regression |
| Factor evidence, explanation and weighted contributions | Dedicated test modules exist for evidence, explanations, score verification and weighted contributions | Covered at component level | Keep existing tests in full regression run |
| Assessment service | `src/app/assessment_service.py` checks validation structure/status and integer raster indices, loads cached production inputs and delegates to the existing interpreter; no dedicated assessment-service test module was identified | Gap | Test validation guards, loader call and interpreter handoff with mocks |
| Streamlit state and interactions | Phase 13 browser checks covered successful assessment, clearing/reassessment, changing location, invalid location and retry behavior; no dedicated automated app-interaction test module was identified | Manual evidence; automation gap | Add focused state/interaction tests if they can be isolated reliably |
| Map display | `src/app/map_view.py` validates and prepares the classified display raster and boundary, creates the overlay and selected marker; no dedicated map-view test module was identified | Manual evidence; automation gap | Test display-layer validation and map construction with synthetic/mocked resources |
| Results presentation | `src/app/results_view.py` handles malformed/incomplete results, failed verification and verified result presentation; no dedicated results-view test module was identified | Gap | Test failure withholding and safe handling of malformed results |
| Complete user journey | Phase 13 browser checks provide manual evidence for key workflows; no automated full-app journey was identified in the reviewed tests | Manual evidence; automation gap | Combine focused service tests with a controlled Streamlit/AppTest journey if practical |

**Status meanings**
- **Covered:** Direct automated tests were found for the stated behavior.
- **Covered at component level:** Related components have tests, but this does not imply the whole application flow is covered.
- **Manual evidence:** The behavior was checked in the local browser, but no equivalent automated test was identified.
- **Gap:** No direct automated coverage was identified in the reviewed test suite.

## 4. Testing priorities

Implement additional tests in this order:

1. **Assessment service:** reject invalid or malformed validation results; reject boolean, non-integer and negative raster indices; verify that valid row/column values are passed to the existing interpreter; verify model loading/delegation without loading or changing production analytical data.
2. **Results view:** safely handle non-dictionary and incomplete results; withhold a successful presentation when score verification fails; render verified results and their limitations.
3. **Application state and interaction:** initialize missing state keys without overwriting existing state; ensure a new selection clears stale results/errors; ensure clearing preserves the selected location; ensure failed assessment state offers retry; prevent an old map click from overwriting a newer manual selection.
4. **Map view and resource initialization:** validate expected raster metadata, valid classes and NoData handling; confirm map construction and selected marker behavior using isolated test resources.
5. **End-to-end regression:** rerun the complete automated suite and repeat the documented browser journeys.

## 5. Protection rules

- The existing interpreter remains the sole analytical engine.
- Do not regenerate, recalibrate or modify production rasters, AHP weights, factor arrays or susceptibility scores during application testing.
- Use synthetic fixtures, temporary files and mocks for failure-path tests wherever possible.
- Do not interpret a passing unit test as proof of a complete browser journey.
- Keep the scientific qualification visible: the output is a relative susceptibility index, not a calibrated flood probability, real-time forecast or operational warning.
- Preserve existing local untracked files and avoid unrelated repository changes.

## 6. Acceptance evidence for Phase 14

Phase 14 will be considered complete only when:
- meaningful application-service and presentation failure paths have automated tests;
- the full existing regression suite passes with all new tests;
- key user journeys are repeated in the running application;
- outputs remain consistent with the existing interpreter and stored susceptibility values;
- no protected analytical inputs or model calculations have been changed; and
- limitations and test evidence are documented.

## 7. Session conclusion

The existing suite provides a sound foundation for coordinate validation, cell selection and deterministic interpreter behavior. The main remaining testing risk is the application layer connecting these components: assessment-service orchestration, Streamlit state transitions, map preparation and results presentation.

No source code or production analytical data was changed during this session. The next session should begin with isolated automated tests for `src/app/assessment_service.py`, followed by `src/app/results_view.py`.
