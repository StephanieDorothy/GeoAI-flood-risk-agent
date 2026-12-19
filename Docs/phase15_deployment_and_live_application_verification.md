# Phase 15 — Deployment and Live Application Verification

**Project:** GeoAI Flood Risk Decision Agent  
**Repository:** [StephanieDorothy/GeoAI-flood-risk-agent](https://github.com/StephanieDorothy/GeoAI-flood-risk-agent)  
**Deployment platform:** Streamlit Community Cloud  
**Completion date:** 19 December 2026  
**Status:** Completed

---

## 1. Objective

Deploy the Streamlit decision-support application with its required production data and pinned Python environment, then verify that the public application loads and completes its principal location-assessment workflows.

## 2. Public application

**Live URL:** https://geoai-flood-risk-agent-dpoubkqxcbojvllwmzm7wc.streamlit.app/

The repository was configured for deployment from the `main` branch with the application entry point:

```text
src/app/app.py
```

The deployment was configured to use Python 3.12, matching the project's documented development environment and pinned dependencies.

## 3. Deployment preparation

- Reviewed application runtime data references and identified the eight required production raster/vector assets.
- Updated repository ignore rules to keep unrelated raw, processed, and analysis data out of the deployment commit while explicitly tracking the eight required runtime assets.
- Committed deployment data preparation as `8c52da5` (`Prepare application data for cloud deployment`).
- Confirmed pinned requirements and local environment versions.
- Confirmed locally that `pip check` reported no broken requirements.
- Tested availability of binary Linux wheels for the pinned dependencies using Python 3.12-compatible wheel tags.
- The initial cloud attempt used Python 3.14 and failed while building Fiona from source because GDAL development configuration was unavailable. The deployment was configured with Python 3.12; the application then launched successfully.

The Python 3.14 build failure was an environment compatibility issue, not evidence of a defect in the analytical model or application logic.

## 4. Initial live interface checks

The deployed application passed all five user-observed interface checks:

1. Application title displayed as **GeoAI Flood Risk Decision Agent**.
2. Nairobi County flood-susceptibility map loaded.
3. Five susceptibility classes and the map legend were visible.
4. Location-assessment panel appeared.
5. No red application error messages were present.

## 5. Live location-assessment tests

Two different Nairobi County locations were assessed through the deployed application. Both assessments completed and passed numerical score verification.

| Evidence | Manual coordinate entry | Map-click selection |
|---|---:|---:|
| Relative MCDA susceptibility index | 0.753914 | 0.898779 |
| Production raster cell | Row 453, column 566 | Row 325, column 946 |
| CRS | EPSG:32737 | EPSG:32737 |
| Reconstructed score | 0.75391442 | 0.89877909 |
| Absolute difference reported | 0.0000000000 | 0.0000000000 |
| Numerical tolerance | 1.00e-05 | 1.00e-05 |
| Outcome | Passed | Passed |

The manual-entry test used the previously validated WGS84 sample coordinates (latitude -1.2864, longitude 36.8172). The second assessment was produced through map-click selection.

The user confirmed that factor-contribution information, interpretation, and model limitations were displayed in the assessment results. The factor-contribution table was visible in the application, although its contents were not copied into this test record.

## 6. Interpretation and scientific safeguards

The deployed application presents the output as a **relative MCDA susceptibility index**, not a calibrated flood probability or dynamic flood forecast.

The live result explanations retained the project's key interpretation safeguards:

- Factor contributions describe the influence of standardized factor scores under the existing MCDA weights; they do not establish causation.
- Population is treated as an exposure-related indicator, not as a direct physical flood-susceptibility process.
- Numerical reconstruction verifies computational consistency between the stored score and its weighted reconstruction; it does not establish predictive accuracy.
- The documented temporal mismatch and weak/negative agreement in the Phase 9 UNOSAT May 2024 comparison remain explicit model limitations.

## 7. Acceptance summary

| Acceptance item | Result |
|---|---|
| Public Streamlit deployment launched | Passed |
| Correct application entry point and Python 3.12 environment | Passed |
| Five initial interface checks | 5/5 passed |
| Manual coordinate selection and assessment | Passed |
| Map-click selection and assessment | Passed |
| Production raster-cell identification | Passed for both locations |
| Numerical score reconstruction | Passed for both locations |
| Scientific interpretation and limitations displayed | Confirmed |

## 8. Scope and limitations

This phase verifies deployment and the principal user-facing assessment workflows. It does not establish that the model accurately predicts flood occurrence, nor does it constitute a stress/load test, a dynamic forecasting capability, or a new external validation exercise. The underlying production rasters, MCDA weights, factor scores, and analytical calculations were not changed during deployment.

## 9. Phase 15 outcome

**Phase 15 — Deployment and Reproducible Delivery — is completed.** The project now has a publicly accessible Streamlit application, and the two principal location-selection workflows have been exercised successfully in the live deployment.

The next phase is **Phase 16 — Documentation, Demonstration and Professional Portfolio Finalization**.
