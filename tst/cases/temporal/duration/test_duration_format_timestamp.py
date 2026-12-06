# =============================================================================
# Test: duration_format_timestamp
# =============================================================================

"""
Tests for rite.temporal.duration.duration_format_timestamp.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from fractions import Fraction

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_format_timestamp import (
    duration_format_timestamp,
)
from rite.temporal.duration.duration_parse_timestamp import (
    duration_parse_timestamp,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("seconds", "separator", "expected"),
    [
        (0, ".", "00:00:00.000"),
        (62.5, ".", "00:01:02.500"),
        (3725.25, ",", "01:02:05,250"),
        (59.9996, ".", "00:01:00.000"),
        (0.0005, ".", "00:00:00.000"),
        (0.0015, ".", "00:00:00.002"),
        (59.6, "", "00:01:00"),
        (59.5, "", "00:01:00"),
        (58.5, "", "00:00:58"),
        (360000, ".", "100:00:00.000"),
        (Decimal("1.0005"), ".", "00:00:01.000"),
        (Fraction(1, 3), ".", "00:00:00.333"),
        (1e15, ",", "277777777777:46:40,000"),
    ],
)
def test_duration_format_timestamp(
    seconds: object, separator: str, expected: str
) -> None:
    """hh:mm:ss with milliseconds rounded half to even."""
    assert duration_format_timestamp(seconds, separator=separator) == expected


@pytest.mark.parametrize("seconds", [0.0, 1.25, 61.999, 3600.5])
def test_duration_format_timestamp_round_trips(seconds: float) -> None:
    """duration_parse_timestamp reads it back."""
    text = duration_format_timestamp(seconds)
    assert duration_parse_timestamp(text) == pytest.approx(seconds)


@pytest.mark.parametrize(
    ("seconds", "separator", "match"),
    [
        (-0.001, ".", "finite and >= 0"),
        (float("nan"), ".", "finite"),
        (float("inf"), ".", "finite"),
        (Decimal("NaN"), ".", "finite"),
        (Decimal("-1"), ".", ">= 0"),
        (1.0, ":", "separator"),
    ],
)
def test_duration_format_timestamp_refuses(
    seconds: object, separator: str, match: str
) -> None:
    """Negative and non-finite times, and other separators, raise."""
    with pytest.raises(ValueError, match=match):
        duration_format_timestamp(seconds, separator=separator)


@pytest.mark.parametrize("seconds", [True, "1.5", None])
def test_duration_format_timestamp_refuses_types(seconds: object) -> None:
    """Booleans, strings and None raise TypeError."""
    with pytest.raises(TypeError, match="number"):
        duration_format_timestamp(seconds)
