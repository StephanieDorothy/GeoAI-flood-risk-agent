# Phase 12 — Session 3: Detailed Interaction and Application Behaviour Specification

**Project:** GeoAI Flood Risk Decision Agent  
**Study area:** Nairobi County, Kenya  
**Primary audience:** County GIS and disaster-risk analysts  
**Status:** 20 interaction decisions approved  
**Scope:** First-release application behaviour; no analytical model changes

## 1. Purpose

This specification translates the approved Phase 12 application requirements and Session 2 UX wireframe into explicit interaction rules. It defines how location selection, validation, assessment, status feedback, success, failure, retry, and reset must behave.

The application will assess one location at a time. It will reuse the existing production data and deterministic interpreter workflow. This document defines interface behaviour; it does not authorize implementation changes to the flood-susceptibility model, production rasters, AHP weights, classification thresholds, or analytical outputs.

## 2. Core interaction principles

- Map selection and manual coordinate entry follow the same confirmation-based assessment workflow.
- Selecting a location does not, by itself, start an assessment.
- The analyst explicitly starts processing with **Assess location**.
- Old results must never be presented as though they belong to a newly selected location.
- Only successfully verified results may be displayed as a completed assessment.
- Validation and failure messages must identify the actual reason an assessment cannot proceed.
- The selected marker and coordinates remain visible when an assessment fails, so the analyst can retry or choose another location.
- The analyst can clear the current selection and return to the initial application state.
- During processing, controls that could change or reset the active assessment are temporarily disabled.

## 3. Location selection

### 3.1 Map selection

When the analyst clicks the map:

1. The clicked position becomes the current pending selection.
2. The application places or moves the selected-location marker to that position.
3. The selected WGS 84 latitude and longitude are displayed.
4. Any previous assessment result is cleared immediately.
5. The application validates the new selection.
6. If the location passes validation, the status becomes **Ready to assess** and **Assess location** is enabled.
7. Assessment begins only when the analyst clicks **Assess location**.

An accidental map click must not trigger analytical processing.

### 3.2 Manual coordinate entry

The analyst may enter latitude and longitude in WGS 84 (EPSG:4326).

- Coordinate entry does not automatically start an assessment.
- Once both values are valid, the application displays the selected coordinates and places or moves the marker to the corresponding map location.
- The application validates the location before enabling assessment.
- The analyst must click **Assess location** to begin processing.
- If the analyst changes either coordinate before assessment, the pending selection and displayed coordinates are updated; processing does not start automatically.
- The marker must correspond to the current valid coordinate pair, not to an earlier pair.

### 3.3 Switching between selection methods

The analyst may switch between map selection and manual coordinate entry before assessment.

A new map click replaces a pending manual selection. A new valid manual coordinate pair replaces a pending map selection. In either case, the marker and displayed WGS 84 coordinates update to the latest selection, previous results remain cleared, and the analyst must explicitly click **Assess location**.

### 3.4 One location at a time

The first release supports one active location selection and one assessment at a time. Simultaneous multi-location assessment is outside the first-release scope.

## 4. Coordinate handling and validation sequence

The application must validate a selected location in this order:

1. **Coordinate validity:** Confirm that latitude and longitude are numeric, finite values and fall within the valid WGS 84 ranges (latitude −90 to +90; longitude −180 to +180).
2. **Coordinate transformation:** Transform the valid WGS 84 coordinates (EPSG:4326) to the project's analysis CRS, WGS 84 / UTM Zone 37S (EPSG:32737), using the appropriate coordinate transformation.
3. **Administrative boundary:** Determine whether the selected location falls inside the Nairobi County boundary.
4. **Raster coverage:** Determine whether the location falls within the valid geographical coverage of the production susceptibility raster.
5. **Cell validity:** Identify the corresponding raster cell using the production raster's georeferencing and grid, then determine whether that cell contains valid data rather than NoData.
6. **Assessment readiness:** Enable **Assess location** only if all checks pass.

The application must use the production raster's actual transform, dimensions, CRS, and valid-data mask for cell lookup. It must not infer a raster cell from rounded coordinates or substitute a score for missing data.

### 4.1 Validation outcomes

| Condition | User-facing behaviour | Assessment |
|---|---|---|
| Invalid coordinate format, non-finite value, or out-of-range latitude/longitude | Explain that valid numeric WGS 84 coordinates are required; do not treat the input as a valid selected location | Blocked |
| Outside Nairobi County | Keep the selected coordinates and marker visible; explain that the location is outside Nairobi County | Blocked |
| Inside Nairobi County but outside valid raster coverage | Keep the selected coordinates and marker visible; explain that the location is outside valid susceptibility raster coverage | Blocked |
| Inside raster extent but corresponding cell is NoData | Keep the selected coordinates and marker visible; explain that no susceptibility data is available at that location | Blocked |
| All validation checks pass | Display the selected location and coordinates; set status to **Ready to assess** | Enabled |

The three spatial rejection cases must remain distinct. Being inside the county boundary does not guarantee valid raster coverage, and being inside the raster extent does not guarantee that the selected cell contains valid data. NoData must never be interpreted as zero susceptibility.

Suggested messages:

- **Invalid coordinates:** “Enter valid numeric latitude and longitude values in WGS 84.”
- **Outside Nairobi County:** “Selected location is outside Nairobi County. Please select a location within Nairobi County.”
- **Outside valid raster coverage:** “This location is within Nairobi County but outside the valid susceptibility raster coverage. Please select another location.”
- **NoData:** “No susceptibility data is available for this location. Please select another location.”

For a rejected spatial selection, the marker and coordinates remain available for reference, but **Assess location** is disabled and the interpreter is not invoked.

## 5. Starting an assessment

When the analyst clicks **Assess location** for a valid pending selection:

1. Clear any previous assessment result and any previous failure message.
2. Set the application status to **Assessing location**.
3. Display the message **“Assessing selected location… Please wait.”**
4. Display a visible loading indicator.
5. Temporarily disable **Assess location**, map selection, manual coordinate editing, and **Clear assessment** to prevent duplicate submissions or conflicting state changes.
6. Run the existing assessment workflow for the selected raster cell.

The application must not display the previous result while a new assessment is running.

## 6. Analytical integration and verified success

The application must reuse the existing production inputs, input-loading and validation procedures, and the existing deterministic interpreter workflow:

`run_interpreter_workflow(model_inputs, row, column)`

The application must not independently reproduce the AHP calculation or create a second interpretation implementation.

A result may be presented as successful only after the interpreter completes and reconstruction verification passes. On verified success:

- Display the verified susceptibility score and its existing susceptibility class.
- Display all five factor scores.
- Display the five weighted contributions separately from the factor scores.
- Display the dominant factor and deterministic explanation.
- Keep the selected-location marker visible.
- Keep the selected WGS 84 latitude and longitude visible.
- Display the corresponding projected coordinates in EPSG:32737.
- Set the application status to **Assessment complete**.
- Re-enable the location-selection and reset controls so the analyst can review the result or begin another assessment.

The existing classification thresholds and colours must be preserved. Factor scores and weighted contributions are different quantities and must not be conflated.

## 7. Processing and application states

The application must communicate its current state clearly. Use these approved status labels:

| State | Status label | Expected behaviour |
|---|---|---|
| Initial application or cleared assessment | **No location selected** | Map and legend remain visible; results panel is empty |
| Valid pending selection | **Ready to assess** | Marker and WGS 84 coordinates are visible; assessment can be started |
| Invalid or unsupported selection | **Location cannot be assessed** | Explain the specific validation issue; prevent assessment |
| Assessment running | **Assessing location** | Show loading message and indicator; disable conflicting controls |
| Verified result available | **Assessment complete** | Display verified results and retain marker and coordinates |
| Unexpected processing or verification failure | **Assessment failed** | Display failure message; keep selection for retry; show no assessment results |

The status label must agree with the actual application state. A selected but invalid location must not be described as ready to assess.

## 8. Failure handling and retry

### 8.1 Unexpected processing failure

If the interpreter or another required processing step raises an unexpected error:

- Set the status to **Assessment failed**.
- Display a clear message that the assessment could not be completed.
- Keep the selected marker and coordinates visible.
- Leave the results panel empty.
- Provide a **Retry assessment** action and allow the analyst to select another location once processing has stopped.
- Do not present partial output as a completed assessment.

### 8.2 Reconstruction verification failure

If reconstruction verification fails:

- Treat the assessment as failed, not successful.
- Do not display the susceptibility result as a verified assessment.
- Keep the selected marker and coordinates visible.
- Leave the results panel empty.
- Explain that result verification did not pass.
- Allow retry or selection of another location after the failed run has ended.

A verification failure must never be hidden or converted into a normal success state.

### 8.3 Retry behaviour

When the analyst chooses **Retry assessment** after an unexpected processing or verification failure:

1. Reuse the currently selected coordinates and marker.
2. Clear the previous failure message.
3. Re-run the required validation checks.
4. If validation passes, show the processing message and indicator.
5. Invoke the existing interpreter workflow again.
6. Display results only after reconstruction verification succeeds.

The analyst does not need to re-enter the same coordinates merely to retry.

## 9. Selecting another location

After a completed assessment, the analyst may click another map location or enter another coordinate pair.

When a new location is selected:

1. Clear the previous assessment results immediately.
2. Replace the previous marker with the new selection marker.
3. Update the displayed coordinates.
4. Validate the new selection.
5. If valid, set the status to **Ready to assess** and wait for the analyst to click **Assess location**.
6. If invalid, display the specific validation message and keep assessment disabled.

The previous result must not remain visible as if it described the new selection. A new assessment is not started automatically.

## 10. Clearing an assessment

Provide a **Clear assessment** control.

When selected, it must:

- Clear the current assessment result.
- Remove the selected-location marker.
- Clear the displayed coordinates and pending selection.
- Clear assessment-specific errors and messages.
- Reset the status to **No location selected**.
- Return the assessment panel to its initial empty state.

The Nairobi County map, susceptibility layer, legend, and general application information remain visible. Clearing the interface must not delete, overwrite, or modify production data.

The control is disabled while an assessment is processing.

## 11. Coordinate presentation

The application accepts and initially displays the analyst's selected coordinates in WGS 84 (EPSG:4326).

After a successful assessment, display both:

- **WGS 84 (EPSG:4326):** The original selected latitude and longitude.
- **WGS 84 / UTM Zone 37S (EPSG:32737):** The corresponding projected easting and northing used for production raster cell lookup.

The two coordinate pairs must refer to the same selected location. Coordinate display must not imply that the raster has greater positional accuracy than its source data supports.

## 12. Controls during processing

While an assessment is running, temporarily disable:

- Map-based location selection.
- Manual coordinate editing.
- **Assess location**.
- **Retry assessment**, if present.
- **Clear assessment**.

This first release will not cancel or replace an in-progress assessment. After processing succeeds or fails, restore the appropriate controls for the resulting state. The analyst can then retry, clear, or select another location.

## 13. Scientific and analytical guardrails

All interface behaviour must preserve the approved project requirements and scientific qualifications:

- The output is a relative flood-susceptibility index, not calibrated flood probability.
- The application is not a real-time flood forecast.
- The model is not a complete flood-risk assessment.
- Population is an exposure-related factor, not a physical flood-generating mechanism.
- The UNOSAT May 2024 comparison has temporal and reference-data limitations and did not establish the expected positive relationship.
- Successful numerical reconstruction demonstrates computational consistency, not predictive accuracy.
- Existing AHP weights, production susceptibility values, classification thresholds, and analytical outputs must not be changed as part of application interaction design or implementation.

## 14. First-release exclusions

The interaction design does not add the following features to the first release:

- Simultaneous assessment of multiple locations.
- Bulk or CSV assessment.
- Automatic cancellation or replacement of an in-progress assessment.
- Authentication or user accounts.
- PDF report generation.
- Automated evacuation or intervention recommendations.
- Live rainfall or river monitoring.
- Machine-learning retraining.
- Native mobile application.

## 15. Session 3 approval record

**Outcome:** The detailed first-release interaction and application behaviour has been defined and approved.

**Decisions approved:** 20.

The approved decisions cover:
1. Map selection requires explicit assessment confirmation.
2. Manual coordinate entry requires the same confirmation.
3. Clear previous results when a new assessment starts.
4. Show specific validation errors and leave results empty.
5. Retain the marker after successful assessment.
6. Replace the previous selection when another map location is chosen.
7. Update manual coordinates without automatic processing.
8. Show a loading message and indicator; prevent duplicate submissions.
9. Provide a manual **Clear assessment** action.
10. Display WGS 84 and EPSG:32737 coordinates after success.
11. Show a map marker for valid manually entered coordinates before assessment.
12. Allow switching between map and manual selection methods.
13. Reject locations outside Nairobi County before assessment.
14. Reject locations outside valid raster coverage before assessment.
15. Reject NoData cells before assessment.
16. Preserve selection after processing or verification failure and allow retry.
17. Display clear status messages for the application states.
18. Apply the agreed ordered coordinate, boundary, coverage, and NoData validation sequence.
19. Retry using the existing selection and repeat validation.
20. Disable conflicting controls while processing.

**Implementation status:** This is a requirements and behaviour specification. Application implementation has not started. The document does not authorize changes to production analytical code or data.

**Next:** Review and approve this specification, then record Session 3 completion in the project README. Phase 12 continues until its remaining requirements and design work are complete.
