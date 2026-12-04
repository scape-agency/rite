# =============================================================================
# Test: timezone_as_utc_instant
# =============================================================================

"""
Tests for rite.temporal.timezone.timezone_as_utc_instant.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# Import | Local Modules
from rite.temporal.timezone.timezone_as_utc_instant import (
    timezone_as_utc_instant,
)

# =============================================================================
# Test Functions
# =============================================================================

AMS = ZoneInfo("Europe/Amsterdam")


def test_timezone_as_utc_instant_elapsed_across_dst() -> None:
    """Elapsed time across the autumn change is right after conversion."""
    end = datetime(2026, 10, 25, 3, 30, tzinfo=AMS)
    start = datetime(2026, 10, 25, 1, 30, tzinfo=AMS)
    assert end - start == timedelta(hours=2)
    elapsed = timezone_as_utc_instant(end) - timezone_as_utc_instant(start)
    assert elapsed == timedelta(hours=3)


def test_timezone_as_utc_instant_converts_to_utc() -> None:
    """An aware datetime comes back in UTC."""
    result = timezone_as_utc_instant(datetime(2026, 7, 1, 9, tzinfo=AMS))
    assert result == datetime(2026, 7, 1, 7, tzinfo=timezone.utc)
    assert result.tzinfo is timezone.utc


def test_timezone_as_utc_instant_passes_naive_and_dates() -> None:
    """Naive datetimes and dates are returned unchanged."""
    naive = datetime(2026, 7, 1, 9)
    day = date(2026, 7, 1)
    assert timezone_as_utc_instant(naive) is naive
    assert timezone_as_utc_instant(day) is day
