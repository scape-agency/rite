# =============================================================================
# Docstring
# =============================================================================

"""
Set Intersection
================

Intersection of several sets.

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


def set_intersection(*sets: AbstractSet[T]) -> set[T]:
    """
    Return intersection of multiple sets.

    Args:
        *sets: Variable number of sets to intersect.

    Returns:
        New set containing only common elements.

    Examples:
        >>> set_intersection({1, 2, 3}, {2, 3, 4}, {2, 3, 5})
        {2, 3}
        >>> set_intersection({1, 2}, {3, 4})
        set()
    """
    if not sets:
        return set()

    result = set(sets[0])
    for s in sets[1:]:
        result &= s
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["set_intersection"]
