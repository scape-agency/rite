# =============================================================================
# Docstring
# =============================================================================

"""
List First
==========

Return the first (matching) item of an iterable.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
from typing import TypeVar

# =============================================================================
# Type Variables
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def list_first(
    items: Iterable[T],
    predicate: Callable[[T], bool] | None = None,
    default: T | None = None,
) -> T | None:
    """
    Return the first item, or the first one ``predicate`` accepts.

    Stops at the first match, so it is safe on endless iterators that
    contain a match.

    Args:
        items: Iterable to search.
        predicate: Optional test; None accepts any item.
        default: Returned when nothing matches (or ``items`` is empty).

    Returns:
        The first matching item or ``default``.

    Example:
        >>> list_first([1, 2, 3, 4], lambda n: n % 2 == 0)
        2
        >>> list_first([], default="none")
        'none'
    """
    for item in items:
        if predicate is None or predicate(item):
            return item
    return default


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["list_first"]
