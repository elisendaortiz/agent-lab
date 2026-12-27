"""Temperature conversion between Celsius, Fahrenheit, Kelvin and Rankine."""

import math
from collections.abc import Iterable


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature between units.

    Units are "C", "F", "K" or "R" (Rankine), in either case. The result is not rounded.

    Raises:
        ValueError: If a unit is unknown, or value is NaN or below absolute zero.
    """
    source = from_unit.upper()
    target = to_unit.upper()
    for original, unit in ((from_unit, source), (to_unit, target)):
        if unit not in ("C", "F", "K", "R"):
            raise ValueError(
                f"Unknown unit {original!r}: expected 'C', 'F', 'K' or 'R'"
            )

    if math.isnan(value):
        raise ValueError("Temperature must be a number, got NaN")

    if source == "C":
        kelvin = value + 273.15
    elif source == "F":
        kelvin = (value + 459.67) * 5 / 9
    elif source == "R":
        kelvin = value * 5 / 9
    else:
        kelvin = value

    if kelvin < 0:
        raise ValueError(f"{value} {source} is below absolute zero")

    if source == target:
        return value
    if target == "C":
        return kelvin - 273.15
    if target == "F":
        return kelvin * 9 / 5 - 459.67
    if target == "R":
        return kelvin * 9 / 5
    return kelvin



def convert_temperatures(
    values: Iterable[float], from_unit: str, to_unit: str
) -> list[float]:
    """Convert each temperature in values between units and return a list.

    Each value goes through convert_temperature, so an invalid value raises the
    same ValueError. An empty input returns an empty list.
    """
    return [convert_temperature(value, from_unit, to_unit) for value in values]
