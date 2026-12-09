"""Tests for WGS 84 and production-grid location validation."""

import unittest

import numpy as np
from affine import Affine
from shapely.geometry import box

from src.app.location_service import (
    parse_wgs84_coordinates,
    validate_wgs84_location,
)


class SyntheticTransformer:
    """Map test coordinates to a small synthetic projected grid."""

    def transform(self, longitude, latitude, errcheck=True):
        easting = 280000.0 + (longitude - 36.8) * 100.0
        northing = 9858000.0 + (latitude + 1.3) * 100.0
        return easting, northing


class TestLocationService(unittest.TestCase):

    def setUp(self):
        valid_mask = np.array(
            [
                [True, False],
                [True, True],
            ],
            dtype=bool,
        )
        valid_mask.setflags(write=False)

        self.resources = {
            "boundary_geometry": box(
                279980.0,
                9857980.0,
                280030.0,
                9858020.0,
            ),
            "transformer": SyntheticTransformer(),
            "transform": Affine(
                10.0, 0.0, 279990.0,
                0.0, -10.0, 9858010.0,
            ),
            "width": 2,
            "height": 2,
            "valid_mask": valid_mask,
        }

    def test_valid_coordinate_parsing(self):
        result = parse_wgs84_coordinates("-1.2864", "36.8172")
        self.assertEqual(result, (-1.2864, 36.8172))

    def test_geographic_range_limits_are_accepted(self):
        self.assertEqual(
            parse_wgs84_coordinates("-90", "-180"),
            (-90.0, -180.0),
        )
        self.assertEqual(
            parse_wgs84_coordinates("90", "180"),
            (90.0, 180.0),
        )

    def test_missing_coordinate_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates(None, "36.8")

    def test_empty_coordinate_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("", "36.8")

    def test_non_numeric_coordinate_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("abc", "36.8")

    def test_latitude_above_range_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("91", "36.8")

    def test_latitude_below_range_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("-91", "36.8")

    def test_longitude_above_range_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("-1.3", "181")

    def test_longitude_below_range_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("-1.3", "-181")

    def test_nan_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("NaN", "36.8")

    def test_infinity_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("-1.3", "inf")

    def test_negative_infinity_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_wgs84_coordinates("-1.3", "-inf")

    def test_valid_location_returns_production_cell(self):
        result = validate_wgs84_location(
            latitude=-1.25,
            longitude=36.75,
            resources=self.resources,
        )

        self.assertTrue(result["valid"])
        self.assertEqual(result["status"], "valid")
        self.assertEqual(result["row"], 0)
        self.assertEqual(result["column"], 0)
        self.assertAlmostEqual(result["easting"], 279995.0)
        self.assertAlmostEqual(result["northing"], 9858005.0)

    def test_outside_nairobi_boundary_is_rejected(self):
        result = validate_wgs84_location(
            latitude=-1.25,
            longitude=37.2,
            resources=self.resources,
        )

        self.assertFalse(result["valid"])
        self.assertEqual(result["status"], "outside_boundary")
        self.assertIsNone(result["row"])
        self.assertIsNone(result["column"])

    def test_inside_boundary_but_outside_raster_is_rejected(self):
        result = validate_wgs84_location(
            latitude=-1.25,
            longitude=37.0,
            resources=self.resources,
        )

        self.assertFalse(result["valid"])
        self.assertEqual(result["status"], "outside_raster")
        self.assertEqual(result["row"], 0)
        self.assertEqual(result["column"], 3)

    def test_nodata_cell_is_rejected(self):
        result = validate_wgs84_location(
            latitude=-1.25,
            longitude=36.85,
            resources=self.resources,
        )

        self.assertFalse(result["valid"])
        self.assertEqual(result["status"], "nodata")
        self.assertEqual(result["row"], 0)
        self.assertEqual(result["column"], 1)

    def test_boundary_edge_is_included_for_next_validation_step(self):
        result = validate_wgs84_location(
            latitude=-1.25,
            longitude=36.6,
            resources=self.resources,
        )

        self.assertEqual(result["status"], "outside_raster")


if __name__ == "__main__":
    unittest.main()
