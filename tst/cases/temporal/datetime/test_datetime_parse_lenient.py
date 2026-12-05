# =============================================================================
# Test: datetime_parse_lenient
# =============================================================================

"""
Tests for rite.temporal.datetime.datetime_parse_lenient.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime as dt
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.datetime.datetime_parse_lenient import (
    datetime_parse_lenient,
)

# =============================================================================
# Test Functions
# =============================================================================

UTC = dt.timezone.utc
MIDNIGHT = dt.time(0, 0)


def _utc(*parts: int) -> dt.datetime:
    """An aware UTC datetime."""
    return dt.datetime(*parts, tzinfo=UTC)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("2027-03-01", _utc(2027, 3, 1, 23, 59, 59)),
        ("2027-03-01T10:00:00Z", _utc(2027, 3, 1, 10)),
        ("2027-03-01T10:00", _utc(2027, 3, 1, 10)),
        ("2027-03-01 10:30:15", _utc(2027, 3, 1, 10, 30, 15)),
        ("2027/03/01", _utc(2027, 3, 1, 23, 59, 59)),
        ("01-03-2027", _utc(2027, 3, 1, 23, 59, 59)),
        ("01.03.2027", _utc(2027, 3, 1, 23, 59, 59)),
        ("03/04/2027", _utc(2027, 4, 3, 23, 59, 59)),
        ("03/31/2027", _utc(2027, 3, 31, 23, 59, 59)),
        ("1 Mar 2027", _utc(2027, 3, 1, 23, 59, 59)),
        ("1 March 2027", _utc(2027, 3, 1, 23, 59, 59)),
        ("Mar 1, 2027", _utc(2027, 3, 1, 23, 59, 59)),
        ("March 1, 2027", _utc(2027, 3, 1, 23, 59, 59)),
        ("1800000000", _utc(2027, 1, 15, 8, 0)),
        ("1800000000000", _utc(2027, 1, 15, 8, 0)),
        (1800000000, _utc(2027, 1, 15, 8, 0)),
        (1800000000000.0, _utc(2027, 1, 15, 8, 0)),
        (dt.date(2027, 3, 1), _utc(2027, 3, 1, 23, 59, 59)),
        (dt.datetime(2027, 3, 1, 9), _utc(2027, 3, 1, 9)),
    ],
)
def test_parses(value: Any, expected: dt.datetime) -> None:
    """ISO, written forms, timestamps and date objects, all aware UTC.

    A value without a time is the end of that day by default.
    """
    parsed = datetime_parse_lenient(value)
    assert parsed == expected
    assert parsed is not None and parsed.tzinfo is not None


@pytest.mark.parametrize(
    "value",
    [
        None,
        True,
        False,
        "",
        "  ",
        "never",
        "NULL",
        "n/a",
        "-",
        "0",
        "tomorrow",
        "31/31/2027",
        "12345678",
        chr(0xB2) * 9,
        10**30,
        float("nan"),
    ],
)
def test_not_a_date(value: Any) -> None:
    """Empty markers, junk and impossible values give None."""
    assert datetime_parse_lenient(value) is None


def test_offset_kept() -> None:
    """An explicit offset is kept, not converted."""
    parsed = datetime_parse_lenient("2027-03-01T10:00:00+02:00")
    assert parsed == _utc(2027, 3, 1, 8)
    assert parsed is not None
    assert parsed.utcoffset() == dt.timedelta(hours=2)


def test_aware_datetime_kept() -> None:
    """An aware datetime comes back as it is."""
    zone = dt.timezone(dt.timedelta(hours=-5))
    value = dt.datetime(2027, 3, 1, 9, tzinfo=zone)
    assert datetime_parse_lenient(value) is value


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("2027-03-01", _utc(2027, 3, 1)),
        ("01/03/2027", _utc(2027, 3, 1)),
        (dt.date(2027, 3, 1), _utc(2027, 3, 1)),
        ("2027-03-01 10:00", _utc(2027, 3, 1, 10)),
        ("2027-03-01T10:00", _utc(2027, 3, 1, 10)),
    ],
)
def test_time_of_day(value: Any, expected: dt.datetime) -> None:
    """A value without a time gets time_of_day; others keep theirs."""
    assert datetime_parse_lenient(value, time_of_day=MIDNIGHT) == expected


def test_unpadded_date_time_is_utc() -> None:
    """A date and time ISO cannot read (no zero padding) is read as UTC."""
    assert datetime_parse_lenient("2027-3-1 9:05") == dt.datetime(
        2027, 3, 1, 9, 5, tzinfo=UTC
    )
