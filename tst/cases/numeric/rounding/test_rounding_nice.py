# =============================================================================
# Test: rounding_nice
# =============================================================================

"""
Tests for rite.numeric.rounding.rounding_nice.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.rounding.rounding_nice import rounding_nice

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "up", "down"),
    [
        (87, 100.0, 50.0),
        (0.3, 0.5, 0.25),
        (1, 1.0, 1.0),
        (3, 5.0, 2.5),
        (2.4e-7, 2.5e-7, 2e-7),
        (1000, 1000.0, 1000.0),
        # log10 rounds up to 3.0 here: the exponent is corrected down.
        (999.9999999999999, 1000.0, 500.0),
        # log10 rounds down below the power here: corrected up.
        (1e-320, 1e-320, 1e-320),
        (9e307, 1e308, 5e307),
    ],
)
def test_rounding_nice(value: float, up: float, down: float) -> None:
    """Nice numbers at or above, and at or below."""
    assert rounding_nice(value) == up
    assert rounding_nice(value, down=True) == down


def test_rounding_nice_steps() -> None:
    """Custom mantissas, as a scale bar uses."""
    assert rounding_nice(870, steps=(1, 2, 5), down=True) == 500.0
    assert rounding_nice(3, steps=(1, 2, 5)) == 5.0
    assert rounding_nice(6, steps=(1, 2, 5)) == 10.0


def test_rounding_nice_overflow() -> None:
    """No nice number above the largest powers of ten fits a float."""
    with pytest.raises(OverflowError, match="fits a float"):
        rounding_nice(1.7e308)
    assert rounding_nice(1.7e308, down=True) == 1e308


@pytest.mark.parametrize(
    ("value", "match"),
    [
        (0, "positive"),
        (-1, "positive"),
        (float("nan"), "finite"),
        (float("inf"), "finite"),
    ],
)
def test_rounding_nice_refuses(value: float, match: str) -> None:
    """Zero, negatives, NaN and infinities raise ValueError."""
    with pytest.raises(ValueError, match=match):
        rounding_nice(value)


@pytest.mark.parametrize(
    "steps", [(), (2, 5), (1, 5, 2), (1, 2, 10), (1, 1, 2)]
)
def test_rounding_nice_refuses_steps(steps: tuple[float, ...]) -> None:
    """Steps must ascend from 1 to below 10."""
    with pytest.raises(ValueError, match="steps"):
        rounding_nice(5, steps=steps)
