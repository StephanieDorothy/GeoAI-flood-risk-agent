

import streamlit as st

st.set_page_config(
    page_title="GeoAI Flood Risk Decision Agent",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

def main():
    """Render the initial application interface."""

    st.title("GeoAI Flood Risk Decision Agent")

    st.markdown(
        """
        **Nairobi County, Kenya**

        A geospatial decision-support application for exploring
        relative flood susceptibility and understanding the factors
        influencing a selected location's assessment.
        """
    )

    st.divider()

    map_column, assessment_column = st.columns(
        [0.65, 0.35],
        gap="large",
    )

    with map_column:
        st.subheader("Flood Susceptibility Map")

        st.info(
            "The classified flood susceptibility map will appear here "
            "in the next development session."
        )

        with st.container(border=True):
            st.markdown("**Map workspace**")
            st.markdown(
                """
                The map will display Nairobi County's existing
                classified flood susceptibility results.

                Future interaction will allow users to select a
                location for assessment.
                """
            )

            st.caption("Map integration: not yet implemented")

        st.markdown("**Susceptibility classification**")
        st.caption(
            "The existing five-class classification and thresholds "
            "will be retained."
        )

    with assessment_column:
        st.subheader("Location Assessment")

        st.info(
            "Select a location on the map or enter WGS 84 coordinates "
            "to begin an assessment. These interactions will be "
            "implemented in a later session."
        )

        with st.container(border=True):
            st.markdown("**Assessment results**")
            st.markdown(
                """
                Results will include:

                - Overall susceptibility score and class
                - Evidence from five assessment factors
                - Weighted contribution of each factor
                - Dominant contributing factor
                - A clear explanation of the assessment
                """
            )

            st.caption("Assessment workflow: not yet implemented")

    st.divider()

    st.warning(
        """
        **Scientific disclaimer**

        This application presents a relative flood-susceptibility
        index generated using a Multi-Criteria Decision Analysis
        (MCDA) approach. It is a decision-support tool, not a
        calibrated flood probability model, real-time flood forecast,
        or operational flood warning system.
        """
    )

    with st.expander("Model limitations and interpretation"):
        st.markdown(
            """
            - Susceptibility scores represent relative spatial
              differences within the study area.
            - The model does not predict the probability or timing
              of a flood event.
            - Population is included as an exposure-related factor,
              not as a physical flood-generating mechanism.
            - Validation against observed flood extent has
              reference-date and temporal limitations.
            - Results should be interpreted alongside local
              knowledge and other relevant information.
            """
        )

    st.caption(
        "GeoAI Flood Risk Decision Agent | Nairobi County, Kenya | "
        "Development version"
    )

if __name__ == "__main__":
    main()