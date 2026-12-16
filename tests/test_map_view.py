
import geopandas as gpd
import numpy as np
import pytest
import rasterio
from rasterio.transform import from_origin
from shapely.geometry import box

from src.app import map_view


def write_classified_raster(
    path,
    *,
    crs="EPSG:32737",
    nodata=0,
    values=None,
    count=1,
):
    if values is None:
        values = np.array(
            [
                [1, 2, 3],
                [4, 5, 0],
            ],
            dtype=np.uint8,
        )

    if count > 1:
        data = np.stack([values] * count)
    else:
        data = values

    with rasterio.open(
        path,
        "w",
        driver="GTiff",
        height=values.shape[0],
        width=values.shape[1],
        count=count,
        dtype="uint8",
        crs=crs,
        transform=from_origin(500000, 9850000, 30, 30),
        nodata=nodata,
    ) as dst:
        if count == 1:
            dst.write(data, 1)
        else:
            dst.write(data)


def write_boundary(path, *, crs="EPSG:32737"):
    boundary = gpd.GeoDataFrame(
        {"name": ["Test boundary"]},
        geometry=[box(499900, 9849900, 500200, 9850100)],
        crs=crs,
    )
    boundary.to_file(path, driver="GPKG")


@pytest.fixture
def spatial_files(tmp_path, monkeypatch):
    raster_path = tmp_path / "classified.tif"
    boundary_path = tmp_path / "boundary.gpkg"

    write_classified_raster(raster_path)
    write_boundary(boundary_path)

    monkeypatch.setattr(
        map_view,
        "CLASSIFIED_RASTER",
        raster_path,
    )
    monkeypatch.setattr(
        map_view,
        "NAIROBI_BOUNDARY",
        boundary_path,
    )

    map_view._load_display_layers.clear()

    yield raster_path, boundary_path

    map_view._load_display_layers.clear()


def test_missing_classified_raster_raises_file_not_found(
    spatial_files,
):
    raster_path, _ = spatial_files
    raster_path.unlink()

    with pytest.raises(FileNotFoundError, match="Classified raster"):
        map_view._load_display_layers()


def test_missing_boundary_raises_file_not_found(
    spatial_files,
):
    _, boundary_path = spatial_files
    boundary_path.unlink()

    with pytest.raises(FileNotFoundError, match="Nairobi boundary"):
        map_view._load_display_layers()


def test_wrong_raster_crs_is_rejected(spatial_files):
    raster_path, _ = spatial_files

    write_classified_raster(
        raster_path,
        crs="EPSG:4326",
    )

    with pytest.raises(ValueError, match="EPSG:32737"):
        map_view._load_display_layers()


def test_multiband_classified_raster_is_rejected(spatial_files):
    raster_path, _ = spatial_files

    write_classified_raster(
        raster_path,
        count=2,
    )

    with pytest.raises(ValueError, match="exactly one band"):
        map_view._load_display_layers()


def test_wrong_raster_nodata_is_rejected(spatial_files):
    raster_path, _ = spatial_files

    write_classified_raster(
        raster_path,
        nodata=255,
    )

    with pytest.raises(ValueError, match="NoData=0"):
        map_view._load_display_layers()


def test_unexpected_class_values_are_rejected(spatial_files):
    raster_path, _ = spatial_files

    values = np.array(
        [
            [1, 2, 3],
            [4, 6, 0],
        ],
        dtype=np.uint8,
    )

    write_classified_raster(
        raster_path,
        values=values,
    )

    with pytest.raises(ValueError, match="five expected valid classes"):
        map_view._load_display_layers()


def test_boundary_with_wrong_crs_is_rejected(spatial_files):
    _, boundary_path = spatial_files

    write_boundary(
        boundary_path,
        crs="EPSG:4326",
    )

    with pytest.raises(
        ValueError,
        match="Nairobi boundary must use EPSG:32737",
    ):
        map_view._load_display_layers()


def test_valid_resources_create_display_layers(spatial_files):
    layers = map_view._load_display_layers()

    assert set(layers) == {
        "image",
        "overlay_bounds",
        "boundary_geojson",
        "boundary_bounds",
        "center",
    }

    image = layers["image"]

    assert image.ndim == 3
    assert image.shape[2] == 4
    assert image.dtype == np.uint8

    # Reprojected NoData cells remain transparent.
    assert np.any(image[:, :, 3] == 0)

    # Valid susceptibility classes are visible.
    assert np.any(image[:, :, 3] > 0)

    assert len(layers["overlay_bounds"]) == 2
    assert len(layers["boundary_bounds"]) == 2
    assert len(layers["center"]) == 2

    # The transformed boundary must contain geographic coordinates.
    coordinates = layers["boundary_geojson"]["features"][0][
        "geometry"
    ]["coordinates"]

    assert coordinates


def test_map_contains_expected_layers_and_selected_marker(
    monkeypatch,
):
    image = np.zeros((2, 2, 4), dtype=np.uint8)
    image[:, :, 3] = 220

    layers = {
        "image": image,
        "overlay_bounds": [[-1.4, 36.7], [-1.1, 37.0]],
        "boundary_geojson": {
            "type": "FeatureCollection",
            "features": [],
        },
        "boundary_bounds": [[-1.4, 36.7], [-1.1, 37.0]],
        "center": [-1.25, 36.85],
    }

    monkeypatch.setattr(
        map_view,
        "_load_display_layers",
        lambda: layers,
    )

    susceptibility_map = map_view.build_susceptibility_map(
        selected_location={
            "latitude": -1.2864,
            "longitude": 36.8172,
        }
    )

    rendered_html = susceptibility_map.get_root().render()

    assert "Flood susceptibility classes" in rendered_html
    assert "Nairobi County boundary" in rendered_html
    assert "Selected location" in rendered_html
    assert "-1.2864000" in rendered_html
    assert "36.8172000" in rendered_html


def test_map_can_be_built_without_selected_marker(monkeypatch):
    layers = {
        "image": np.zeros((2, 2, 4), dtype=np.uint8),
        "overlay_bounds": [[-1.4, 36.7], [-1.1, 37.0]],
        "boundary_geojson": {
            "type": "FeatureCollection",
            "features": [],
        },
        "boundary_bounds": [[-1.4, 36.7], [-1.1, 37.0]],
        "center": [-1.25, 36.85],
    }

    monkeypatch.setattr(
        map_view,
        "_load_display_layers",
        lambda: layers,
    )

    susceptibility_map = map_view.build_susceptibility_map()

    rendered_html = susceptibility_map.get_root().render()

    assert "Flood susceptibility classes" in rendered_html
    assert "Nairobi County boundary" in rendered_html
    assert "Selected location" not in rendered_html
