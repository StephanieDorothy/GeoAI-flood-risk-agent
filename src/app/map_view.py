"""Map presentation and map interaction components."""

from pathlib import Path

import folium
import geopandas as gpd
import numpy as np
import rasterio
import streamlit as st

from rasterio.transform import array_bounds
from rasterio.warp import (
    Resampling,
    calculate_default_transform,
    reproject,
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CLASSIFIED_RASTER = (
    PROJECT_ROOT
    / "data"
    / "analysis"
    / "mcda"
    / "flood_susceptibility_classified.tif"
)

NAIROBI_BOUNDARY = (
    PROJECT_ROOT
    / "data"
    / "analysis"
    / "boundaries"
    / "Nairobi_boundary_32737.gpkg"
)

PROJECT_CRS = "EPSG:32737"
DISPLAY_CRS = "EPSG:4326"

CLASS_LEGEND = [
    (1, "Very Low", "#2C7BB6"),
    (2, "Low", "#ABD9E9"),
    (3, "Moderate", "#FFFFBF"),
    (4, "High", "#FDAE61"),
    (5, "Very High", "#D7191C"),
]

VALID_CLASSES = np.array([1, 2, 3, 4, 5], dtype=np.uint8)


@st.cache_resource(show_spinner="Preparing Nairobi susceptibility map...")
def _load_display_layers():
    """Load and prepare immutable, display-only map resources."""

    if not CLASSIFIED_RASTER.exists():
        raise FileNotFoundError(
            f"Classified raster not found: {CLASSIFIED_RASTER}"
        )

    if not NAIROBI_BOUNDARY.exists():
        raise FileNotFoundError(
            f"Nairobi boundary not found: {NAIROBI_BOUNDARY}"
        )

    with rasterio.open(CLASSIFIED_RASTER) as src:

        if src.crs is None or src.crs.to_epsg() != 32737:
            raise ValueError(
                "Classified raster must use EPSG:32737."
            )

        if src.count != 1:
            raise ValueError(
                "Classified raster must contain exactly one band."
            )

        if src.nodata != 0:
            raise ValueError(
                f"Expected classified NoData=0, found {src.nodata}."
            )

        source_classes = src.read(1)
        source_mask = src.read_masks(1) == 0
        valid_mask = ~source_mask

        valid_values = np.unique(
            source_classes[valid_mask]
        )

        if not np.array_equal(valid_values, VALID_CLASSES):
            raise ValueError(
                "Classified raster does not contain exactly "
                "the five expected valid classes."
            )

        if np.any(source_classes[source_mask] != 0):
            raise ValueError(
                "Masked classified cells contain unexpected "
                "underlying values."
            )

        # Create a temporary geographic display grid.
        # The original analytical raster is never modified.
        display_transform, display_width, display_height = (
            calculate_default_transform(
                src.crs,
                DISPLAY_CRS,
                src.width,
                src.height,
                *src.bounds,
            )
        )

        display_classes = np.zeros(
            (display_height, display_width),
            dtype=np.uint8,
        )

        reproject(
            source=source_classes,
            destination=display_classes,
            src_transform=src.transform,
            src_crs=src.crs,
            src_nodata=0,
            dst_transform=display_transform,
            dst_crs=DISPLAY_CRS,
            dst_nodata=0,
            resampling=Resampling.nearest,
            init_dest_nodata=True,
        )

    # Convert class values into an RGBA display image.
    # Alpha remains zero for NoData cells.
    display_rgba = np.zeros(
        (display_height, display_width, 4),
        dtype=np.uint8,
    )

    for class_value, label, hex_color in CLASS_LEGEND:

        rgb = tuple(
            int(hex_color[index:index + 2], 16)
            for index in (1, 3, 5)
        )

        class_pixels = display_classes == class_value

        display_rgba[class_pixels, :3] = rgb
        display_rgba[class_pixels, 3] = 220

    if not np.any(display_rgba[:, :, 3]):
        raise ValueError(
            "The prepared display image contains no visible "
            "susceptibility classes."
        )

    west, south, east, north = array_bounds(
        display_height,
        display_width,
        display_transform,
    )

    overlay_bounds = [
        [south, west],
        [north, east],
    ]

    # Read and validate the administrative boundary.
    boundary = gpd.read_file(NAIROBI_BOUNDARY)

    if boundary.empty:
        raise ValueError("Nairobi boundary contains no features.")

    if boundary.crs is None or boundary.crs.to_epsg() != 32737:
        raise ValueError(
            "Nairobi boundary must use EPSG:32737."
        )

    if (
        boundary.geometry.isna().any()
        or boundary.geometry.is_empty.any()
        or not boundary.geometry.is_valid.all()
    ):
        raise ValueError(
            "Nairobi boundary contains missing, empty, "
            "or invalid geometries."
        )

    boundary_wgs84 = boundary.to_crs(DISPLAY_CRS)

    min_lon, min_lat, max_lon, max_lat = (
        boundary_wgs84.total_bounds
    )

    boundary_bounds = [
        [min_lat, min_lon],
        [max_lat, max_lon],
    ]

    center = [
        (min_lat + max_lat) / 2,
        (min_lon + max_lon) / 2,
    ]

    return {
        "image": display_rgba,
        "overlay_bounds": overlay_bounds,
        "boundary_geojson": boundary_wgs84.__geo_interface__,
        "boundary_bounds": boundary_bounds,
        "center": center,
    }


def build_susceptibility_map(selected_location=None):
    """Build the Folium map and optionally display a selected marker."""

    layers = _load_display_layers()

    susceptibility_map = folium.Map(
        location=layers["center"],
        zoom_start=11,
        tiles="OpenStreetMap",
        control_scale=True,
        prefer_canvas=True,
    )

    folium.raster_layers.ImageOverlay(
        image=layers["image"],
        bounds=layers["overlay_bounds"],
        opacity=1.0,
        name="Flood susceptibility classes",
        interactive=False,
        zindex=1,
    ).add_to(susceptibility_map)

    folium.GeoJson(
        data=layers["boundary_geojson"],
        name="Nairobi County boundary",
        style_function=lambda feature: {
            "color": "#252525",
            "weight": 2,
            "fillOpacity": 0,
        },
    ).add_to(susceptibility_map)

    if selected_location is not None:
        latitude = selected_location["latitude"]
        longitude = selected_location["longitude"]

        folium.Marker(
            location=[latitude, longitude],
            tooltip="Selected location",
            popup=(
                f"Latitude: {latitude:.7f}<br>"
                f"Longitude: {longitude:.7f}"
            ),
            icon=folium.Icon(
                color="red",
                icon="map-marker",
            ),
        ).add_to(susceptibility_map)

    folium.LayerControl(collapsed=True).add_to(
        susceptibility_map
    )

    susceptibility_map.fit_bounds(
        layers["boundary_bounds"]
    )

    return susceptibility_map
