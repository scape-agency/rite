# =============================================================================
# Docstring
# =============================================================================

"""
Set Union
=========

Union of several sets.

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


def set_union(*sets: AbstractSet[T]) -> set[T]:
    """
    Return union of multiple sets.

    Args:
        *sets: Variable number of sets to unite.

    Returns:
        New set containing all unique elements.

    Examples:
        >>> set_union({1, 2}, {2, 3}, {3, 4})
        {1, 2, 3, 4}
        >>> set_union({1}, {2}, {3})
        {1, 2, 3}
    """
    result: set[T] = set()
    for s in sets:
        result |= s
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["set_union"]
