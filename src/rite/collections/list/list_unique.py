# =============================================================================
# Docstring
# =============================================================================

"""
List Unique
===========

Remove duplicate elements from a list while preserving order.

Functions
---------
- list_unique: Remove duplicates from a list.

Examples
--------
>>> from rite.collections.list import list_unique
>>> list_unique([1, 2, 2, 3, 3, 3])
[1, 2, 3]
>>> list_unique(['a', 'b', 'a', 'c'])
['a', 'b', 'c']
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Hashable, Iterable
from typing import TypeVar

# =============================================================================
# Type Variables
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def list_unique(
    items: Iterable[T],
    key: Callable[[T], Hashable] | None = None,
) -> list[T]:
    """
    Remove duplicate elements while preserving order.

    The first occurrence of each element (or of each ``key(element)``)
    is kept.

    Args:
        items: Iterable that may contain duplicates. Items (or keys)
            must be hashable.
        key: Optional function giving the value to compare by.

    Returns:
        New list with duplicates removed, order preserved.

    Examples:
        >>> list_unique([1, 2, 2, 3, 3, 3])
        [1, 2, 3]
        >>> list_unique(['a', 'b', 'a', 'c'])
        ['a', 'b', 'c']
        >>> list_unique(["a", "A", "b"], key=str.lower)
        ['a', 'b']
        >>> list_unique([])
        []
    """
    seen: set[Hashable] = set()
    result: list[T] = []
    for item in items:
        marker = item if key is None else key(item)
        if marker not in seen:
            seen.add(marker)
            result.append(item)
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["list_unique"]
