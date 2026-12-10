
"""Presentation of verified flood-susceptibility assessment results."""

import streamlit as st


def render_assessment_results(workflow_result):
    """Render structured interpreter results with verification safeguards."""

    if not isinstance(workflow_result, dict):
        st.error("Assessment results have an unexpected structure.")
        return

    required = {
        "selection",
        "evidence",
        "contributions",
        "verification",
        "explanation",
    }

    if not required.issubset(workflow_result):
        st.error("Assessment results are incomplete.")
        return

    verification = workflow_result["verification"]
    explanation = workflow_result["explanation"]

    if not verification.verification_passed:
        st.error("Score verification failed. A verified susceptibility interpretation is withheld.")

        st.write(
            f"Stored score: `{verification.stored_score:.8f}`"
        )
        st.write(
            f"Reconstructed score: `{verification.reconstructed_score:.8f}`"
        )
        st.write(
            f"Absolute difference: `{verification.absolute_difference:.10f}`"
        )
        st.write(
            f"Allowed tolerance: `{verification.tolerance:.10f}`"
        )

        st.warning(
            "Do not use this assessment as a verified result. "
            "The discrepancy requires investigation."
        )
        return

    susceptibility = explanation["susceptibility"]
    location = explanation["location"]

    st.success("Assessment completed. Score verification passed.")

    st.markdown("### Susceptibility assessment")

    st.metric(
        "Relative susceptibility index",
        f"{susceptibility['stored_score']:.6f}",
    )

    st.caption(
        "This is a relative MCDA susceptibility index, "
        "not a calibrated flood probability."
    )

    st.markdown("### Verified location")

    st.write(
        f"Production raster cell: row {location['row']}, "
        f"column {location['column']}"
    )
    st.write(
        f"Projected coordinates: "
        f"Easting {location['x']:.3f} m, "
        f"Northing {location['y']:.3f} m"
    )
    st.write(f"CRS: `{location['crs']}`")

    st.markdown("### Score verification")

    verification_columns = st.columns(2)

    with verification_columns[0]:
        st.metric(
            "Reconstructed score",
            f"{susceptibility['reconstructed_score']:.8f}",
        )

    with verification_columns[1]:
        st.metric(
            "Absolute difference",
            f"{susceptibility['absolute_difference']:.10f}",
        )

    st.caption(
        f"Numerical tolerance: "
        f"{susceptibility['verification_tolerance']:.2e}"
    )

    st.markdown("### Factor contributions")

    ranking = explanation["contribution_ranking"]

    if ranking is not None:
        rows = []

        for item in ranking:
            rows.append(
                {
                    "Rank": item["rank"],
                    "Factor": item["label"],
                    "Factor score": item["factor_score"],
                    "AHP weight": item["ahp_weight"],
                    "Weighted contribution": item[
                        "weighted_contribution"
                    ],
                    "Factor role": item["factor_type"],
                }
            )

        st.dataframe(
            rows,
            hide_index=True,
            use_container_width=True,
        )

    st.markdown("### Interpretation")

    interpretation = explanation["interpretation"]

    st.write(interpretation["overall"])

    st.info(interpretation["population_exposure_note"])

    st.markdown("### Model limitations")

    for limitation in explanation["limitations"]:
        st.markdown(f"- {limitation}")
