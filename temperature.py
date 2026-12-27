"""Temperature conversion between Celsius, Fahrenheit, Kelvin and Rankine."""

import argparse
import math
import sys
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
    same ValueError, with the position of the bad value added to the message.
    Unit errors do not depend on the value, so they are raised unchanged.
    An empty input returns an empty list.
    """
    result = []
    for index, value in enumerate(values):
        try:
            result.append(convert_temperature(value, from_unit, to_unit))
        except ValueError as error:
            # 0 C/F/K/R is valid in every unit, so this only fails for bad units.
            convert_temperature(0.0, from_unit, to_unit)
            raise ValueError(f"Invalid value at position {index}: {error}") from error
    return result


def is_freezing(value: float, unit: str) -> bool:
    """True at or below the freezing point of water.

    Units and errors are the same as for convert_temperature.
    """
    return convert_temperature(value, unit, "C") <= 0


def to_all_units(value: float, unit: str) -> dict[str, float]:
    """Return the temperature in every supported unit, keyed by "C", "F", "K" and "R".

    Units and errors are the same as for convert_temperature.

    For example, to_all_units(100, "C") returns approximately (results are not rounded):

        {"C": 100, "F": 212, "K": 373.15, "R": 671.67}
    """
    return {
        "C": convert_temperature(value, unit, "C"),
        "F": convert_temperature(value, unit, "F"),
        "K": convert_temperature(value, unit, "K"),
        "R": convert_temperature(value, unit, "R"),
    }


def main(argv: list[str] | None = None) -> int:
    """Command line entry point: temperature.py VALUE FROM_UNIT TO_UNIT.

    Prints the converted value rounded to 2 decimals and its unit. On bad input
    prints a short error to stderr and returns a non-zero exit code.
    """
    parser = argparse.ArgumentParser(
        prog="temperature.py",
        description="Convert a temperature between C, F, K and R.",
        epilog="example: python temperature.py 25 C F",
    )
    parser.add_argument("value", help="temperature to convert, e.g. 25")
    parser.add_argument("from_unit", help="unit to convert from: C, F, K or R")
    parser.add_argument("to_unit", help="unit to convert to: C, F, K or R")
    args = parser.parse_args(argv)

    try:
        value = float(args.value)
    except ValueError:
        print(f"Error: {args.value!r} is not a number", file=sys.stderr)
        return 1
    if math.isinf(value):
        print(f"Error: {args.value!r} is not a finite number", file=sys.stderr)
        return 1

    try:
        result = convert_temperature(value, args.from_unit, args.to_unit)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if not math.isfinite(result):
        print("Error: result is too large to represent", file=sys.stderr)
        return 1

    # Adding 0.0 turns -0.0 into 0.0 so tiny negatives print as 0.00.
    result = round(result, 2) + 0.0
    print(f"{result:.2f} {args.to_unit.upper()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
