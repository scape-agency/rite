# =============================================================================
# Test: datetime_to_timestamp
# =============================================================================

"""
Tests for rite.temporal.datetime.datetime_to_timestamp.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.datetime.datetime_from_timestamp import (
    datetime_from_timestamp,
)
from rite.temporal.datetime.datetime_to_timestamp import (
    datetime_to_timestamp,
)

# =============================================================================
# Imports
# =============================================================================


# =============================================================================
# Test Functions
# =============================================================================


class TestDatetimeToTimestamp:
    """Tests for datetime_to_timestamp function."""

    def test_epoch_datetime(self) -> None:
        """Test timestamp for epoch datetime."""
        dt = datetime(1970, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
        result = datetime_to_timestamp(dt)
        assert result == 0

    def test_one_day_after_epoch(self) -> None:
        """Test timestamp one day after epoch."""
        dt = datetime(1970, 1, 2, 0, 0, 0, tzinfo=timezone.utc)
        result = datetime_to_timestamp(dt)
        assert result == 86400  # 24 * 60 * 60

    def test_recent_datetime(self) -> None:
        """Test timestamp for recent datetime."""
        dt = datetime(2024, 12, 27, 0, 0, 0, tzinfo=timezone.utc)
        result = datetime_to_timestamp(dt)
        # Should be a large positive number
        assert result > 0
        assert result > 1700000000

    def test_returns_integer(self) -> None:
        """Test that result is integer type."""
        dt = datetime(2024, 12, 27, 15, 30, 45, tzinfo=timezone.utc)
        result = datetime_to_timestamp(dt)
        assert isinstance(result, int)

    def test_microseconds_truncated(self) -> None:
        """Test that microseconds are truncated to seconds."""
        dt1 = datetime(2024, 12, 27, 15, 30, 45, 100000, tzinfo=timezone.utc)
        dt2 = datetime(2024, 12, 27, 15, 30, 45, 900000, tzinfo=timezone.utc)
        # Both should round down to same second
        result1 = datetime_to_timestamp(dt1)
        result2 = datetime_to_timestamp(dt2)
        assert result1 == result2

    @pytest.mark.parametrize(
        "year,month,day,expected_range",
        [
            (1970, 1, 1, (0, 1)),  # Epoch
            (1970, 1, 2, (86400, 86401)),  # One day after
            (2024, 12, 27, (1735257600, 1735257601)),  # Recent
        ],
    )
    def test_various_dates(
        self, year: int, month: int, day: int, expected_range: tuple[int, int]
    ) -> None:
        """Test timestamps for various dates."""
        dt = datetime(year, month, day, 0, 0, 0, tzinfo=timezone.utc)
        result = datetime_to_timestamp(dt)
        assert expected_range[0] <= result <= expected_range[1]

    def test_roundtrip_conversion(self) -> None:
        """Test conversion back and forth."""
        dt_original = datetime(2024, 6, 15, 14, 30, 45, tzinfo=timezone.utc)
        timestamp = datetime_to_timestamp(dt_original)
        dt_recovered = datetime_from_timestamp(timestamp)
        # Timestamps lose microsecond precision
        assert dt_recovered.year == dt_original.year
        assert dt_recovered.month == dt_original.month
        assert dt_recovered.day == dt_original.day
        assert dt_recovered.hour == dt_original.hour
        assert dt_recovered.minute == dt_original.minute
        assert dt_recovered.second == dt_original.second


def test_datetime_to_timestamp_naive_is_utc_by_default() -> None:
    """A naive datetime is read as UTC, the same on every host."""
    assert datetime_to_timestamp(datetime(1970, 1, 2)) == 86400


def test_datetime_to_timestamp_naive_local() -> None:
    """naive="local" reads a naive datetime in the host timezone."""
    naive = datetime(2024, 6, 15, 12, 0)
    expected = int(naive.timestamp())
    assert datetime_to_timestamp(naive, naive="local") == expected


def test_datetime_to_timestamp_bad_naive_mode() -> None:
    """An unknown naive mode raises."""
    with pytest.raises(ValueError):
        datetime_to_timestamp(datetime(2024, 1, 1), naive="x")  # type: ignore


def test_datetime_to_timestamp_float_and_floor() -> None:
    """as_float keeps the fraction; ints floor (also before 1970)."""
    dt = datetime(1970, 1, 1, 0, 0, 1, 500000, tzinfo=timezone.utc)
    assert datetime_to_timestamp(dt, as_float=True) == 1.5
    before = datetime(1969, 12, 31, 23, 59, 59, 500000, tzinfo=timezone.utc)
    assert datetime_to_timestamp(before) == -1
    assert datetime_to_timestamp(before, as_float=True) == -0.5


def test_datetime_to_timestamp_aware_offset() -> None:
    """An aware datetime in another zone gives the same instant."""
    tz = timezone(timedelta(hours=2))
    assert datetime_to_timestamp(datetime(1970, 1, 1, 2, tzinfo=tz)) == 0
