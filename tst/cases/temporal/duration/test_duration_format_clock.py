# =============================================================================
# Test: duration_format_clock
# =============================================================================

"""
Tests for rite.temporal.duration.duration_format_clock.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta
from decimal import Decimal

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_format_clock import (
    duration_format_clock,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        (0, "0:00"),
        (75, "1:15"),
        (12.5, "0:13"),
        (12.4, "0:12"),
        (59.5, "1:00"),
        (3599.4, "59:59"),
        (3600, "1:00:00"),
        (3725.5, "1:02:06"),
        (-61, "-1:01"),
        (-0.4, "0:00"),
        ("90", "1:30"),
        (" 90.5 ", "1:31"),
        (Decimal("61"), "1:01"),
        (timedelta(minutes=2, microseconds=500000), "2:01"),
        (timedelta(seconds=-5), "-0:05"),
        (360000, "100:00:00"),
    ],
)
def test_duration_format_clock(value: object, expected: str) -> None:
    """m:ss below an hour, h:mm:ss from one, rounded half up."""
    assert duration_format_clock(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        None,
        True,
        "",
        "abc",
        float("nan"),
        float("inf"),
        "Infinity",
        Decimal("NaN"),
        [],
        1e30,
        "1e99999",
    ],
)
def test_duration_format_clock_unknown(value: object) -> None:
    """Values that are no finite number give the unknown text."""
    assert duration_format_clock(value) == ""
    assert duration_format_clock(value, unknown="–") == "–"
