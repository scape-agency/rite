# =============================================================================
# Test: duration_parse
# =============================================================================

"""
Tests for rite.temporal.duration.duration_parse.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta
import time

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_parse import duration_parse

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2:30", timedelta(hours=2, minutes=30)),
        ("0:05:09", timedelta(minutes=5, seconds=9)),
        ("100:00", timedelta(hours=100)),
        ("2h 30m", timedelta(hours=2, minutes=30)),
        ("2h30m", timedelta(hours=2, minutes=30)),
        ("1.5h", timedelta(hours=1.5)),
        (".5h", timedelta(minutes=30)),
        ("45m", timedelta(minutes=45)),
        ("30 min", timedelta(minutes=30)),
        ("2 Hours 15 Minutes", timedelta(hours=2, minutes=15)),
        ("1 hr 1 sec", timedelta(hours=1, seconds=1)),
        ("90s", timedelta(seconds=90)),
        ("1d 2h", timedelta(days=1, hours=2)),
        ("2 days", timedelta(days=2)),
        ("1d2h3m4s", timedelta(days=1, hours=2, minutes=3, seconds=4)),
        ("90", timedelta(minutes=90)),
        ("1.5", timedelta(minutes=1.5)),
        ("-1:30", -timedelta(hours=1, minutes=30)),
        ("- 15m", -timedelta(minutes=15)),
        ("+15m", timedelta(minutes=15)),
        ("  15M  ", timedelta(minutes=15)),
        (2.5, timedelta(hours=2.5)),
        (0, timedelta(0)),
        (-1, timedelta(hours=-1)),
        (timedelta(minutes=3), timedelta(minutes=3)),
    ],
)
def test_duration_parse(value: object, expected: timedelta) -> None:
    """Colon, unit and bare forms; numbers are hours by default."""
    assert duration_parse(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
        "-",
        "m",
        "1h30",
        "1ms",
        "1:90",
        "1:30:75",
        "1:3:5:7",
        "abc",
        "1,5h",
        "--5",
        "١:٣٠",
        "１h",
        "99999999999h",
        "9" * 5000 + ":00",
        True,
        None,
        [],
        float("nan"),
        float("inf"),
        10**20,
    ],
)
def test_duration_parse_refuses(value: object) -> None:
    """Anything that is no duration raises ValueError."""
    with pytest.raises(ValueError):
        duration_parse(value)


def test_duration_parse_default() -> None:
    """A default replaces the error."""
    assert duration_parse("soon", default=None) is None
    assert duration_parse(True, default=timedelta(0)) == timedelta(0)
    assert duration_parse("10m", default=None) == timedelta(minutes=10)


def test_duration_parse_units() -> None:
    """bare_unit and number_unit choose the unit of plain numbers."""
    assert duration_parse("600", bare_unit="seconds") == timedelta(minutes=10)
    assert duration_parse(600, number_unit="seconds") == timedelta(minutes=10)
    assert duration_parse("2", bare_unit="days") == timedelta(days=2)
    assert duration_parse(3, number_unit="minutes") == timedelta(minutes=3)


def test_duration_parse_bad_unit_name() -> None:
    """An unknown unit name is a programming error, default or not."""
    with pytest.raises(ValueError):
        duration_parse("1", bare_unit="weeks")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        duration_parse(1, number_unit="ms", default=None)  # type: ignore


@pytest.mark.parametrize(
    "value", ["1h" + " " * 50000 + "x", "1" * 50000 + "x", " 1h" * 20000]
)
def test_duration_parse_hostile_input_is_fast(value: str) -> None:
    """Long hostile strings fail quickly."""
    start = time.perf_counter()
    with pytest.raises(ValueError):
        duration_parse(value)
    assert time.perf_counter() - start < 1.0


#: The time-sheet reading: bare numbers are hours, decimal commas and
#: minutes after hours allowed.
TIMESHEET = {
    "bare_unit": "hours",
    "decimal_comma": True,
    "trailing_minutes": True,
}


@pytest.mark.parametrize(
    "value, minutes",
    [
        ("0", 0),
        ("8", 480),
        ("1:30", 90),
        ("0:45", 45),
        ("1,5", 90),
        ("1.5", 90),
        ("0.25", 15),
        ("0,25", 15),
        ("90m", 90),
        ("15 m", 15),
        ("2h", 120),
        ("2H", 120),
        ("1h30", 90),
        ("1h 30", 90),
        ("1 h 30", 90),
        ("1hr30", 90),
        ("1 hours 30", 90),
        ("1h 30m", 90),
        ("1,5h", 90),
        ("1,5h 15m", 105),
        ("1,5h15", 105),
        ("24", 1440),
        ("24:00", 1440),
    ],
)
def test_duration_parse_timesheet_forms(value: str, minutes: int) -> None:
    """Every form a time sheet accepts."""
    result = duration_parse(value, **TIMESHEET)  # type: ignore[arg-type]
    assert result == timedelta(minutes=minutes)


@pytest.mark.parametrize(
    "value", ["abc", "1:75", "h", "m", "1,5,5", "1m30", "1d 30", "1h 30s 5"]
)
def test_duration_parse_timesheet_rejects(value: str) -> None:
    """Text that is no duration stays invalid with the options on."""
    with pytest.raises(ValueError):
        duration_parse(value, **TIMESHEET)  # type: ignore[arg-type]


def test_duration_parse_options_are_off_by_default() -> None:
    """Without the options a decimal comma and 1h30 stay invalid."""
    for value in ("1,5", "1,5h", "1h30", "1h 30"):
        with pytest.raises(ValueError):
            duration_parse(value)
    assert duration_parse("1,5h", decimal_comma=True) == timedelta(hours=1.5)
    assert duration_parse("1h30", trailing_minutes=True) == timedelta(
        minutes=90
    )
    assert duration_parse("-1h30", trailing_minutes=True) == -timedelta(
        minutes=90
    )
