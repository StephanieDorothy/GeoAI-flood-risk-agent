"""WGS 84 coordinate input and basic validation services."""

from math import isfinite


def parse_wgs84_coordinates(latitude, longitude):
    """Parse and validate numeric WGS 84 latitude and longitude.

    Returns:
        tuple[float, float]: Latitude and longitude in decimal degrees.

    Raises:
        ValueError: If either coordinate is missing, non-numeric,
            non-finite, or outside its valid WGS 84 range.
    """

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
