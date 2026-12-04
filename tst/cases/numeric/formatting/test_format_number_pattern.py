# =============================================================================
# Test: format_number_pattern
# =============================================================================

"""
Tests for rite.numeric.formatting.format_number_pattern.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.formatting.format_number_pattern import (
    format_number_pattern,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "pattern, number, symbol, expected",
    [
        ("¤#", "1,450.00", "€", "€1,450.00"),
        ("¤#", "-1,450.00", "€", "-€1,450.00"),
        ("¤#", "1,450.00", "CHF", "CHF 1,450.00"),
        ("¤ #", "1.450,00", "€", "€ 1.450,00"),
        ("# ¤", "-1.450,00", "€", "-1.450,00 €"),
        ("#%", "22", "", "22%"),
        ("%#", "-22", "", "-%22"),
        ("# %", "22", "", "22 %"),
    ],
)
def test_format_number_pattern(
    pattern: str, number: str, symbol: str, expected: str
) -> None:
    """Patterns are filled, spaces made unbreakable, signs put in front."""
    assert format_number_pattern(pattern, number, symbol) == expected
