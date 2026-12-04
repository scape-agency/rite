# =============================================================================
# Test: statistics_percentile
# =============================================================================

"""
Tests for rite.numeric.statistics.statistics_percentile.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.statistics.statistics_percentile import (
    statistics_percentile,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "values, pct, expected",
    [
        ([1, 2, 3, 4, 5], 0, 1.0),
        ([1, 2, 3, 4, 5], 100, 5.0),
        ([1, 2, 3, 4, 5], 50, 3.0),
        ([1, 2, 3, 4], 50, 2.5),
        ([1, 2, 3, 4, 5], 90, 4.6),
        ([5, 1, 4, 2, 3], 25, 2.0),
        ([7], 99, 7.0),
        ([2, 2, 2], 33, 2.0),
        ([10, 20], 75, 17.5),
    ],
)
def test_statistics_percentile(
    values: list[float], pct: float, expected: float
) -> None:
    """Linear interpolation between closest ranks."""
    result = statistics_percentile(values, pct)
    assert result == pytest.approx(expected)
    assert isinstance(result, float)


def test_statistics_percentile_empty() -> None:
    """Empty input raises unless a default is given."""
    with pytest.raises(ValueError):
        statistics_percentile([], 50)
    assert statistics_percentile([], 50, None) is None
    assert statistics_percentile(iter([]), 50, default=0) == 0


@pytest.mark.parametrize("pct", [-1, 100.5, float("nan"), float("inf")])
def test_statistics_percentile_bad_pct(pct: float) -> None:
    """pct outside 0..100 (or NaN) raises, even for empty input."""
    with pytest.raises(ValueError):
        statistics_percentile([1, 2], pct)
    with pytest.raises(ValueError):
        statistics_percentile([], pct, None)


def test_statistics_percentile_nan_value() -> None:
    """A NaN value gives NaN."""
    result = statistics_percentile([1.0, float("nan")], 50)
    assert result != result
