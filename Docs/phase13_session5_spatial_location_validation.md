# Phase 13 — Session 5: Spatial Location Validation

**Status: Complete**

## Session goal

Validate a pending WGS 84 location against the authoritative Nairobi County boundary and the original production susceptibility raster, identify the corresponding production raster cell, and reject locations outside the boundary, outside raster coverage, or on NoData cells.

This session does not run the analytical interpreter or generate a susceptibility assessment.

## Validation sequence

The location service applies the following ordered checks:

1. Parse latitude and longitude as finite numeric values and enforce WGS 84 geographic ranges.
2. Transform the coordinate from EPSG:4326 to the production analysis CRS, EPSG:32737.
3. Check whether the projected point is covered by the Nairobi County boundary geometry. Boundary-edge points are included through the geometry `covers` predicate.
4. Resolve the row and column using the affine transform of the original continuous production raster, not the display raster.
5. Reject row/column positions outside the original raster dimensions.
6. Check the original production raster's valid-data mask and reject NoData cells.

The original production raster remains authoritative for analytical cell selection. The map's display reprojection and pixel grid are not used to derive analytical row/column indices.

## Implementation

### `src/app/location_service.py`

Implemented:

- `LocationDataError` for resource and data configuration failures.
- `parse_wgs84_coordinates(latitude, longitude)` for numeric, finite, and geographic-range validation.
- Cached, read-only loading of the Nairobi boundary, original continuous susceptibility raster, raster valid-data mask, metadata, and EPSG:4326-to-EPSG:32737 transformer.
- `validate_wgs84_location(latitude, longitude, resources=None)` for the complete spatial validation sequence.

The production resource loader checks that the boundary and raster are available and compatible with EPSG:32737. It verifies the continuous raster's single-band float32 structure and expected NoData value (-9999). The valid-data mask is held read-only in memory for repeated location checks.

The validation result reports a distinct status for invalid coordinates, outside-boundary locations, outside-raster locations, NoData cells, and valid production cells. Successful results include the WGS 84 coordinates, projected easting/northing, and zero-based production raster row and column.

### `src/app/app.py`

Integrated the spatial validation result into the assessment panel. The selected location is presented with its WGS 84 coordinates, selection method, projected EPSG:32737 coordinates, and original production raster cell when validation succeeds. A clear validation status is displayed.

The interface explicitly communicates that interpreter-backed assessment will be implemented in a subsequent session. Location selection and spatial validation do not trigger the interpreter.

## Automated unit tests

The focused test suite uses Python's standard-library `unittest` runner because `pytest` is not installed in the project environment. No additional test dependency was installed.

Command:

```powershell
python -m unittest discover -s tests -p "test_location_service.py" -v
```

**Result: 17 tests passed.**

Coverage includes:

- Valid WGS 84 coordinate parsing.
- Geographic range limits.
- Missing, empty, and non-numeric inputs.
- Latitude and longitude values outside their allowed ranges.
- NaN and positive/negative infinity.
- Valid production-cell lookup.
- Outside-Nairobi boundary rejection.
- Inside-boundary but outside-raster rejection.
- NoData-cell rejection.
- Inclusion of a boundary-edge point in the boundary coverage check.

## Production-data verification

The actual production boundary and continuous susceptibility raster were loaded and used to validate the representative Nairobi coordinate:

| Property | Result |
|---|---:|
| Latitude | -1.2864 |
| Longitude | 36.8172 |
| Projected CRS | EPSG:32737 |
| Easting | 257110.720 m |
| Northing | 9857710.001 m |
| Production raster row (zero-based) | 453 |
| Production raster column (zero-based) | 566 |
| Production raster valid cells | 553,860 |
| Validation status | Valid |

The location passed the Nairobi boundary, raster coverage, and NoData checks against the actual production data.

## Streamlit browser verification

The user launched the local Streamlit application and visually confirmed that the spatial-validation section displayed:

- The selected WGS 84 latitude and longitude.
- The selection method (manual).
- A successful spatial-validation message.
- Projected easting and northing in EPSG:32737.
- The original production raster cell (row 453, column 566).
- Confirmation that boundary, raster coverage, and NoData checks passed.
- A clear statement that interpreter-backed assessment is deferred to a subsequent session.

The uploaded browser screenshot records this successful interface check. This is user-reported manual visual verification.

## Final quality and protection checks

The following commands completed successfully:

```powershell
python -m compileall -q .\src\app .\tests\test_location_service.py
python -m pip check
git diff --check
git diff --exit-code -- .\src\interpreter
```

Results:

- Application and focused test compilation: PASS.
- Dependency consistency: PASS; no broken requirements found.
- Git whitespace check: PASS.
- Interpreter protection check: PASS; no differences under `src/interpreter`.
- Focused location-service tests: 17/17 PASS.

Git emitted standard Windows LF-to-CRLF working-copy notices for the modified application files. These were line-ending notices, not failures.

## Scientific and analytical protections

- The original continuous susceptibility raster is used for cell lookup; the classified display layer is not used as the analytical grid.
- The display raster's reprojection/resampling does not determine analytical row/column indices.
- The existing interpreter, production rasters, AHP weights, classification thresholds, and model calculations were not changed.
- No susceptibility score or interpretation is generated in this session.
- The model remains a relative susceptibility decision-support framework, not a calibrated flood probability or operational forecast.

## Acceptance

**Session 5 accepted:** the application validates WGS 84 coordinates, transforms them to EPSG:32737, checks Nairobi boundary coverage, checks the original production raster extent and valid-data mask, identifies the authoritative production cell, displays the result in Streamlit, and passes all 17 focused unit tests and final protection checks. Interpreter integration remains the next session's work.
