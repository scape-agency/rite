# =============================================================================
# Docstring
# =============================================================================

"""
Dict Unflatten
==============

Rebuild nested dicts from compound keys.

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


def dict_unflatten(
    d: Mapping[str, Any],
    *,
    separator: str = ".",
) -> dict[str, Any]:
    """
    Rebuild nested dicts from keys joined with ``separator``.

    The inverse of ``dict_flatten`` for string keys.

    Args:
        d: Flat mapping with compound string keys.
        separator: Splits each key into its path (default ".").

    Returns:
        New nested dictionary.

    Raises:
        ValueError: If two keys claim the same place, e.g.
            ``{"a": 1, "a.b": 2}`` (values are never merged into or
            replaced, so the input is not changed), or if ``separator``
            is empty.

    Example:
        >>> dict_unflatten({"a.b": 1, "a.c.d": 2, "e": 3})
        {'a': {'b': 1, 'c': {'d': 2}}, 'e': 3}
    """
    if not separator:
        raise ValueError("separator must not be empty")
    nested: dict[str, Any] = {}
    made: set[int] = {id(nested)}
    for compound, value in d.items():
        segments = compound.split(separator)
        cursor = nested
        for segment in segments[:-1]:
            if segment not in cursor:
                cursor[segment] = {}
                made.add(id(cursor[segment]))
            child = cursor[segment]
            if id(child) not in made:
                raise ValueError(
                    f"key conflict at {segment!r} in {compound!r}"
                )
            cursor = child
        leaf = segments[-1]
        if leaf in cursor:
            raise ValueError(f"key conflict at {leaf!r} in {compound!r}")
        cursor[leaf] = value
    return nested


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_unflatten"]
