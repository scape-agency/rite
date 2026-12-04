# =============================================================================
# Test: duration_format
# =============================================================================

"""
Tests for rite.temporal.duration.duration_format.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_format import duration_format

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "duration, style, expected",
    [
        (timedelta(hours=2, minutes=30), "long", "2 hours 30 minutes"),
        (timedelta(hours=1, minutes=1), "long", "1 hour 1 minute"),
        (timedelta(minutes=1, seconds=5), "long", "1 minute 5 seconds"),
        (timedelta(seconds=1), "long", "1 second"),
        (timedelta(hours=1, seconds=5), "long", "1 hour"),
        (timedelta(0), "long", "0 minutes"),
        (timedelta(hours=25), "long", "25 hours"),
        (timedelta(hours=-1, minutes=-15), "long", "-1 hour 15 minutes"),
        (timedelta(hours=2, minutes=30), "short", "2h 30m"),
        (timedelta(seconds=45), "short", "45s"),
        (timedelta(0), "short", "0m"),
        (timedelta(minutes=-5), "short", "-5m"),
        (timedelta(hours=2, minutes=30), "colon", "02:30:00"),
        (timedelta(minutes=45), "colon", "00:45:00"),
        (timedelta(hours=100, seconds=1), "colon", "100:00:01"),
        (timedelta(minutes=-90), "colon", "-01:30:00"),
        (timedelta(hours=2, minutes=30), "decimal", "2.50"),
        (timedelta(seconds=54), "decimal", "0.02"),
        (timedelta(seconds=-10), "decimal", "0.00"),
        (timedelta(minutes=-90), "decimal", "-1.50"),
        (timedelta(seconds=59, microseconds=999999), "short", "59s"),
    ],
)
def test_duration_format(
    duration: timedelta, style: str, expected: str
) -> None:
    """All four styles, signs and rounding."""
    assert duration_format(duration, style) == expected  # type: ignore


def test_duration_format_default_style() -> None:
    """The default style is long."""
    assert duration_format(timedelta(minutes=2)) == "2 minutes"


def test_duration_format_unknown_style() -> None:
    """An unknown style raises."""
    with pytest.raises(ValueError):
        duration_format(timedelta(0), "iso")  # type: ignore[arg-type]
