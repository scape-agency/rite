# =============================================================================
# Test: svg_length_px
# =============================================================================

"""
Tests for rite.markup.svg.svg_length_px.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.svg.svg_length_px import svg_length_px

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("10", 10.0),
        (" 10px ", 10.0),
        ("10 PX", 10.0),
        ("1.5e1", 15.0),
        ("2.", 2.0),
        (".5", 0.5),
        ("72pt", 96.0),
        ("1pc", 16.0),
        ("25.4mm", 96.0),
        ("2.54cm", 96.0),
        ("1in", 96.0),
        ("101.6q", 96.0),
    ],
)
def test_svg_length_px(value: str, expected: float) -> None:
    """Absolute units convert at 96 px per inch."""
    assert svg_length_px(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value",
    [
        "50%",
        "2em",
        "0",
        "0px",
        "-5",
        "+5",
        "1e999",
        "nan",
        "inf",
        "",
        "px",
        ".",
        None,
        12,
        "1 2",
    ],
)
def test_svg_length_px_refuses(value: object) -> None:
    """Relative, signed, zero, non-finite and junk values give None."""
    assert svg_length_px(value) is None
