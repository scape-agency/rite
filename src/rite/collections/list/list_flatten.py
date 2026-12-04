# =============================================================================
# Docstring
# =============================================================================

"""
List Flatten
============

Flatten nested lists into a single-level list.

Functions
---------
- list_flatten: Flatten nested lists recursively.

Examples
--------
>>> from rite.collections.list import list_flatten
>>> list_flatten([[1, 2], [3, 4], [5]])
[1, 2, 3, 4, 5]
>>> list_flatten([[1, [2, 3]], [4, 5]])
[1, 2, 3, 4, 5]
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


def list_flatten(items: Iterable[Any], depth: int | None = None) -> list[Any]:
    """
    Flatten nested lists and tuples.

    Only ``list`` and ``tuple`` items are expanded; strings, bytes, sets,
    dicts and other iterables stay as single items.

    Args:
        items: Iterable that may contain nested lists or tuples.
        depth: Maximum depth to flatten. None for full recursion; 0 keeps
            the items as they are.

    Returns:
        Flattened list.

    Raises:
        ValueError: If ``depth`` is negative.

    Examples:
        >>> list_flatten([[1, 2], [3, 4], [5]])
        [1, 2, 3, 4, 5]
        >>> list_flatten([[1, [2, 3]], (4, 5)])
        [1, 2, 3, 4, 5]
        >>> list_flatten([[1, [2, [3]]], [4]], depth=1)
        [1, [2, [3]], 4]
        >>> list_flatten([])
        []
    """
    if depth is not None and depth < 0:
        raise ValueError("depth must not be negative")
    result: list[Any] = []

    def _flatten(sequence: Iterable[Any], level: int) -> None:
        """Append the items of ``sequence``, expanding up to ``depth``."""
        for item in sequence:
            if isinstance(item, (list, tuple)) and (
                depth is None or level < depth
            ):
                _flatten(item, level + 1)
            else:
                result.append(item)

    _flatten(items, 0)
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["list_flatten"]
