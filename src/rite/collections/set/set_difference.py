# =============================================================================
# Docstring
# =============================================================================

"""
Set Difference
==============

Difference of one set minus others.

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


def set_difference(first: AbstractSet[T], *others: AbstractSet[T]) -> set[T]:
    """
    Return difference of first set minus all others.

    Args:
        first: Base set to subtract from.
        *others: Sets to subtract.

    Returns:
        New set with elements in first but not in others.

    Examples:
        >>> set_difference({1, 2, 3}, {2}, {3})
        {1}
        >>> set_difference({1, 2, 3, 4}, {2, 3})
        {1, 4}
    """
    result = set(first)
    for s in others:
        result -= s
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["set_difference"]
