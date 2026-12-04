# =============================================================================
# Docstring
# =============================================================================

"""
Dict Deep Get
=============

Safely get nested values through mappings and sequences.

Functions
---------
- dict_deep_get: Get nested value using a key path.

Examples
--------
>>> from rite.collections.dict import dict_deep_get
>>> data = {"user": {"profile": {"name": "John"}}}
>>> dict_deep_get(data, ["user", "profile", "name"])
'John'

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


def dict_deep_get(
    d: Any,
    keys: Iterable[Any] | str,
    default: Any = None,
    *,
    sep: str = ".",
    none_is_missing: bool = False,
) -> Any:
    """
    Get a nested value using a key path.

    Each step indexes a ``Mapping`` by key, or a ``list`` / ``tuple`` by
    integer index (negative indexes count from the end). Strings are
    never indexed. A missing key, an out-of-range index or a step into
    any other value returns ``default``.

    Args:
        d: Mapping (or list / tuple) to traverse.
        keys: Path of keys and indexes, outermost first, or one string
            split on ``sep``.
        default: Value to return if the path does not exist.
        sep: Separator for a string path (default ".").
        none_is_missing: When True, a ``None`` met on the way (or at the
            end) also returns ``default``.

    Returns:
        Value at the key path or default.

    Examples:
        >>> data = {"user": {"profile": {"name": "John"}}}
        >>> dict_deep_get(data, ["user", "profile", "name"])
        'John'
        >>> dict_deep_get(data, "user.profile.name")
        'John'
        >>> dict_deep_get(data, ["user", "missing"], "N/A")
        'N/A'
        >>> dict_deep_get({"items": [{"id": 7}]}, ["items", -1, "id"])
        7
        >>> dict_deep_get({"a": None}, ["a"], 0, none_is_missing=True)
        0
        >>> dict_deep_get({}, ["a", "b"]) is None
        True
    """
    path = keys.split(sep) if isinstance(keys, str) else keys
    current: Any = d
    for key in path:
        if isinstance(current, Mapping):
            if key not in current:
                return default
            current = current[key]
        elif (
            isinstance(current, (list, tuple))
            and isinstance(key, int)
            and not isinstance(key, bool)
            and -len(current) <= key < len(current)
        ):
            current = current[key]
        else:
            return default
        if current is None and none_is_missing:
            return default
    return current


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_deep_get"]
