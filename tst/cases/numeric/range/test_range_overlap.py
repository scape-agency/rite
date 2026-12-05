# =============================================================================
# Test: range_overlap
# =============================================================================

"""
Tests for rite.numeric.range.range_overlap.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.range.range_overlap import range_overlap

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        ((0, 10), (5, 20), 5),
        ((5, 20), (0, 10), 5),
        ((0, 10), (2, 3), 1),
        ((0, 1), (1, 2), 0),
        ((0, 1), (2, 3), 0),
        ((10, 0), (5, 20), 5),
        ((0.5, 1.5), (1.0, 3.0), 0.5),
    ],
)
def test_range_overlap(
    a: tuple[float, float], b: tuple[float, float], expected: float
) -> None:
    """The intersection length, never negative."""
    assert range_overlap(a, b) == pytest.approx(expected)
