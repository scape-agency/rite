# =============================================================================
# Test: datetime_parse_rfc3339
# =============================================================================

"""
Tests for rite.temporal.datetime.datetime_parse_rfc3339.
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
from rite.temporal.datetime.datetime_parse_rfc3339 import (
    datetime_parse_rfc3339,
)

# =============================================================================
# Test Functions
# =============================================================================


UTC = timezone.utc


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("2026-12-05T10:30:00Z", datetime(2026, 12, 5, 10, 30, tzinfo=UTC)),
        ("2026-12-05t10:30:00z", datetime(2026, 12, 5, 10, 30, tzinfo=UTC)),
        (
            "2026-12-05T10:30:00.123456789Z",
            datetime(2026, 12, 5, 10, 30, 0, 123456, tzinfo=UTC),
        ),
        (
            "2026-12-05T10:30:00.1Z",
            datetime(2026, 12, 5, 10, 30, 0, 100000, tzinfo=UTC),
        ),
        (
            "2026-12-05T12:30:00+02:00",
            datetime(2026, 12, 5, 10, 30, tzinfo=UTC),
        ),
        (
            "2026-12-05T00:15:00-01:30",
            datetime(2026, 12, 5, 1, 45, tzinfo=UTC),
        ),
        (
            "2026-12-05T10:30:00-00:00",
            datetime(2026, 12, 5, 10, 30, tzinfo=UTC),
        ),
    ],
)
def test_datetime_parse_rfc3339(value: str, expected: datetime) -> None:
    """The RFC 3339 forms read, converted to UTC."""
    result = datetime_parse_rfc3339(value)
    assert result == expected
    assert result is not None and result.tzinfo is UTC


def test_datetime_parse_rfc3339_keeps_offset() -> None:
    """to_utc=False keeps the written offset."""
    result = datetime_parse_rfc3339("2026-12-05T12:30:00+02:00", to_utc=False)
    assert result is not None
    assert result.utcoffset() == timedelta(hours=2)
    assert result.hour == 12


@pytest.mark.parametrize(
    "value",
    [
        "2026-12-05T10:30:00",
        "2026-12-05",
        "2026-12-05 10:30:00Z",
        "2026-12-05T10:30Z",
        "2026-12-05T10:30:00+0200",
        "2026-12-05T10:30:00+02",
        "2026-12-05T10:30:00.Z",
        "2026-W49-6T10:30:00Z",
        "2026-13-05T10:30:00Z",
        "2026-02-30T10:30:00Z",
        "2026-12-05T24:00:00Z",
        "2026-12-05T10:30:60Z",
        "2026-12-05T10:30:00+24:00",
        "2026-12-05T10:30:00+01:60",
        "0000-01-01T00:00:00Z",
        "٢026-12-05T10:30:00Z",
        " 2026-12-05T10:30:00Z",
        "2026-12-05T10:30:00Z\n",
        "",
        None,
        20261205,
    ],
)
def test_datetime_parse_rfc3339_refuses(value: object) -> None:
    """Anything outside the strict form gives None."""
    assert datetime_parse_rfc3339(value) is None
