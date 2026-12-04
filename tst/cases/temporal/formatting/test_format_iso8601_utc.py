# =============================================================================
# Test: format_iso8601_utc
# =============================================================================

"""
Tests for rite.temporal.formatting.format_iso8601_utc.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.formatting.format_iso8601_utc import format_iso8601_utc

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "dt, expected",
    [
        (
            datetime(2024, 1, 15, 10, 30, tzinfo=timezone.utc),
            "2024-01-15T10:30:00Z",
        ),
        (datetime(2024, 1, 15, 10, 30), "2024-01-15T10:30:00Z"),
        (
            datetime(2024, 1, 15, 11, 30, tzinfo=timezone(timedelta(hours=1))),
            "2024-01-15T10:30:00Z",
        ),
        (
            datetime(2024, 7, 1, 12, 0, tzinfo=ZoneInfo("Europe/Amsterdam")),
            "2024-07-01T10:00:00Z",
        ),
        (
            datetime(2024, 1, 15, 10, 30, 0, 5, tzinfo=timezone.utc),
            "2024-01-15T10:30:00.000005Z",
        ),
    ],
)
def test_format_iso8601_utc(dt: datetime, expected: str) -> None:
    """Aware times are converted to UTC; naive ones are read as UTC."""
    assert format_iso8601_utc(dt) == expected


def test_format_iso8601_utc_options() -> None:
    """timespec and zulu shape the output; None passes."""
    dt = datetime(2024, 1, 15, 10, 30, 0, 123456, tzinfo=timezone.utc)
    assert format_iso8601_utc(dt, timespec="seconds") == "2024-01-15T10:30:00Z"
    assert (
        format_iso8601_utc(dt, timespec="milliseconds")
        == "2024-01-15T10:30:00.123Z"
    )
    assert (
        format_iso8601_utc(dt, timespec="seconds", zulu=False)
        == "2024-01-15T10:30:00+00:00"
    )
    assert format_iso8601_utc(None) is None
