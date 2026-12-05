# =============================================================================
# Test: math_solve_linear
# =============================================================================

"""
Tests for rite.numeric.math.math_solve_linear.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.math.math_solve_linear import math_solve_linear

# =============================================================================
# Test Functions
# =============================================================================


def test_math_solve_linear() -> None:
    """A 3x3 system solves; pivoting handles a zero first pivot."""
    matrix = [[0, 2, 1], [1, 1, 1], [2, 1, 3]]
    rhs = [7, 6, 13]
    result = math_solve_linear(matrix, rhs)
    assert result == pytest.approx([1.0, 2.0, 3.0])


def test_math_solve_linear_scale_independent() -> None:
    """A well-posed system in tiny units is not called singular."""
    tiny = 1e-6
    result = math_solve_linear([[2 * tiny, 0], [0, 4 * tiny]], [tiny, tiny])
    assert result == pytest.approx([0.5, 0.25])


@pytest.mark.parametrize(
    ("matrix", "rhs"),
    [
        ([[1, 2], [2, 4]], [1, 2]),
        ([[0, 0], [0, 0]], [0, 0]),
        ([[1, 1], [1, 1 + 1e-15]], [1, 1]),
    ],
)
def test_math_solve_linear_singular(
    matrix: list[list[float]], rhs: list[float]
) -> None:
    """Singular (or numerically singular) systems give None."""
    assert math_solve_linear(matrix, rhs) is None


def test_math_solve_linear_empty() -> None:
    """An empty system has the empty solution."""
    assert math_solve_linear([], []) == []


@pytest.mark.parametrize(
    ("matrix", "rhs"),
    [([[1, 2]], [1]), ([[1, 0], [0, 1]], [1]), ([[1], [0, 1]], [1, 2])],
)
def test_math_solve_linear_shape(
    matrix: list[list[float]], rhs: list[float]
) -> None:
    """A matrix that is not square or does not fit rhs raises."""
    with pytest.raises(ValueError, match="square"):
        math_solve_linear(matrix, rhs)
