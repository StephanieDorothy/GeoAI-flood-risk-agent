"""Read-only WGS 84 location validation against Nairobi and production data."""

from math import isfinite
from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio
import streamlit as st
from pyproj import Transformer
from rasterio.transform import rowcol
from shapely.geometry import Point


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CONTINUOUS_RASTER = (
    PROJECT_ROOT
    / "data"
    / "analysis"
    / "mcda"
    / "flood_susceptibility.tif"
)

NAIROBI_BOUNDARY = (
    PROJECT_ROOT
    / "data"
    / "analysis"
    / "boundaries"
    / "Nairobi_boundary_32737.gpkg"
)

WGS84_CRS = "EPSG:4326"
PROJECT_CRS = "EPSG:32737"
EXPECTED_RASTER_NODATA = -9999.0


class LocationDataError(RuntimeError):
    """Raised when authoritative spatial resources cannot be initialized."""


def parse_wgs84_coordinates(latitude, longitude):
    """Parse and validate numeric WGS 84 latitude and longitude."""

    if latitude is None or longitude is None:
        raise ValueError(
            "Enter both latitude and longitude coordinates."
        )

    try:
        latitude_value = float(latitude)
        longitude_value = float(longitude)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            "Enter numeric latitude and longitude values in WGS 84."
        ) from exc

    if not isfinite(latitude_value) or not isfinite(longitude_value):
        raise ValueError(
            "Latitude and longitude must be finite numbers."
        )

    if not -90.0 <= latitude_value <= 90.0:
        raise ValueError(
            "Latitude must be between -90 and +90 degrees."
        )

    if not -180.0 <= longitude_value <= 180.0:
        raise ValueError(
            "Longitude must be between -180 and +180 degrees."
        )

    return latitude_value, longitude_value


@st.cache_resource(show_spinner="Loading Nairobi location-validation data...")
def load_location_resources():
    """Load immutable boundary and production-raster validation resources."""

    if not NAIROBI_BOUNDARY.exists():
        raise LocationDataError(
            f"Nairobi boundary file not found: {NAIROBI_BOUNDARY}"
        )

    if not CONTINUOUS_RASTER.exists():
        raise LocationDataError(
            f"Continuous susceptibility raster not found: {CONTINUOUS_RASTER}"
        )

    try:
        boundary = gpd.read_file(NAIROBI_BOUNDARY)

        if boundary.empty:
            raise LocationDataError(
                "Nairobi boundary contains no features."
            )

        if boundary.crs is None or boundary.crs.to_epsg() != 32737:
            raise LocationDataError(
                "Nairobi boundary must use EPSG:32737."
            )

        if (
            boundary.geometry.isna().any()
            or boundary.geometry.is_empty.any()
            or not boundary.geometry.is_valid.all()
        ):
            raise LocationDataError(
                "Nairobi boundary contains missing, empty, or invalid geometries."
            )

        boundary_geometry = boundary.geometry.union_all()

        if boundary_geometry.is_empty or not boundary_geometry.is_valid:
            raise LocationDataError(
                "The combined Nairobi boundary geometry is invalid."
            )

        with rasterio.open(CONTINUOUS_RASTER) as src:

            if src.count != 1:
                raise LocationDataError(
                    "Continuous susceptibility raster must contain exactly one band."
                )

            if src.crs is None or src.crs.to_epsg() != 32737:
                raise LocationDataError(
                    "Continuous susceptibility raster must use EPSG:32737."
                )

            if src.dtypes[0] != "float32":
                raise LocationDataError(
                    "Continuous susceptibility raster must use float32."
                )

            if (
                src.nodata is None
                or not np.isclose(
                    src.nodata,
                    EXPECTED_RASTER_NODATA,
                    atol=0,
                    rtol=0,
                )
            ):
                raise LocationDataError(
                    "Continuous susceptibility raster must declare "
                    "NoData as -9999."
                )

            # Use the original production raster's data mask and values.
            # This array is read-only and is never used to alter the raster.
            raster_values = src.read(1)
            valid_mask = src.read_masks(1) != 0
            valid_mask &= np.isfinite(raster_values)
            valid_mask &= raster_values != src.nodata

            if not np.any(valid_mask):
                raise LocationDataError(
                    "Continuous susceptibility raster contains no valid cells."
                )

            valid_mask = np.ascontiguousarray(valid_mask)
            valid_mask.setflags(write=False)

            raster_metadata = {
                "crs": src.crs,
                "transform": src.transform,
                "width": src.width,
                "height": src.height,
                "nodata": src.nodata,
                "bounds": src.bounds,
                "valid_cell_count": int(np.count_nonzero(valid_mask)),
            }

        transformer = Transformer.from_crs(
            WGS84_CRS,
            PROJECT_CRS,
            always_xy=True,
        )

        return {
            "boundary_geometry": boundary_geometry,
            "transformer": transformer,
            "valid_mask": valid_mask,
            **raster_metadata,
        }

    except LocationDataError:
        raise
    except Exception as exc:
        raise LocationDataError(
            "Could not initialize Nairobi boundary and production "
            f"raster resources: {type(exc).__name__}: {exc}"
        ) from exc


def _validation_result(
    *,
    valid,
    status,
    message,
    latitude,
    longitude,
    easting=None,
    northing=None,
    row=None,
    column=None,
):
    """Return a consistent, display-safe location validation result."""

    return {
        "valid": valid,
        "status": status,
        "message": message,
        "latitude": latitude,
        "longitude": longitude,
        "easting": easting,
        "northing": northing,
        "row": row,
        "column": column,
    }


def validate_wgs84_location(latitude, longitude, resources=None):
    """Validate one WGS 84 point against Nairobi and the original raster."""

    latitude_value, longitude_value = parse_wgs84_coordinates(
        latitude,
        longitude,
    )

    if resources is None:
        resources = load_location_resources()

    try:
        easting, northing = resources["transformer"].transform(
            longitude_value,
            latitude_value,
            errcheck=True,
        )
    except Exception as exc:
        raise LocationDataError(
            "Could not transform the selected WGS 84 coordinates "
            f"to EPSG:32737: {exc}"
        ) from exc

    if not isfinite(easting) or not isfinite(northing):
        raise LocationDataError(
            "Coordinate transformation returned non-finite projected coordinates."
        )

    point = Point(easting, northing)

    # covers() includes locations exactly on the administrative boundary.
    if not resources["boundary_geometry"].covers(point):
        return _validation_result(
            valid=False,
            status="outside_boundary",
            message=(
                "Selected location is outside Nairobi County. "
                "Please select a location within Nairobi County."
            ),
            latitude=latitude_value,
            longitude=longitude_value,
            easting=easting,
            northing=northing,
        )

    # Identify the analytical cell from the original production transform.
    row, column = rowcol(
        resources["transform"],
        easting,
        northing,
    )

    row = int(row)
    column = int(column)

    height = resources["height"]
    width = resources["width"]

    if not (0 <= row < height and 0 <= column < width):
        return _validation_result(
            valid=False,
            status="outside_raster",
            message=(
                "This location is within Nairobi County but outside "
                "the valid susceptibility raster coverage. "
                "Please select another location."
            ),
            latitude=latitude_value,
            longitude=longitude_value,
            easting=easting,
            northing=northing,
            row=row,
            column=column,
        )

    # Never treat NoData as a zero score or as a valid class.
    if not bool(resources["valid_mask"][row, column]):
        return _validation_result(
            valid=False,
            status="nodata",
            message=(
                "No susceptibility data is available for this location. "
                "Please select another location."
            ),
            latitude=latitude_value,
            longitude=longitude_value,
            easting=easting,
            northing=northing,
            row=row,
            column=column,
        )

    return _validation_result(
        valid=True,
        status="valid",
        message="Location passed Nairobi boundary, raster coverage, and NoData checks.",
        latitude=latitude_value,
        longitude=longitude_value,
        easting=easting,
        northing=northing,
        row=row,
        column=column,
    )
