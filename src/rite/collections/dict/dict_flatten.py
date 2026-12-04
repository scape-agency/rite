# =============================================================================
# Docstring
# =============================================================================

"""
Dict Flatten
============

Flatten nested mappings into one level with compound keys.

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


def dict_flatten(
    d: Mapping[Any, Any],
    *,
    separator: str = ".",
    parent_key: str = "",
) -> dict[str, Any]:
    """
    Flatten nested mappings into one dict with compound keys.

    Keys are joined with ``separator`` (non-string keys via ``str``).
    Lists and other values are kept as leaves. An empty nested mapping
    has no leaves, so it disappears (``dict_unflatten`` cannot restore
    it).

    Args:
        d: Mapping to flatten.
        separator: Joins the key path (default ".").
        parent_key: Prefix for every key (used by the recursion).

    Returns:
        New flat dictionary.

    Example:
        >>> dict_flatten({"a": {"b": 1, "c": {"d": 2}}, "e": [3]})
        {'a.b': 1, 'a.c.d': 2, 'e': [3]}
        >>> dict_flatten({"a": {"b": 1}}, separator="__")
        {'a__b': 1}
    """
    flat: dict[str, Any] = {}
    for key, value in d.items():
        compound = f"{parent_key}{separator}{key}" if parent_key else str(key)
        if isinstance(value, Mapping):
            flat.update(
                dict_flatten(value, separator=separator, parent_key=compound)
            )
        else:
            flat[compound] = value
    return flat


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_flatten"]
