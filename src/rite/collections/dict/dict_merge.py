# =============================================================================
# Docstring
# =============================================================================

"""
Dict Merge
==========

Merge multiple dictionaries with various strategies.

Functions
---------
- dict_merge: Merge dictionaries with configurable behavior.

Examples
--------
>>> from rite.collections.dict import dict_merge
>>> dict_merge({"a": 1, "b": 2}, {"b": 3, "c": 4})
{'a': 1, 'b': 3, 'c': 4}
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


def dict_merge(
    *dicts: Mapping[Any, Any],
    deep: bool = False,
) -> dict[Any, Any]:
    """
    Merge multiple mappings into a new dict.

    Later mappings override earlier ones for duplicate keys. With
    ``deep=True``, values that are mappings on both sides are merged
    recursively (into new dicts, so no input is changed); any other value
    replaces the earlier one. Values are not copied otherwise.

    Args:
        *dicts: Mappings to merge, lowest priority first.
        deep: If True, recursively merge nested mappings.

    Returns:
        New merged dictionary.

    Examples:
        >>> dict_merge({"a": 1, "b": 2}, {"b": 3, "c": 4})
        {'a': 1, 'b': 3, 'c': 4}
        >>> dict_merge({"a": 1}, {"b": 2}, {"c": 3})
        {'a': 1, 'b': 2, 'c': 3}
        >>> d1 = {"a": {"x": 1}}
        >>> d2 = {"a": {"y": 2}}
        >>> dict_merge(d1, d2, deep=True)
        {'a': {'x': 1, 'y': 2}}
    """
    result: dict[Any, Any] = {}
    for d in dicts:
        if not deep:
            result.update(d)
            continue
        for key, value in d.items():
            existing = result.get(key)
            if isinstance(existing, Mapping) and isinstance(value, Mapping):
                result[key] = dict_merge(existing, value, deep=True)
            else:
                result[key] = value
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_merge"]
