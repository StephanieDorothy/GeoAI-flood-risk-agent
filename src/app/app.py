
"""Streamlit application entry point for the GeoAI flood assessment interface."""

from pathlib import Path
import sys

import streamlit as st
from streamlit_folium import st_folium


# Establish the project root before importing project modules.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from src.app.assessment_service import assess_validated_location
from src.app.location_service import (
    LocationDataError,
    parse_wgs84_coordinates,
    validate_wgs84_location,
)
from src.app.map_view import (
    CLASS_LEGEND,
    build_susceptibility_map,
)
from src.app.results_view import render_assessment_results


st.set_page_config(
    page_title="GeoAI Flood Risk Decision Agent",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def initialize_session_state():
    """Create the initial location-selection and assessment state."""

    defaults = {
        "selected_location": None,
        "selection_error": None,
        "last_processed_map_click": None,
        "manual_latitude": "",
        "manual_longitude": "",
        "assessment_result": None,
        "assessment_error": None,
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

    # A new location must never retain an earlier assessment or error.
    st.session_state["assessment_result"] = None
    st.session_state["assessment_error"] = None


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


def render_location_validation(selected_location):
    """Validate and display the selected location's spatial status.

    Returns
    -------
    dict or None
        The spatial validation result, or None if validation
        could not be completed.
    """

    st.markdown("**Selected WGS 84 coordinates**")

    st.write(
        f"Latitude: `{selected_location['latitude']:.7f}`"
    )

    st.write(
        f"Longitude: `{selected_location['longitude']:.7f}`"
    )

    st.caption(
        "Selection method: "
        f"{selected_location['source'].replace('_', ' ').title()}"
    )

    try:
        result = validate_wgs84_location(
            selected_location["latitude"],
            selected_location["longitude"],
        )

    except LocationDataError as exc:
        st.error(
            "Spatial validation could not be completed because "
            "the authoritative boundary or production raster "
            "could not be initialized. Assessment is blocked."
        )

        with st.expander("Technical initialization details"):
            st.code(f"{type(exc).__name__}: {exc}")

        return None

    if result["valid"]:
        st.success("Spatial validation passed.")
    else:
        st.error(result["message"])

    if (
        result["easting"] is not None
        and result["northing"] is not None
    ):
        st.markdown("**Projected coordinates (EPSG:32737)**")

        st.write(f"Easting: `{result['easting']:.3f} m`")
        st.write(f"Northing: `{result['northing']:.3f} m`")

    if result["row"] is not None and result["column"] is not None:
        if result["status"] == "outside_raster":
            st.caption(
                "Calculated raster index lies outside the original "
                f"production grid: row {result['row']}, "
                f"column {result['column']}."
            )
        else:
            st.caption(
                "Original production raster cell (zero-based): "
                f"row {result['row']}, column {result['column']}."
            )

    if result["valid"]:
        st.caption(
            "The location passed boundary, raster coverage and "
            "NoData checks. You may now run the interpreter-backed "
            "assessment using the Assess button below."
        )
    else:
        st.caption(
            "Assessment is blocked until a valid location is selected."
        )

    return result


def render_assessment_action(validation_result):
    """Run or retry the interpreter after successful spatial validation."""

    can_assess = (
        isinstance(validation_result, dict)
        and validation_result.get("valid") is True
        and validation_result.get("status") == "valid"
    )

    previous_error = st.session_state["assessment_error"]

    button_label = (
        "Retry assessment"
        if previous_error is not None
        else "Assess selected location"
    )

    assess_clicked = st.button(
        button_label,
        use_container_width=True,
        type="primary",
        disabled=not can_assess,
        help=(
            "Run the existing interpreter for the validated "
            "production raster cell."
            if can_assess
            else "Select a location that passes spatial validation first."
        ),
    )

    if not assess_clicked:
        return

    # Recheck the validation result immediately before calling
    # the assessment service.
    if not can_assess:
        st.error(
            "Assessment blocked: spatial validation has not passed."
        )
        return

    # Do not leave an older result visible while a new attempt runs.
    st.session_state["assessment_result"] = None
    st.session_state["assessment_error"] = None

    try:
        with st.spinner(
            "Running the existing flood-susceptibility interpreter..."
        ):
            workflow_result = assess_validated_location(
                validation_result
            )

        st.session_state["assessment_result"] = workflow_result

    except Exception as exc:
        st.session_state["assessment_result"] = None

        # Retain the error so the interface can offer a retry.
        st.session_state["assessment_error"] = (
            f"{type(exc).__name__}: {exc}"
        )

        # Rerun immediately so the retry button is rendered.
        st.rerun()


def render_assessment_panel():
    """Display, clear or report the current assessment state."""

    with st.container(border=True):
        st.markdown("**Assessment results**")

        workflow_result = st.session_state["assessment_result"]
        assessment_error = st.session_state["assessment_error"]

        # Clearing removes the result or error, but deliberately
        # preserves the currently selected and validated location.
        if workflow_result is not None or assessment_error is not None:
            clear_clicked = st.button(
                "Clear assessment",
                key="clear_assessment_button",
                use_container_width=True,
                help=(
                    "Clear the current assessment or error while "
                    "keeping the selected location."
                ),
            )

            if clear_clicked:
                st.session_state["assessment_result"] = None
                st.session_state["assessment_error"] = None
                st.rerun()
                return

        if assessment_error is not None:
            st.error(
                "The assessment could not be completed. "
                "No verified result is available."
            )

            with st.expander("Technical assessment details"):
                st.code(assessment_error)

            st.info(
                "Your selected location has been retained. "
                "You can use Retry assessment above to try again."
            )

        elif workflow_result is None:
            st.caption(
                "No assessment has been run for the current location. "
                "Select a valid location and use the Assess button."
            )

        else:
            render_assessment_results(workflow_result)


def main():
    """Render the map and interpreter-backed assessment interface."""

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
    # A previously returned click must not overwrite a newer
    # selection made through manual coordinate entry.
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

                    st.session_state["manual_latitude"] = (
                        f"{latitude:.7f}"
                    )

                    st.session_state["manual_longitude"] = (
                        f"{longitude:.7f}"
                    )

                    st.rerun()

            except ValueError as exc:
                st.session_state["selection_error"] = str(exc)
                st.session_state["selected_location"] = None
                st.session_state["assessment_result"] = None
                st.session_state["assessment_error"] = None

    with assessment_column:
        st.subheader("Location Assessment")

        st.markdown("**Select a location on the map**")

        st.caption(
            "Click on the map to capture its WGS 84 coordinates."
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
                st.session_state["selected_location"] = None
                st.session_state["assessment_result"] = None
                st.session_state["assessment_error"] = None
                st.session_state["selection_error"] = str(exc)
                st.rerun()

        selected_location = st.session_state["selected_location"]

        if st.session_state["selection_error"]:
            st.error(st.session_state["selection_error"])

        validation_result = None

        if selected_location is None:
            st.info("No location selected.")
        else:
            validation_result = render_location_validation(
                selected_location
            )

        st.divider()

        st.markdown("**Run assessment**")

        st.caption(
            "Spatial validation and analytical assessment are separate "
            "steps. The interpreter runs only when you explicitly "
            "request an assessment."
        )

        render_assessment_action(validation_result)

        st.divider()

        render_assessment_panel()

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
