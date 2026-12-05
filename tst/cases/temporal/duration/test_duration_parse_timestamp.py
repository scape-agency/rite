# =============================================================================
# Test: duration_parse_timestamp
# =============================================================================

"""
Tests for rite.temporal.duration.duration_parse_timestamp.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_parse_timestamp import (
    duration_parse_timestamp,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("00:00.000", 0.0),
        ("01:02.500", 62.5),
        ("1:2", 62.0),
        ("01:02,5", 62.5),
        ("01:02.05", 62.05),
        ("1:00:00,250", 3600.25),
        ("100:00:00.000", 360000.0),
        ("  00:01:02.003\n", 62.003),
    ],
)
def test_duration_parse_timestamp(value: str, expected: float) -> None:
    """WebVTT and SubRip timestamps read as seconds."""
    assert duration_parse_timestamp(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value",
    [
        "00:60.000",
        "60:00.000",
        "1:60:00",
        "00:00.0000",
        "00:00:00:00",
        "12",
        "a:b",
        "١:00",
        "-01:00",
        "",
        None,
        62.5,
    ],
)
def test_duration_parse_timestamp_refuses(value: object) -> None:
    """Out-of-range fields and other text give None."""
    assert duration_parse_timestamp(value) is None
