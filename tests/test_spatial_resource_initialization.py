
import geopandas as gpd
import numpy as np
import pytest
import rasterio
from rasterio.transform import from_origin
from shapely.geometry import box

from src.app import location_service


def write_test_boundary(path, *, crs="EPSG:32737"):
    boundary = gpd.GeoDataFrame(
        {"name": ["Test boundary"]},
        geometry=[box(499900, 9849900, 500200, 9850100)],
        crs=crs,
    )
    boundary.to_file(path, driver="GPKG")


def write_test_raster(
    path,
    *,
    crs="EPSG:32737",
    dtype="float32",
    nodata=-9999.0,
    count=1,
    values=None,
):
    if values is None:
        values = np.array(
            [
                [0.5, 0.6],
                [0.7, -9999.0],
            ],
            dtype=np.float32,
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
        dtype=dtype,
        crs=crs,
        transform=from_origin(500000, 9850000, 30, 30),
        nodata=nodata,
    ) as dst:
        if count == 1:
            dst.write(data, 1)
        else:
            dst.write(data)


@pytest.fixture
def location_files(tmp_path, monkeypatch):
    boundary_path = tmp_path / "boundary.gpkg"
    raster_path = tmp_path / "continuous.tif"

    write_test_boundary(boundary_path)
    write_test_raster(raster_path)

    monkeypatch.setattr(
        location_service,
        "NAIROBI_BOUNDARY",
        boundary_path,
    )
    monkeypatch.setattr(
        location_service,
        "CONTINUOUS_RASTER",
        raster_path,
    )

    location_service.load_location_resources.clear()

    yield boundary_path, raster_path

    location_service.load_location_resources.clear()


def test_missing_boundary_raises_location_data_error(
    location_files,
):
    boundary_path, _ = location_files
    boundary_path.unlink()

    with pytest.raises(
        location_service.LocationDataError,
        match="boundary file not found",
    ):
        location_service.load_location_resources()


def test_missing_raster_raises_location_data_error(
    location_files,
):
    _, raster_path = location_files
    raster_path.unlink()

    with pytest.raises(
        location_service.LocationDataError,
        match="raster not found",
    ):
        location_service.load_location_resources()


def test_empty_boundary_is_rejected(location_files):
    boundary_path, _ = location_files

    empty_boundary = gpd.GeoDataFrame(
        {"name": []},
        geometry=gpd.GeoSeries([], crs="EPSG:32737"),
        crs="EPSG:32737",
    )
    empty_boundary.to_file(boundary_path, driver="GPKG")

    with pytest.raises(
        location_service.LocationDataError,
        match="contains no features",
    ):
        location_service.load_location_resources()


def test_boundary_with_wrong_crs_is_rejected(location_files):
    boundary_path, _ = location_files

    write_test_boundary(
        boundary_path,
        crs="EPSG:4326",
    )

    with pytest.raises(
        location_service.LocationDataError,
        match="boundary must use EPSG:32737",
    ):
        location_service.load_location_resources()


def test_raster_with_wrong_crs_is_rejected(location_files):
    _, raster_path = location_files

    write_test_raster(
        raster_path,
        crs="EPSG:4326",
    )

    with pytest.raises(
        location_service.LocationDataError,
        match="raster must use EPSG:32737",
    ):
        location_service.load_location_resources()


def test_multiband_raster_is_rejected(location_files):
    _, raster_path = location_files

    write_test_raster(
        raster_path,
        count=2,
    )

    with pytest.raises(
        location_service.LocationDataError,
        match="exactly one band",
    ):
        location_service.load_location_resources()


def test_wrong_raster_dtype_is_rejected(location_files):
    _, raster_path = location_files

    write_test_raster(
        raster_path,
        dtype="float64",
    )

    with pytest.raises(
        location_service.LocationDataError,
        match="float32",
    ):
        location_service.load_location_resources()


def test_wrong_raster_nodata_is_rejected(location_files):
    _, raster_path = location_files

    write_test_raster(
        raster_path,
        nodata=-1.0,
    )

    with pytest.raises(
        location_service.LocationDataError,
        match="NoData as -9999",
    ):
        location_service.load_location_resources()


def test_raster_with_no_valid_cells_is_rejected(location_files):
    _, raster_path = location_files

    values = np.full(
        (2, 2),
        -9999.0,
        dtype=np.float32,
    )

    write_test_raster(
        raster_path,
        values=values,
    )

    with pytest.raises(
        location_service.LocationDataError,
        match="no valid cells",
    ):
        location_service.load_location_resources()


def test_valid_resources_initialize_read_only_mask(location_files):
    resources = location_service.load_location_resources()

    assert resources["crs"].to_epsg() == 32737
    assert resources["width"] == 2
    assert resources["height"] == 2
    assert resources["nodata"] == -9999.0
    assert resources["valid_cell_count"] == 3

    assert resources["valid_mask"].shape == (2, 2)
    assert resources["valid_mask"].dtype == np.bool_
    assert resources["valid_mask"].flags.writeable is False

    assert resources["boundary_geometry"].is_valid
    assert not resources["boundary_geometry"].is_empty

    # The service must not allow accidental mutation of its cached mask.
    with pytest.raises(ValueError):
        resources["valid_mask"][0, 0] = False
