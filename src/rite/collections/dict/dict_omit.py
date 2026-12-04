# =============================================================================
# Docstring
# =============================================================================

"""
Dict Omit
=========

Drop selected keys from a mapping.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable, Mapping
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def dict_omit(d: Mapping[Any, Any], keys: Iterable[Any]) -> dict[Any, Any]:
    """
    Return a new dict without ``keys``.

    Args:
        d: Mapping to copy.
        keys: Keys to leave out (missing keys are ignored).

    Returns:
        New dictionary.

    Example:
        >>> dict_omit({"a": 1, "b": 2, "c": 3}, ["b", "x"])
        {'a': 1, 'c': 3}
    """
    unwanted = set(keys)
    return {k: v for k, v in d.items() if k not in unwanted}


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_omit"]
