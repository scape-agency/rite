# =============================================================================
# Test: ical_build_vtimezone
# =============================================================================

"""
Tests for rite.markup.ical.ical_build_vtimezone.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, MAXYEAR, MINYEAR, timedelta, timezone, tzinfo
import sys
import zoneinfo

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.ical.ical_build_vtimezone import (
    _format_offset,
    ical_build_vtimezone,
    MAX_VTIMEZONE_SPAN_YEARS,
)

# =============================================================================
# Test Functions
# =============================================================================

UTC = timezone.utc


def test_vtimezone_amsterdam() -> None:
    """Standard and daylight observances with the right offsets."""
    lines = ical_build_vtimezone(
        "Europe/Amsterdam", datetime(2026, 6, 1, tzinfo=UTC)
    )
    assert lines[:2] == ["BEGIN:VTIMEZONE", "TZID:Europe/Amsterdam"]
    assert lines[-1] == "END:VTIMEZONE"
    assert "BEGIN:DAYLIGHT" in lines and "BEGIN:STANDARD" in lines
    assert "TZOFFSETTO:+0200" in lines and "TZOFFSETTO:+0100" in lines
    assert "TZNAME:CEST" in lines and "TZNAME:CET" in lines
    # Spring 2026: 29 March 02:00 local (in +0100) is the change.
    assert "DTSTART:20260329T020000" in lines
    # The 2025 and 2026 changes plus the opening observance.
    assert lines.count("BEGIN:DAYLIGHT") + lines.count("BEGIN:STANDARD") == 5


def test_vtimezone_no_dst() -> None:
    """A zone without changes has one observance."""
    lines = ical_build_vtimezone("UTC", datetime(2026, 1, 1, tzinfo=UTC))
    assert lines.count("BEGIN:STANDARD") == 1
    assert "TZOFFSETFROM:+0000" in lines


def test_vtimezone_long_span_capped() -> None:
    """A long span lists two windows, not every year between."""
    start = datetime(2026, 1, 1, tzinfo=UTC)
    end = datetime(MAXYEAR, 6, 1, tzinfo=UTC)
    lines = ical_build_vtimezone("Europe/Amsterdam", start, end)
    blocks = lines.count("END:DAYLIGHT") + lines.count("END:STANDARD")
    assert blocks < 4 * (MAX_VTIMEZONE_SPAN_YEARS + 6)


def test_vtimezone_earliest_years() -> None:
    """Years near the start of the calendar do not overflow."""
    lines = ical_build_vtimezone("UTC", datetime(MINYEAR, 6, 1, tzinfo=UTC))
    assert lines[-1] == "END:VTIMEZONE"


def test_vtimezone_unknown_zone() -> None:
    """An unknown zone raises."""
    with pytest.raises(zoneinfo.ZoneInfoNotFoundError):
        ical_build_vtimezone("Mars/Olympus", datetime(2026, 1, 1, tzinfo=UTC))


def test_format_offset_seconds() -> None:
    """Offsets with seconds and negative offsets are written in full."""
    assert _format_offset(timedelta(hours=-3, minutes=-30)) == "-0330"
    assert _format_offset(timedelta(minutes=19, seconds=32)) == "+001932"


class _NoName(tzinfo):
    """A fixed zone without a name."""

    def utcoffset(self, dt: datetime | None) -> timedelta:
        """One hour east of UTC."""
        return timedelta(hours=1)

    def dst(self, dt: datetime | None) -> timedelta:
        """No daylight saving time."""
        return timedelta(0)

    def tzname(self, dt: datetime | None) -> str | None:
        """No name."""
        return None


def test_vtimezone_zone_without_name(monkeypatch: pytest.MonkeyPatch) -> None:
    """A zone without a name gets no TZNAME line."""
    module = sys.modules["rite.markup.ical.ical_build_vtimezone"]
    monkeypatch.setattr(module, "ZoneInfo", lambda key: _NoName())
    lines = ical_build_vtimezone("X/Y", datetime(2026, 1, 1, tzinfo=UTC))
    assert not any(line.startswith("TZNAME:") for line in lines)
    assert "TZOFFSETTO:+0100" in lines
