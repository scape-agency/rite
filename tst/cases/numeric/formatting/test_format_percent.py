# =============================================================================
# Test: format_percent
# =============================================================================

"""
Tests for rite.numeric.formatting.format_percent.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.formatting.format_percent import format_percent

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, locale, places, expected",
    [
        (0.215, "en", 0, "22%"),
        (0.5, "de", 0, "50 %"),
        (0.5, "fr", 0, "50 %"),
        (-0.215, "tr", 0, "-%22"),
        (0.215, "tr", 0, "%22"),
        (0.12345, "en", 1, "12.3%"),
        (0.12345, "nl", 1, "12,3%"),
        (12.5, "en", 0, "1,250%"),
        (0, "en", 0, "0%"),
    ],
)
def test_format_percent(
    value: float, locale: str, places: int, expected: str
) -> None:
    """Fractions become percentages in the locale pattern."""
    assert format_percent(value, locale, places=places) == expected


def test_format_percent_unknown() -> None:
    """unknown replaces a value that is not a finite number."""
    assert format_percent(None, unknown="-") == "-"
    assert format_percent(float("nan"), unknown="n/a") == "n/a"
    assert format_percent(0, unknown="0") == "0%"


def test_format_percent_raises() -> None:
    """Without unknown, bad values raise; negative places always do."""
    with pytest.raises(ValueError):
        format_percent(float("inf"))
    with pytest.raises(TypeError):
        format_percent(None)
    with pytest.raises(ValueError):
        format_percent(0.5, places=-1, unknown="-")
