# =============================================================================
# Docstring
# =============================================================================

"""
Set Symmetric Difference
========================

Elements in either of two sets but not both.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Set as AbstractSet
from typing import TypeVar

# =============================================================================
# Type Variables
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def set_symmetric_difference(
    first: AbstractSet[T], second: AbstractSet[T]
) -> set[T]:
    """
    Return symmetric difference (elements in either but not both).

    Args:
        first: First set.
        second: Second set.

    Returns:
        New set with elements in first or second but not both.

    Examples:
        >>> set_symmetric_difference({1, 2, 3}, {2, 3, 4})
        {1, 4}
        >>> set_symmetric_difference({1, 2}, {3, 4})
        {1, 2, 3, 4}
    """
    return set(first).symmetric_difference(second)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["set_symmetric_difference"]
