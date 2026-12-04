# =============================================================================
# Test: statistics_mean
# =============================================================================

"""
Tests for rite.numeric.statistics.statistics_mean.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.statistics.statistics_mean import (
    statistics_mean,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_statistics_mean() -> None:
    """Test statistics_mean() function for typical inputs."""
    assert statistics_mean([1, 2, 3, 4, 5]) == 3.0
    assert statistics_mean([10, 20, 30]) == 20.0
    assert statistics_mean([5.5]) == 5.5


def test_statistics_mean_empty_raises() -> None:
    """statistics_mean() should raise on empty list."""
    with pytest.raises(ValueError):
        statistics_mean([])


def test_statistics_mean_default_for_empty() -> None:
    """An empty input gives the default when one is passed."""
    assert statistics_mean([], 0.0) == 0.0
    assert statistics_mean([], default=None) is None
    assert statistics_mean(iter([]), default=-1) == -1


def test_statistics_mean_generator_and_precision() -> None:
    """Generators work, and the sum is exact (math.fsum)."""
    assert statistics_mean(x for x in (1, 2, 3)) == 2.0
    assert statistics_mean([1e16, 1.0, -1e16]) == pytest.approx(1 / 3)


def test_statistics_mean_skip_none() -> None:
    """skip_none leaves None out; all-None counts as empty."""
    assert statistics_mean([1, None, 3], skip_none=True) == 2.0
    assert statistics_mean([None, None], None, skip_none=True) is None
    with pytest.raises(ValueError):
        statistics_mean([None], skip_none=True)
    with pytest.raises(TypeError):
        statistics_mean([1, None])


def test_statistics_mean_nan_propagates() -> None:
    """A NaN value makes the mean NaN."""
    result = statistics_mean([1.0, float("nan")])
    assert result != result
