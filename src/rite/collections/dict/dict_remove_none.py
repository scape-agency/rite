# =============================================================================
# Docstring
# =============================================================================

"""
Dict Remove None
================

Filter None values from a mapping.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Mapping
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def dict_remove_none(d: Mapping[Any, Any]) -> dict[Any, Any]:
    """
    Return a new dict omitting all keys with None values.

    Only top-level values are checked; falsy values such as ``0``,
    ``""`` and ``[]`` are kept.

    Args:
        d: Mapping to filter.

    Returns:
        New dictionary with None values removed.

    Example:
        >>> dict_remove_none({"a": 1, "b": None, "c": 0})
        {'a': 1, 'c': 0}
    """
    return {k: v for k, v in d.items() if v is not None}


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "dict_remove_none",
]
