# =============================================================================
# Test: duration_format_compact
# =============================================================================

"""
Tests for rite.temporal.duration.duration_format_compact.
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
from rite.temporal.duration.duration_format_compact import (
    duration_format_compact,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        (3661, "1h 1m 1s"),
        (90000, "1d 1h"),
        (45.5, "45.5s"),
        (0, "0.0s"),
        (59.94, "59.9s"),
        (59.95, "1m"),
        (3600, "1h"),
        (86400 + 59, "1d 59s"),
        (-5, "0.0s"),
        (timedelta(minutes=2), "2m"),
    ],
)
def test_duration_format_compact(value: object, expected: str) -> None:
    """Letters per unit, zero parts left out, one decimal below a minute."""
    assert duration_format_compact(value) == expected  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "value, expected",
    [
        (5 * 86400 + 3 * 3600 + 42 * 60 + 59, "5d 3h 42m"),
        (30, "0m"),
        (0, "0m"),
        (-100, "0m"),
        (3600, "1h"),
        (86400, "1d"),
    ],
)
def test_duration_format_compact_without_seconds(
    value: float, expected: str
) -> None:
    """Uptime style: seconds floored away, "0m" under a minute."""
    assert duration_format_compact(value, show_seconds=False) == expected


@pytest.mark.parametrize("value", [float("nan"), float("inf")])
def test_duration_format_compact_non_finite(value: float) -> None:
    """NaN and infinities raise."""
    with pytest.raises(ValueError):
        duration_format_compact(value)
