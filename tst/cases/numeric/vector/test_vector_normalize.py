# =============================================================================
# Test: vector_normalize
# =============================================================================

"""
Tests for rite.numeric.vector.vector_normalize.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.vector.vector_normalize import vector_normalize

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 4], [0.6, 0.8]),
        ((0, -2, 0), [0.0, -1.0, 0.0]),
        ([0, 0, 0], [0.0, 0.0, 0.0]),
        ([], []),
        ([1e308, 1e308], [math.sqrt(0.5), math.sqrt(0.5)]),
        ([1e-320, 0], [1.0, 0.0]),
    ],
)
def test_vector_normalize(values: list[float], expected: list[float]) -> None:
    """Unit length; zeros stay zeros; no overflow or underflow."""
    assert vector_normalize(values) == pytest.approx(expected)


@pytest.mark.parametrize("bad", [math.nan, math.inf, -math.inf])
def test_vector_normalize_refuses_non_finite(bad: float) -> None:
    """NaN and infinities raise ValueError."""
    with pytest.raises(ValueError, match="NaN or infinite"):
        vector_normalize([1.0, bad])
