# =============================================================================
# Docstring
# =============================================================================

"""
Dict Deep Set
=============

Set nested dictionary values, creating intermediate dicts as needed.

Functions
---------
- dict_deep_set: Set value at nested key path.

Examples
--------
>>> from rite.collections.dict import dict_deep_set
>>> d = {}
>>> dict_deep_set(d, ["user", "profile", "name"], "John")
>>> d
{'user': {'profile': {'name': 'John'}}}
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


def dict_deep_set(
    d: dict[Any, Any],
    keys: Iterable[Any] | str,
    value: Any,
    *,
    sep: str = ".",
) -> None:
    """
    Set nested dictionary value, creating intermediate dicts.

    Modifies dictionary in-place. An intermediate value that is not a
    dict is replaced by a new dict.

    Args:
        d: Dictionary to modify.
        keys: Key path where the value should be set, or one string
            split on ``sep``.
        value: Value to set at the key path.
        sep: Separator for a string path (default ".").

    Raises:
        ValueError: If the key path is empty.

    Examples:
        >>> d = {}
        >>> dict_deep_set(d, ["user", "profile", "name"], "John")
        >>> d
        {'user': {'profile': {'name': 'John'}}}
        >>> dict_deep_set(d, "user.age", 30)
        >>> d['user']['age']
        30
    """
    path = keys.split(sep) if isinstance(keys, str) else list(keys)
    if not path:
        raise ValueError("Key path must not be empty")
    current: dict[Any, Any] = d
    for key in path[:-1]:
        if not isinstance(current.get(key), dict):
            current[key] = {}
        current = current[key]
    current[path[-1]] = value


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_deep_set"]
