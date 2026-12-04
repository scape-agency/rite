# =============================================================================
# Test: statistics_weighted_mean
# =============================================================================

"""
Tests for rite.numeric.statistics.statistics_weighted_mean.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.statistics.statistics_weighted_mean import (
    statistics_weighted_mean,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "values, weights, expected",
    [
        ([10, 20], [1, 3], 17.5),
        ([1, 3], [3, 1], 1.5),
        ([5], [2], 5.0),
        ([10, 20], [0, 0], 15.0),
        ([10, 20], [1, -1], 15.0),
        ([1.5, 2.5], [0.5, 0.5], 2.0),
    ],
)
def test_statistics_weighted_mean(
    values: list[float], weights: list[float], expected: float
) -> None:
    """Weighted mean; zero or negative total weight gives the plain mean."""
    assert statistics_weighted_mean(values, weights) == pytest.approx(expected)


def test_statistics_weighted_mean_iterables() -> None:
    """Generators are accepted."""
    values = (v for v in (1, 2))
    weights = (w for w in (1, 1))
    assert statistics_weighted_mean(values, weights) == 1.5


def test_statistics_weighted_mean_empty() -> None:
    """Empty input raises unless a default is given."""
    with pytest.raises(ValueError):
        statistics_weighted_mean([], [])
    assert statistics_weighted_mean([], [], 0.0) == 0.0
    assert statistics_weighted_mean([], [], default=None) is None


def test_statistics_weighted_mean_length_mismatch() -> None:
    """Values and weights must pair up."""
    with pytest.raises(ValueError):
        statistics_weighted_mean([1, 2], [1])
