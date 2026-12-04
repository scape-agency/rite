# =============================================================================
# Docstring
# =============================================================================

"""
List Interleave
===============

Interleave multiple lists together.

Functions
---------
- list_interleave: Combine lists by alternating elements.

Examples
--------
>>> from rite.collections.list import list_interleave
>>> list_interleave([1, 2, 3], ['a', 'b', 'c'])
[1, 'a', 2, 'b', 3, 'c']
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def list_interleave(*lists: Iterable[Any]) -> list[Any]:
    """
    Interleave multiple lists by alternating elements.

    Takes one item from each input in turn; once an input runs out, the
    others continue (round robin), so no item is lost.

    Args:
        *lists: Variable number of lists to interleave.

    Returns:
        New list with elements from all lists interleaved.

    Examples:
        >>> list_interleave([1, 2, 3], ['a', 'b', 'c'])
        [1, 'a', 2, 'b', 3, 'c']
        >>> list_interleave([1, 2], [10, 20], [100, 200])
        [1, 10, 100, 2, 20, 200]
        >>> list_interleave([1, 2, 3], ['a'])
        [1, 'a', 2, 3]
        >>> list_interleave([])
        []
    """
    iterators = [iter(items) for items in lists]
    result: list[Any] = []
    while iterators:
        alive = []
        for iterator in iterators:
            for item in iterator:
                result.append(item)
                alive.append(iterator)
                break
        iterators = alive
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["list_interleave"]
