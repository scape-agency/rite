# =============================================================================
# Test: ical_format_utc
# =============================================================================

"""
Tests for rite.markup.ical.ical_format_utc.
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
from rite.markup.ical.ical_format_utc import ical_format_utc, ICAL_UTC_FORMAT

# =============================================================================
# Test Functions
# =============================================================================


def test_ical_format_utc_aware() -> None:
    """An aware datetime is converted to UTC; microseconds dropped."""
    cet = timezone(timedelta(hours=1))
    value = datetime(2026, 1, 1, 10, 0, 5, 999, tzinfo=cet)
    assert ical_format_utc(value) == "20260101T090005Z"
    assert ICAL_UTC_FORMAT == "%Y%m%dT%H%M%SZ"


def test_ical_format_utc_naive_utc() -> None:
    """A naive datetime is UTC by default."""
    assert ical_format_utc(datetime(2026, 1, 1, 9)) == "20260101T090000Z"


def test_ical_format_utc_naive_local() -> None:
    """With naive='local' the machine's local time is used."""
    naive = datetime(2026, 7, 1, 12)
    expected = naive.astimezone(timezone.utc).strftime(ICAL_UTC_FORMAT)
    assert ical_format_utc(naive, naive="local") == expected


def test_ical_format_utc_bad_mode() -> None:
    """An unknown mode raises."""
    with pytest.raises(ValueError):
        ical_format_utc(datetime(2026, 1, 1), naive="zulu")  # type: ignore[arg-type]
