# =============================================================================
# Test: timezone_format_offset
# =============================================================================

"""
Tests for rite.temporal.timezone.timezone_format_offset.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone, tzinfo
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.timezone.timezone_format_offset import (
    timezone_format_offset,
)

# =============================================================================
# Test Functions
# =============================================================================

WINTER = datetime(2024, 1, 15, 12, tzinfo=timezone.utc)
SUMMER = datetime(2024, 7, 15, 12, tzinfo=timezone.utc)


class _Unknown(tzinfo):
    """A tzinfo without an offset."""

    def utcoffset(self, dt: datetime | None) -> timedelta | None:
        """No offset."""
        return None

    def fromutc(self, dt: datetime) -> datetime:
        """Attach without shifting."""
        return dt.replace(tzinfo=self)


@pytest.mark.parametrize(
    "tz, at, expected",
    [
        ("America/New_York", WINTER, "UTC-05:00"),
        ("America/New_York", SUMMER, "UTC-04:00"),
        ("Asia/Kolkata", WINTER, "UTC+05:30"),
        ("Asia/Kathmandu", WINTER, "UTC+05:45"),
        ("UTC", WINTER, "UTC"),
        ("Europe/London", WINTER, "UTC"),
        (ZoneInfo("Europe/Amsterdam"), SUMMER, "UTC+02:00"),
        (timezone(timedelta(hours=-3, minutes=-30)), WINTER, "UTC-03:30"),
        (timezone(timedelta(minutes=19, seconds=32)), WINTER, "UTC+00:19:32"),
        (timezone(-timedelta(minutes=44, seconds=30)), WINTER, "UTC-00:44:30"),
        ("Europe/Amsterdam", datetime(2024, 7, 15, 12), "UTC+02:00"),
    ],
)
def test_timezone_format_offset(
    tz: object, at: datetime, expected: str
) -> None:
    """Offsets at a given moment, DST and historic seconds included."""
    assert timezone_format_offset(tz, at) == expected  # type: ignore[arg-type]


def test_timezone_format_offset_defaults_to_now() -> None:
    """Without at, the offset is taken now."""
    assert timezone_format_offset("Asia/Tokyo") == "UTC+09:00"
    assert timezone_format_offset(timezone.utc) == "UTC"


def test_timezone_format_offset_unknown_offset() -> None:
    """A tzinfo without an offset counts as UTC."""
    assert timezone_format_offset(_Unknown(), WINTER) == "UTC"


@pytest.mark.parametrize(
    "name, error",
    [("Mars/Olympus", ZoneInfoNotFoundError), ("../etc/passwd", ValueError)],
)
def test_timezone_format_offset_bad_name(name: str, error: type) -> None:
    """Unknown and malformed zone names raise."""
    with pytest.raises(error):
        timezone_format_offset(name, WINTER)
