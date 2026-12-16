
"""Streamlit interaction tests for the GeoAI Flood Risk Decision Agent.

All spatial resources, map rendering and interpreter execution are mocked.
These tests exercise application interactions without changing production data.
"""

from pathlib import Path

import folium
import pytest
import streamlit as st
from streamlit.testing.v1 import AppTest

from src.app import assessment_service
from src.app import location_service
from src.app import map_view
from src.app import results_view
import streamlit_folium


PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_FILE = PROJECT_ROOT / "src" / "app" / "app.py"


def valid_validation_result():
    """Return a synthetic successful spatial validation result."""

    return {
        "valid": True,
        "status": "valid",
        "message": "Synthetic location passed validation.",
        "latitude": -1.2864,
        "longitude": 36.8172,
        "easting": 280000.0,
        "northing": 9858000.0,
        "row": 10,
        "column": 20,
    }


def invalid_validation_result():
    """Return a synthetic location outside Nairobi."""

    return {
        "valid": False,
        "status": "outside_boundary",
        "message": "Selected location is outside Nairobi County.",
        "latitude": -1.2864,
        "longitude": 37.5,
        "easting": None,
        "northing": None,
        "row": None,
        "column": None,
    }


def synthetic_assessment_result():
    """Return a small placeholder result for presentation testing."""

    return {
        "success": True,
        "score_verified": True,
        "row": 10,
        "column": 20,
        "susceptibility_score": 0.75,
        "interpretation": "Synthetic test assessment.",
    }


@pytest.fixture
def app_environment(monkeypatch):
    """Run the real Streamlit app with external resources mocked."""

    state = {
        "validation": valid_validation_result(),
        "assessment_calls": [],
        "assessment_failure_count": 0,
    }

    def fake_validation(latitude, longitude):
        return state["validation"]

    def fake_assessment(validation_result):
        state["assessment_calls"].append(validation_result)

        if state["assessment_failure_count"] > 0:
            state["assessment_failure_count"] -= 1
            raise RuntimeError("Synthetic assessment failure.")

        return synthetic_assessment_result()

    def fake_map(selected_location=None):
        return folium.Map(
            location=[-1.2864, 36.8172],
            zoom_start=10,
        )

    monkeypatch.setattr(
        location_service,
        "validate_wgs84_location",
        fake_validation,
    )

    monkeypatch.setattr(
        assessment_service,
        "assess_validated_location",
        fake_assessment,
    )

    monkeypatch.setattr(
        map_view,
        "build_susceptibility_map",
        fake_map,
    )

    monkeypatch.setattr(
        streamlit_folium,
        "st_folium",
        lambda *args, **kwargs: None,
    )

    monkeypatch.setattr(
        results_view,
        "render_assessment_results",
        lambda result: st.write("Mock assessment results displayed."),
    )

    def create_app():
        return AppTest.from_file(
            str(APP_FILE),
            default_timeout=10,
        ).run()

    return {
        "state": state,
        "create_app": create_app,
    }


def submit_manual_coordinates(app, latitude="-1.2864", longitude="36.8172"):
    """Submit the application's manual coordinate form."""

    app.text_input(key="manual_latitude").set_value(latitude)
    app.text_input(key="manual_longitude").set_value(longitude)

    app.form_submit_button[0].click().run()

    return app


def click_button(app, label):
    """Click a Streamlit button using its displayed label."""

    matching_buttons = [
        button for button in app.button
        if button.label == label
    ]

    assert len(matching_buttons) == 1, (
        f"Expected exactly one button labelled '{label}', "
        f"found {len(matching_buttons)}."
    )

    matching_buttons[0].click().run()

    return app


def test_app_initializes_without_selected_location(app_environment):
    """The initial application state contains no selection or result."""

    app = app_environment["create_app"]()

    assert not app.exception

    assert app.session_state["selected_location"] is None
    assert app.session_state["assessment_result"] is None
    assert app.session_state["assessment_error"] is None

    assert any(
        "No location selected." in element.value
        for element in app.info
    )

    assert app_environment["state"]["assessment_calls"] == []


def test_manual_coordinate_submission_selects_location(app_environment):
    """Valid manual coordinates become the pending selected location."""

    app = app_environment["create_app"]()

    submit_manual_coordinates(app)

    selected = app.session_state["selected_location"]

    assert selected == {
        "latitude": -1.2864,
        "longitude": 36.8172,
        "source": "manual",
    }

    assert app.session_state["assessment_result"] is None
    assert app.session_state["assessment_error"] is None

    assert not app.exception
    assert app_environment["state"]["assessment_calls"] == []


def test_invalid_location_blocks_assessment(app_environment):
    """A location that fails spatial validation cannot be assessed."""

    state = app_environment["state"]
    state["validation"] = invalid_validation_result()

    app = app_environment["create_app"]()

    submit_manual_coordinates(app)

    assert app.session_state["selected_location"] is not None

    assert any(
        "outside Nairobi County" in element.value
        for element in app.error
    )

    assess_buttons = [
        button for button in app.button
        if button.label == "Assess selected location"
    ]

    assert len(assess_buttons) == 1
    assert assess_buttons[0].disabled is True

    assert state["assessment_calls"] == []
    assert not app.exception


def test_assessment_runs_only_after_explicit_button_click(app_environment):
    """Selecting a valid location does not automatically run the model."""

    state = app_environment["state"]

    app = app_environment["create_app"]()

    submit_manual_coordinates(app)

    assert state["assessment_calls"] == []
    assert app.session_state["assessment_result"] is None

    click_button(app, "Assess selected location")

    assert len(state["assessment_calls"]) == 1

    assert (
        app.session_state["assessment_result"]
        == synthetic_assessment_result()
    )

    assert app.session_state["assessment_error"] is None
    assert not app.exception


def test_new_location_clears_previous_assessment_and_error(app_environment):
    """Submitting another location clears stale assessment information."""

    app = app_environment["create_app"]()

    app.session_state["assessment_result"] = {
        "old_result": True,
    }
    app.session_state["assessment_error"] = "Old assessment error."

    submit_manual_coordinates(
        app,
        latitude="-1.2800",
        longitude="36.8200",
    )

    assert app.session_state["selected_location"] == {
        "latitude": -1.28,
        "longitude": 36.82,
        "source": "manual",
    }

    assert app.session_state["assessment_result"] is None
    assert app.session_state["assessment_error"] is None

    assert not app.exception


def test_assessment_failure_preserves_location_and_allows_retry(
    app_environment,
):
    """A failed assessment retains the location and offers a retry."""

    state = app_environment["state"]
    state["assessment_failure_count"] = 1

    app = app_environment["create_app"]()

    submit_manual_coordinates(app)

    selected_before_assessment = (
        app.session_state["selected_location"]
    )

    click_button(app, "Assess selected location")

    assert len(state["assessment_calls"]) == 1

    assert (
        app.session_state["selected_location"]
        == selected_before_assessment
    )

    assert app.session_state["assessment_result"] is None
    assert "Synthetic assessment failure" in (
        app.session_state["assessment_error"]
    )

    assert any(
        "could not be completed" in element.value
        for element in app.error
    )

    assert any(
        button.label == "Retry assessment"
        for button in app.button
    )

    click_button(app, "Retry assessment")

    assert len(state["assessment_calls"]) == 2

    assert (
        app.session_state["assessment_result"]
        == synthetic_assessment_result()
    )

    assert app.session_state["assessment_error"] is None
    assert not app.exception


def test_clearing_assessment_preserves_selected_location(app_environment):
    """Clearing a result removes it without discarding the location."""

    app = app_environment["create_app"]()

    submit_manual_coordinates(app)

    click_button(app, "Assess selected location")

    selected_before_clear = app.session_state["selected_location"]

    assert app.session_state["assessment_result"] is not None

    click_button(app, "Clear assessment")

    assert (
        app.session_state["selected_location"]
        == selected_before_clear
    )

    assert app.session_state["assessment_result"] is None
    assert app.session_state["assessment_error"] is None

    assert not app.exception
