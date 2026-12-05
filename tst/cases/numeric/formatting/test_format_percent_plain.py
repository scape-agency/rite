# =============================================================================
# Test: format_percent_plain
# =============================================================================

"""
Tests for rite.numeric.formatting.format_percent_plain.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.formatting.format_percent_plain import format_percent_plain

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0.125, "12.5%"),
        (0, "0%"),
        (1, "100%"),
        (0.5, "50%"),
        (1 / 3, "33.333%"),
        (0.123456, "12.346%"),
        ("0.25", "25%"),
        (Decimal("0.0001"), "0.01%"),
        (0.0000001, "0%"),
        (1.5, "100%"),
        (-0.2, "0%"),
        (float("inf"), "100%"),
        (float("-inf"), "0%"),
        (float("nan"), "100%"),
        ("nan", "100%"),
        ("NaN", "100%"),
        (None, "0%"),
        ("junk", "0%"),
        (10**400, "0%"),
        (True, "100%"),
    ],
)
def test_percent_plain(value: Any, expected: str) -> None:
    """Clamped, three decimals at most, dot separator, no zeros."""
    assert format_percent_plain(value) == expected


def test_options() -> None:
    """Places, clamping and the unknown text can be given."""
    assert format_percent_plain(0.12345, 1) == "12.3%"
    assert format_percent_plain(0.5, 0) == "50%"
    assert format_percent_plain(1, 0) == "100%"
    assert format_percent_plain(1.5, clamp=False) == "150%"
    assert format_percent_plain(-0.25, clamp=False) == "-25%"
    assert format_percent_plain(-0.0000001, clamp=False) == "0%"
    assert format_percent_plain(float("inf"), clamp=False) == "0%"
    assert format_percent_plain(float("nan"), clamp=False) == "0%"
    assert format_percent_plain("nan", clamp=False, unknown="?") == "?"
    assert format_percent_plain(None, unknown="") == ""
    with pytest.raises(ValueError):
        format_percent_plain(0.5, -1)
