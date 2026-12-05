# =============================================================================
# Test: timezone_to_naive_utc
# =============================================================================

"""
Tests for rite.temporal.timezone.timezone_to_naive_utc.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone

# Import | Local Modules
from rite.temporal.timezone.timezone_to_naive_utc import timezone_to_naive_utc

# =============================================================================
# Test Functions
# =============================================================================


def test_timezone_to_naive_utc_aware() -> None:
    """An aware datetime is converted to UTC, then made naive."""
    zone = timezone(timedelta(hours=-5))
    value = datetime(2026, 3, 1, 22, 0, tzinfo=zone)
    assert timezone_to_naive_utc(value) == datetime(2026, 3, 2, 3, 0)


def test_timezone_to_naive_utc_naive_unchanged() -> None:
    """A naive datetime is returned as it is."""
    value = datetime(2026, 3, 1, 22, 0)
    assert timezone_to_naive_utc(value) is value


def test_timezone_to_naive_utc_none() -> None:
    """None passes through."""
    assert timezone_to_naive_utc(None) is None
