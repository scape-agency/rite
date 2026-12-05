# =============================================================================
# Docstring
# =============================================================================

"""
Vector Normalize
================

Scale a vector to length 1.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import math

# =============================================================================
# Functions
# =============================================================================


def vector_normalize(values: Iterable[float]) -> list[float]:
    """
    Return ``values`` scaled to Euclidean length 1.

    The length is ``math.hypot`` of the values, which neither
    overflows for very large nor underflows for very small
    components. A zero vector (and an empty one) stays as it is, as
    zeros, since it has no direction. For embeddings before cosine
    similarity or dot products.

    Args:
        values: The components.

    Returns:
        The unit vector, as floats.

    Raises:
        ValueError: When a component is NaN or infinite.

    Examples:
        >>> vector_normalize([3, 4])
        [0.6, 0.8]
        >>> vector_normalize([0, 0])
        [0.0, 0.0]
    """
    vector = [float(value) for value in values]
    norm = math.hypot(*vector)
    if not math.isfinite(norm):
        raise ValueError("a vector component is NaN or infinite")
    if norm == 0.0:
        return [0.0] * len(vector)
    return [value / norm for value in vector]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["vector_normalize"]
