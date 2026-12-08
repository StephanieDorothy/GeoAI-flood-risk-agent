"""Streamlit application entry point for the GeoAI flood assessment interface."""

from pathlib import Path
import sys

import streamlit as st
from streamlit_folium import st_folium


# Establish the project root before importing project modules.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.app.location_service import parse_wgs84_coordinates
from src.app.map_view import (
    CLASS_LEGEND,
    build_susceptibility_map,
)


st.set_page_config(
    page_title="GeoAI Flood Risk Decision Agent",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def initialize_session_state():
    """Create the initial location-selection state."""

    defaults = {
        "selected_location": None,
        "selection_error": None,
        "last_processed_map_click": None,
        "manual_latitude": "",
        "manual_longitude": "",
        "assessment_result": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def save_selection(latitude, longitude, source):
    """Store one pending location shared by both input methods."""

    st.session_state["selected_location"] = {
        "latitude": latitude,
        "longitude": longitude,
        "source": source,
    }

    st.session_state["selection_error"] = None

    # Keep future assessment state safe from stale results.
    st.session_state["assessment_result"] = None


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
    """Render the map and shared location-selection interface."""

    initialize_session_state()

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

    map_data = None

    with map_column:
        st.subheader("Flood Susceptibility Map")

        try:
            susceptibility_map = build_susceptibility_map(
                st.session_state["selected_location"]
            )

            map_data = st_folium(
                susceptibility_map,
                height=620,
                use_container_width=True,
                returned_objects=["last_clicked"],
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

    # Process only a genuinely new map-click event.
    # This prevents a previously returned click from overwriting
    # a newer selection made through manual coordinate entry.
    if isinstance(map_data, dict):
        clicked = map_data.get("last_clicked")

        if isinstance(clicked, dict):
            try:
                latitude, longitude = parse_wgs84_coordinates(
                    clicked.get("lat"),
                    clicked.get("lng"),
                )

                click_signature = (
                    round(latitude, 8),
                    round(longitude, 8),
                )

                if (
                    click_signature
                    != st.session_state["last_processed_map_click"]
                ):
                    st.session_state["last_processed_map_click"] = (
                        click_signature
                    )

                    save_selection(
                        latitude,
                        longitude,
                        source="map",
                    )

                    # Synchronize the manual fields with the map click.
                    # These keys are updated before their widgets are created.
                    st.session_state["manual_latitude"] = (
                        f"{latitude:.7f}"
                    )
                    st.session_state["manual_longitude"] = (
                        f"{longitude:.7f}"
                    )

                    # Rebuild the map so the selected marker is visible.
                    st.rerun()

            except ValueError as exc:
                st.session_state["selection_error"] = str(exc)
                st.session_state["selected_location"] = None
                st.session_state["assessment_result"] = None

    with assessment_column:
        st.subheader("Location Assessment")

        st.markdown("**Select a location on the map**")
        st.caption(
            "Click anywhere on the map to capture its WGS 84 coordinates."
        )

        st.markdown("**Or enter WGS 84 coordinates manually**")

        with st.form("manual_coordinate_form"):
            latitude_text = st.text_input(
                "Latitude",
                placeholder="Example: -1.2864",
                key="manual_latitude",
            )

            longitude_text = st.text_input(
                "Longitude",
                placeholder="Example: 36.8172",
                key="manual_longitude",
            )

            coordinate_submitted = st.form_submit_button(
                "Use these coordinates",
                use_container_width=True,
            )

        if coordinate_submitted:
            try:
                latitude, longitude = parse_wgs84_coordinates(
                    latitude_text,
                    longitude_text,
                )

                save_selection(
                    latitude,
                    longitude,
                    source="manual",
                )

                st.rerun()

            except ValueError as exc:
                # Do not leave an older location appearing current
                # after the user submits invalid replacement coordinates.
                st.session_state["selected_location"] = None
                st.session_state["assessment_result"] = None
                st.session_state["selection_error"] = str(exc)
                st.rerun()

        selected_location = st.session_state["selected_location"]

        if st.session_state["selection_error"]:
            st.error(st.session_state["selection_error"])

        if selected_location is None:
            st.info("No location selected.")
        else:
            st.success("Location selected")

            st.markdown("**Selected WGS 84 coordinates**")

            st.write(
                f"Latitude: "
                f"`{selected_location['latitude']:.7f}`"
            )

            st.write(
                f"Longitude: "
                f"`{selected_location['longitude']:.7f}`"
            )

            st.caption(
                "Selection method: "
                f"{selected_location['source'].replace('_', ' ').title()}"
            )

        st.warning(
            """
            **Selection status**

            Today's workflow checks that coordinates are numeric,
            finite, and within valid WGS 84 ranges.

            Nairobi boundary, production raster coverage, and NoData
            validation will be implemented in the next session.
            Location selection does not start an assessment.
            """
        )

        with st.container(border=True):
            st.markdown("**Assessment results**")
            st.caption(
                "Assessment is not yet available. The existing "
                "interpreter will be connected in a later session."
            )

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
