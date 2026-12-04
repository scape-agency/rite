# =============================================================================
# Test: datetime_parse_iso
# =============================================================================

"""
Tests for rite.temporal.datetime.datetime_parse_iso.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime, timedelta, timezone, tzinfo

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.datetime.datetime_parse_iso import datetime_parse_iso

# =============================================================================
# Helpers
# =============================================================================

UTC = timezone.utc


class _NoOffset(tzinfo):
    """A tzinfo that does not know its offset (counts as naive)."""

    def utcoffset(self, dt: datetime | None) -> timedelta | None:
        """No offset."""
        return None


# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2024-01-15T10:30:00Z", datetime(2024, 1, 15, 10, 30, tzinfo=UTC)),
        ("2024-01-15T10:30:00z", datetime(2024, 1, 15, 10, 30, tzinfo=UTC)),
        (
            " 2024-01-15T10:30:00+02:00 ",
            datetime(2024, 1, 15, 8, 30, tzinfo=UTC),
        ),
        (
            "2024-12-11 11:42:34.049271+00",
            datetime(2024, 12, 11, 11, 42, 34, 49271, tzinfo=UTC),
        ),
        ("2024-01-15T10:30", datetime(2024, 1, 15, 10, 30, tzinfo=UTC)),
        ("2024-01-15", datetime(2024, 1, 15, tzinfo=UTC)),
        (date(2024, 1, 15), datetime(2024, 1, 15, tzinfo=UTC)),
        (
            datetime(2024, 1, 15, 10, 30),
            datetime(2024, 1, 15, 10, 30, tzinfo=UTC),
        ),
        (0, datetime(1970, 1, 1, tzinfo=UTC)),
        (1.5, datetime(1970, 1, 1, 0, 0, 1, 500000, tzinfo=UTC)),
    ],
)
def test_datetime_parse_iso_accepts(value: object, expected: datetime) -> None:
    """Text, dates, datetimes and epoch seconds become aware UTC."""
    result = datetime_parse_iso(value)
    assert result == expected
    assert result is not None and result.tzinfo is UTC


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "   ",
        "None",
        "null",
        "not a date",
        "2024-13-01",
        "2024-02-30T00:00",
        True,
        False,
        [],
        b"2024-01-01",
        float("nan"),
        float("inf"),
        10**20,
        "0001-01-01T00:00+01:00",
        "9" * 10000,
    ],
)
def test_datetime_parse_iso_refuses(value: object) -> None:
    """Missing, malformed and out-of-range input gives None."""
    assert datetime_parse_iso(value) is None


def test_datetime_parse_iso_naive_modes() -> None:
    """naive decides: read as UTC, keep naive, or refuse."""
    text = "2024-01-15T10:30"
    assert datetime_parse_iso(text, naive="keep") == datetime(
        2024, 1, 15, 10, 30
    )
    assert datetime_parse_iso(text, naive="none") is None
    odd = datetime(2024, 1, 15, 10, 30, tzinfo=_NoOffset())
    kept = datetime_parse_iso(odd, naive="keep")
    assert kept is not None and kept.tzinfo is None
    assert datetime_parse_iso(odd) == datetime(2024, 1, 15, 10, 30, tzinfo=UTC)
    with pytest.raises(ValueError):
        datetime_parse_iso(text, naive="local")  # type: ignore[arg-type]


def test_datetime_parse_iso_aware_untouched_by_naive_mode() -> None:
    """An aware value is never refused or stripped by the naive mode."""
    text = "2024-01-15T10:30+02:00"
    for mode in ("utc", "keep", "none"):
        result = datetime_parse_iso(text, naive=mode)  # type: ignore[arg-type]
        assert result == datetime(2024, 1, 15, 8, 30, tzinfo=UTC)


def test_datetime_parse_iso_keep_offset() -> None:
    """to_utc=False keeps the written offset (the same instant)."""
    result = datetime_parse_iso("2024-01-15T10:30+02:00", to_utc=False)
    assert result is not None
    assert result.utcoffset() == timedelta(hours=2)
    assert result == datetime(2024, 1, 15, 8, 30, tzinfo=UTC)
