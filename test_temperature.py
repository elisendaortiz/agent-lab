import pytest

from temperature import convert_temperature, convert_temperatures, is_freezing, main, to_all_units

ABSOLUTE_ZERO = {"C": -273.15, "F": -459.67, "K": 0, "R": 0}
UNIT_PAIRS = [(a, b) for a in "CFKR" for b in "CFKR"]


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (0, "C", "F", 32),
        (100, "C", "F", 212),
        (-40, "C", "F", -40),
        (0, "C", "K", 273.15),
        (100, "C", "K", 373.15),
        (32, "F", "C", 0),
        (212, "F", "C", 100),
        (-40, "F", "C", -40),
        (32, "F", "K", 273.15),
        (212, "F", "K", 373.15),
        (273.15, "K", "C", 0),
        (373.15, "K", "C", 100),
        (273.15, "K", "F", 32),
        (373.15, "K", "F", 212),
        (0, "C", "R", 491.67),
        (212, "F", "R", 671.67),
        (100, "K", "R", 180),
        (491.67, "R", "C", 0),
        (671.67, "R", "F", 212),
        (180, "R", "K", 100),
    ],
)
def test_known_values(value, from_unit, to_unit, expected):
    result = convert_temperature(value, from_unit, to_unit)
    assert result == pytest.approx(expected, abs=1e-9)


@pytest.mark.parametrize("from_unit, to_unit", UNIT_PAIRS)
def test_absolute_zero(from_unit, to_unit):
    result = convert_temperature(ABSOLUTE_ZERO[from_unit], from_unit, to_unit)
    assert result == ABSOLUTE_ZERO[to_unit]


@pytest.mark.parametrize("unit", ["C", "F", "K", "R"])
def test_same_unit_returns_value_unchanged(unit):
    assert convert_temperature(12.3, unit, unit) == 12.3


def test_units_are_case_insensitive():
    assert convert_temperature(100, "c", "f") == pytest.approx(212)
    assert convert_temperature(180, "r", "k") == pytest.approx(100)


@pytest.mark.parametrize("from_unit, to_unit", UNIT_PAIRS)
def test_round_trip(from_unit, to_unit):
    converted = convert_temperature(56.7, from_unit, to_unit)
    assert convert_temperature(converted, to_unit, from_unit) == pytest.approx(56.7)


@pytest.mark.parametrize("from_unit, to_unit", [("X", "C"), ("C", "X"), ("", "K")])
def test_unknown_unit_raises(from_unit, to_unit):
    with pytest.raises(ValueError, match="Unknown unit"):
        convert_temperature(300, from_unit, to_unit)


@pytest.mark.parametrize("from_unit, to_unit", UNIT_PAIRS)
def test_below_absolute_zero_raises(from_unit, to_unit):
    with pytest.raises(ValueError, match="below absolute zero"):
        convert_temperature(ABSOLUTE_ZERO[from_unit] - 0.01, from_unit, to_unit)


@pytest.mark.parametrize("from_unit, to_unit", UNIT_PAIRS)
def test_nan_raises(from_unit, to_unit):
    with pytest.raises(ValueError, match="NaN"):
        convert_temperature(float("nan"), from_unit, to_unit)


@pytest.mark.parametrize("from_unit, to_unit", UNIT_PAIRS)
def test_list_matches_single_conversions(from_unit, to_unit):
    values = [ABSOLUTE_ZERO[from_unit], 0, 25.5, 100]
    expected = [convert_temperature(v, from_unit, to_unit) for v in values]
    assert convert_temperatures(values, from_unit, to_unit) == expected


def test_list_known_values():
    assert convert_temperatures([0, 100, -40], "C", "F") == pytest.approx(
        [32, 212, -40]
    )


def test_list_empty_returns_empty_list():
    assert convert_temperatures([], "C", "F") == []


def test_list_returns_a_list():
    assert isinstance(convert_temperatures((1, 2), "C", "K"), list)


def test_list_unknown_unit_raises():
    with pytest.raises(ValueError, match="Unknown unit"):
        convert_temperatures([1], "X", "C")


def test_list_below_absolute_zero_raises():
    with pytest.raises(ValueError, match="below absolute zero"):
        convert_temperatures([10, -300], "C", "K")


def test_list_nan_raises():
    with pytest.raises(ValueError, match="NaN"):
        convert_temperatures([1, float("nan")], "C", "K")


def test_list_error_includes_position_below_absolute_zero():
    with pytest.raises(ValueError, match=r"position 1: .*below absolute zero"):
        convert_temperatures([10, -300, 5], "C", "K")


def test_list_error_includes_position_nan():
    with pytest.raises(ValueError, match=r"position 2: .*NaN"):
        convert_temperatures([1, 2, float("nan")], "C", "K")


def test_list_unknown_unit_error_has_no_position():
    with pytest.raises(ValueError) as info:
        convert_temperatures([1, 2], "X", "C")
    assert "position" not in str(info.value)


@pytest.mark.parametrize(
    "value, unit, expected",
    [
        (-10, "C", True),
        (10, "C", False),
        (20, "F", True),
        (50, "F", False),
        (260, "K", True),
        (300, "K", False),
        (480, "R", True),
        (500, "R", False),
        (-10, "c", True),
        (0, "C", True),
        (32, "F", True),
        (273.15, "K", True),
        (491.67, "R", True),
    ],
)
def test_is_freezing(value, unit, expected):
    assert is_freezing(value, unit) is expected


@pytest.mark.parametrize("value, unit", [(100, "C"), (212, "F"), (373.15, "K"), (671.67, "R"), (100, "c")])
def test_to_all_units(value, unit):
    expected = {"C": 100, "F": 212, "K": 373.15, "R": 671.67}
    assert to_all_units(value, unit) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, unit, message",
    [
        (1, "X", "Unknown unit"),
        (-300, "C", "below absolute zero"),
        (float("nan"), "C", "NaN"),
    ],
)
def test_is_freezing_invalid_input_raises(value, unit, message):
    with pytest.raises(ValueError, match=message):
        is_freezing(value, unit)


@pytest.mark.parametrize(
    "value, unit, message",
    [
        (1, "X", "Unknown unit"),
        (-300, "C", "below absolute zero"),
        (float("nan"), "C", "NaN"),
    ],
)
def test_to_all_units_invalid_input_raises(value, unit, message):
    with pytest.raises(ValueError, match=message):
        to_all_units(value, unit)


@pytest.mark.parametrize("unit", ["C", "F", "K", "R"])
def test_to_all_units_absolute_zero(unit):
    assert to_all_units(ABSOLUTE_ZERO[unit], unit) == pytest.approx(ABSOLUTE_ZERO, abs=1e-9)


@pytest.mark.parametrize("unit", ["C", "F", "K", "R"])
def test_to_all_units_just_below_absolute_zero_raises(unit):
    with pytest.raises(ValueError, match="below absolute zero"):
        to_all_units(ABSOLUTE_ZERO[unit] - 0.001, unit)


def test_cli_prints_rounded_value_and_unit(capsys):
    assert main(["25", "C", "F"]) == 0
    assert capsys.readouterr().out == "77.00 F\n"


def test_cli_accepts_lowercase_units_and_negative_values(capsys):
    assert main(["-40", "c", "f"]) == 0
    assert capsys.readouterr().out == "-40.00 F\n"


def test_cli_rounds_to_two_decimals(capsys):
    assert main(["1", "F", "C"]) == 0
    assert capsys.readouterr().out == "-17.22 C\n"


def test_cli_prints_zero_instead_of_negative_zero(capsys):
    assert main(["-0.001", "C", "C"]) == 0
    assert capsys.readouterr().out == "0.00 C\n"


def test_cli_overflowing_result_prints_error_and_fails(capsys):
    assert main(["1e308", "C", "F"]) != 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Error" in captured.err


@pytest.mark.parametrize(
    "args, message",
    [
        (["25", "X", "F"], "Unknown unit"),
        (["25", "C", "X"], "Unknown unit"),
        (["abc", "C", "F"], "not a number"),
        (["nan", "C", "F"], "NaN"),
        (["inf", "C", "F"], "finite"),
        (["-300", "C", "F"], "below absolute zero"),
    ],
)
def test_cli_bad_input_prints_error_and_fails(args, message, capsys):
    assert main(args) != 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert message in captured.err
    assert "Traceback" not in captured.err


def test_cli_without_arguments_shows_usage(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main([])
    assert exit_info.value.code != 0
    assert "usage:" in capsys.readouterr().err


def test_cli_as_script(tmp_path):
    import subprocess
    import sys
    from pathlib import Path

    script = Path(__file__).parent / "temperature.py"
    ok = subprocess.run([sys.executable, str(script), "25", "C", "F"], capture_output=True, text=True)
    assert (ok.returncode, ok.stdout) == (0, "77.00 F\n")
    bad = subprocess.run([sys.executable, str(script), "25", "C", "X"], capture_output=True, text=True)
    assert bad.returncode != 0 and "Traceback" not in bad.stderr
