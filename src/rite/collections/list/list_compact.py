# =============================================================================
# Docstring
# =============================================================================

"""
List Compact
============

Drop None items from an iterable.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from typing import TypeVar

# =============================================================================
# Type Variables
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def list_compact(items: Iterable[T | None]) -> list[T]:
    """
    Return the items that are not None, in order.

    Falsy values such as ``0``, ``""`` and ``False`` are kept.

    Args:
        items: Iterable that may contain None.

    Returns:
        New list without None.

    Example:
        >>> list_compact([1, None, 0, "", None, 2])
        [1, 0, '', 2]
    """
    return [item for item in items if item is not None]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["list_compact"]
