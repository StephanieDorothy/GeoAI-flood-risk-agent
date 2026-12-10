
"""Coordinate validated application locations with the existing interpreter.

This module does not modify, regenerate, or recalibrate model inputs.
"""

from numbers import Integral

import streamlit as st

from src.interpreter.input_loader import load_model_inputs
from src.interpreter.workflow import run_interpreter_workflow

@st.cache_resource(show_spinner="Loading and validating the flood susceptibility model...")
def load_cached_model_inputs():
    """Load the authoritative model inputs once and reuse them."""

    return load_model_inputs()

def assess_validated_location(validation_result):
    """Run the existing interpreter for a spatially validated location.

    Parameters
    ----------
    validation_result:
        Dictionary returned by validate_wgs84_location().

    Returns
    -------
    dict:
        Structured interpreter workflow results.

    Raises
    ------
    TypeError:
        If the validation result has an unexpected structure or
        raster indices are not integers.

    ValueError:
        If spatial validation did not pass or indices are invalid.
    """

    if not isinstance(validation_result, dict):
        raise TypeError(
            "validation_result must be a dictionary."
        )

    if validation_result.get("valid") is not True:
        raise ValueError(
            "Assessment is blocked because spatial validation "
            "has not passed."
        )

    if validation_result.get("status") != "valid":
        raise ValueError(
            "Assessment requires a location with status 'valid'."
        )

    row = validation_result.get("row")
    column = validation_result.get("column")

    if (
        isinstance(row, bool)
        or not isinstance(row, Integral)
    ):
        raise TypeError(
            "The validated production raster row must be an integer."
        )

    if (
        isinstance(column, bool)
        or not isinstance(column, Integral)
    ):
        raise TypeError(
            "The validated production raster column must be an integer."
        )

    row = int(row)
    column = int(column)

    if row < 0 or column < 0:
        raise ValueError(
            "Production raster row and column cannot be negative."
        )

    # Load the validated model once, then reuse it for assessments.
    model_inputs = load_cached_model_inputs()

    # The existing interpreter remains the sole analytical engine.
    return run_interpreter_workflow(
        model_inputs,
        row,
        column,
    )