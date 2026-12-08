# Phase 13 — Session 4: Map and Manual Location Selection

**Status: Complete**

## Session goal

Implement the two approved first-release location input methods: selecting a location on the interactive map and entering WGS 84 latitude/longitude manually. Both methods must update one shared pending selection, display the selected coordinates and marker, and must not start an assessment automatically.

## Approved interaction behaviour

This session implements the Phase 12 interaction and architecture decisions for location selection:

- A map click captures the geographic latitude and longitude returned by Streamlit-Folium.
- Manual entry accepts WGS 84 latitude and longitude in decimal degrees.
- Both input methods update the same pending-location state in Streamlit Session State.
- The selected point is displayed as a marker on the map.
- Selected latitude and longitude are shown in the assessment panel.
- Switching between selection methods replaces the current pending selection.
- Invalid manual coordinates are rejected with a specific message and do not leave the previous selection presented as current.
- Selecting a location does not run the analytical interpreter or start an assessment.

The map uses the existing stable Streamlit-Folium component key. A remembered map-click signature prevents a previously returned `last_clicked` event from overriding a newer manually submitted coordinate pair during a subsequent rerun.

## Implementation

### 1. `src/app/location_service.py`

Implemented `parse_wgs84_coordinates(latitude, longitude)`.

The function:

- Requires both coordinate values.
- Converts the input values to floating-point numbers.
- Rejects non-numeric values.
- Rejects NaN and positive/negative infinity.
- Enforces latitude between -90 and +90 degrees.
- Enforces longitude between -180 and +180 degrees.
- Returns the validated latitude and longitude as decimal-degree floats.

### 2. `src/app/map_view.py`

Updated `build_susceptibility_map(selected_location=None)` to accept an optional pending selection and add a red marker at its WGS 84 latitude/longitude.

The existing classified raster overlay, display-only reprojection, NoData transparency, Nairobi County boundary, and class legend configuration remain in place. The marker is a presentation element and does not use display-grid pixel indices for analytical lookup.

### 3. `src/app/app.py`

Implemented the shared location-selection interface using Streamlit Session State.

The interface now:

- Initializes pending selection, validation message, map-click tracking, manual input fields, and assessment-result state.
- Requests the `last_clicked` return object from Streamlit-Folium.
- Processes a new map-click coordinate pair and refreshes the map with its selected marker.
- Provides manual latitude and longitude inputs with an explicit submission button.
- Synchronizes manual fields after a map selection.
- Uses the same coordinate parser for both input methods.
- Displays the current selected WGS 84 coordinates and selection source.
- Clears the current selection when an invalid manual replacement is submitted, avoiding presentation of an older location as current.
- Keeps the assessment panel explicit that interpreter-backed assessment is not yet implemented.

No automatic assessment is triggered by map clicks or coordinate submission.

## Coordinate parser verification

Independent tests were run for:

**Accepted examples**
- Latitude -1.2864, longitude 36.8172.
- Geographic range boundary values -90/-180 and +90/+180.

**Rejected examples**
- Missing latitude.
- Non-numeric latitude.
- Latitude outside the valid range.
- Longitude outside the valid range.
- NaN.
- Infinity.

All coordinate parser tests passed.

## Browser interaction verification

The user launched the Streamlit application locally and reported successful completion of all eight browser acceptance checks:

1. The existing Nairobi susceptibility map remained visible.
2. A map click placed the selected-location marker.
3. Selected WGS 84 latitude and longitude appeared in the assessment panel.
4. Manual coordinate fields synchronized with the map selection.
5. Manual coordinates (-1.2864, 36.8172) could be submitted and moved the marker.
6. Invalid latitude 91 was rejected and the previous selection was not retained as current.
7. Switching back to map selection replaced the manual selection.
8. No assessment was triggered automatically.

The browser checks are recorded as user-reported successful manual verification.

## Quality and protection checks

All final checks passed:

- `python -m compileall -q src/app`: PASS.
- `python -m pip check`: PASS; no broken requirements found.
- `git diff --check`: PASS.
- `git diff --exit-code -- src/interpreter`: PASS; no interpreter changes.
- Only `src/app/app.py`, `src/app/location_service.py`, and `src/app/map_view.py` were modified tracked files.

Git printed Windows LF-to-CRLF line-ending notices for the three modified Python files. These were warnings; the whitespace check passed.

## Scope boundaries preserved

This session implements location selection and basic WGS 84 numeric/range validation only.

The following remain subsequent Phase 13 work:

- WGS 84 to EPSG:32737 transformation for analytical lookup.
- Nairobi County boundary validation.
- Production raster coverage validation.
- Original production raster row/column identification.
- Production-cell NoData validation for a selected point.
- Explicit assessment action and interpreter integration.
- Verified results presentation.

A selected point must not yet be described as analytically valid or ready for assessment. The selected marker and displayed coordinates represent a pending user selection only.

The existing interpreter, production rasters, AHP weights, classification thresholds, model calculations, and scientific assumptions were not changed.

## Acceptance

**Session 4 accepted:** map-based and manual WGS 84 location selection both update one shared pending selection; the selected marker and coordinates are displayed; invalid numeric/range inputs are rejected; switching input methods works; no assessment is triggered; and all reported browser checks and final code-quality checks passed.
