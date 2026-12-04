# =============================================================================
# Test: duration_format_minutes
# =============================================================================

"""
Tests for rite.temporal.duration.duration_format_minutes.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_format_minutes import (
    duration_format_minutes,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        (95, "1 h 35 min"),
        (120, "2 h"),
        (45, "45 min"),
        (1, "1 min"),
        (95.9, "1 h 35 min"),
        (-65, "-1 h 5 min"),
        (-60, "-1 h"),
        (-5, "-5 min"),
        (0, ""),
        (0.5, ""),
        (None, ""),
    ],
)
def test_duration_format_minutes(value: float | None, expected: str) -> None:
    """Hours and minutes; nothing for zero and None by default."""
    assert duration_format_minutes(value) == expected


def test_duration_format_minutes_zero_text() -> None:
    """zero sets the text for zero and None."""
    assert duration_format_minutes(0, zero="0 min") == "0 min"
    assert duration_format_minutes(None, zero="-") == "-"


@pytest.mark.parametrize(
    "value, error",
    [
        (True, TypeError),
        (float("nan"), ValueError),
        (float("inf"), ValueError),
    ],
)
def test_duration_format_minutes_bad(value: object, error: type) -> None:
    """Booleans and non-finite numbers raise."""
    with pytest.raises(error):
        duration_format_minutes(value)  # type: ignore[arg-type]
