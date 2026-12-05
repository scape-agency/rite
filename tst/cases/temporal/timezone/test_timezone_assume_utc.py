# =============================================================================
# Test: timezone_assume_utc
# =============================================================================

"""
Tests for rite.temporal.timezone.timezone_assume_utc.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone, tzinfo

# Import | Local Modules
from rite.temporal.timezone.timezone_assume_utc import timezone_assume_utc

# =============================================================================
# Test Functions
# =============================================================================


class _NoOffset(tzinfo):
    """A tzinfo that knows no offset (so the datetime is naive)."""

    def utcoffset(self, dt: datetime | None) -> None:
        return None


def test_timezone_assume_utc_naive() -> None:
    """A naive datetime gets UTC; the wall time stays."""
    value = timezone_assume_utc(datetime(2026, 3, 1, 12, 30))
    assert value == datetime(2026, 3, 1, 12, 30, tzinfo=timezone.utc)
    assert value.tzinfo is timezone.utc


def test_timezone_assume_utc_aware_unchanged() -> None:
    """An aware datetime is returned as it is, not converted."""
    zone = timezone(timedelta(hours=2))
    value = datetime(2026, 3, 1, 12, 30, tzinfo=zone)
    assert timezone_assume_utc(value) is value


def test_timezone_assume_utc_offsetless_tzinfo() -> None:
    """A tzinfo without an offset counts as naive."""
    value = datetime(2026, 3, 1, tzinfo=_NoOffset())
    assert timezone_assume_utc(value).tzinfo is timezone.utc


def test_timezone_assume_utc_none() -> None:
    """None passes through."""
    assert timezone_assume_utc(None) is None
