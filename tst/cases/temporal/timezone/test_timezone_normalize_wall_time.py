# =============================================================================
# Test: timezone_normalize_wall_time
# =============================================================================

"""
Tests for rite.temporal.timezone.timezone_normalize_wall_time.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# Import | Local Modules
from rite.temporal.timezone.timezone_normalize_wall_time import (
    timezone_normalize_wall_time,
)

# =============================================================================
# Test Functions
# =============================================================================

AMS = ZoneInfo("Europe/Amsterdam")


def test_timezone_normalize_wall_time_gap() -> None:
    """A wall time in the spring-forward gap moves forward."""
    result = timezone_normalize_wall_time(datetime(2026, 3, 29, 2, 30), AMS)
    assert result.isoformat() == "2026-03-29T03:30:00+02:00"


def test_timezone_normalize_wall_time_existing() -> None:
    """An existing wall time is kept."""
    result = timezone_normalize_wall_time(datetime(2026, 7, 1, 9, 15), AMS)
    assert result.isoformat() == "2026-07-01T09:15:00+02:00"


def test_timezone_normalize_wall_time_ambiguous_keeps_fold() -> None:
    """In the repeated autumn hour the fold decides the offset."""
    first = timezone_normalize_wall_time(datetime(2026, 10, 25, 2, 30), AMS)
    second = timezone_normalize_wall_time(
        datetime(2026, 10, 25, 2, 30, fold=1), AMS
    )
    assert first.utcoffset() == timedelta(hours=2)
    assert second.utcoffset() == timedelta(hours=1)


def test_timezone_normalize_wall_time_aware() -> None:
    """An aware value is converted to the zone."""
    value = datetime(2026, 7, 1, 7, 0, tzinfo=timezone.utc)
    result = timezone_normalize_wall_time(value, AMS)
    assert result.isoformat() == "2026-07-01T09:00:00+02:00"
