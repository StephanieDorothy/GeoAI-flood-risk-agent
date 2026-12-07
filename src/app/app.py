

from pathlib import Path
import sys

import streamlit as st
from streamlit_folium import st_folium


# Establish the project root before importing project modules.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.app.map_view import (
    CLASS_LEGEND,
    build_susceptibility_map,
)


st.set_page_config(
    page_title="GeoAI Flood Risk Decision Agent",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def render_map_legend():
    """Display the five existing susceptibility classes."""

    legend_columns = st.columns(5)

    for column, (class_value, class_name, color) in zip(
        legend_columns,
        CLASS_LEGEND,
    ):
        with column:
            st.markdown(
                f"""
                <div style="display:flex; align-items:center;
                            gap:7px; margin-bottom:8px;">
                    <span style="display:inline-block;
                                 width:16px; height:16px;
                                 background:{color};
                                 border:1px solid #777;
                                 border-radius:3px;"></span>
                    <span style="font-size:13px;">
                        <strong>{class_name}</strong>
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )


def main():
    """Render the flood susceptibility decision-support interface."""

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

        try:
            susceptibility_map = build_susceptibility_map()

            st_folium(
                susceptibility_map,
                height=620,
                use_container_width=True,
                returned_objects=[],
                key="nairobi_susceptibility_map",
            )

            st.markdown("**Susceptibility classification**")
            render_map_legend()

            st.caption(
                "Transparent areas represent NoData cells. "
                "They are excluded from susceptibility interpretation."
            )

        except Exception as exc:
            st.error(
                "The flood susceptibility map could not be loaded. "
                "Please check the production map data and configuration."
            )

            with st.expander("Technical error details"):
                st.code(f"{type(exc).__name__}: {exc}")

    with assessment_column:
        st.subheader("Location Assessment")

        st.info(
            "Select a location on the map or enter WGS 84 coordinates "
            "to begin an assessment. These interactions will be "
            "implemented in a subsequent development session."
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