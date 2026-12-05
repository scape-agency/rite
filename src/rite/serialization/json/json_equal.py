# =============================================================================
# Docstring
# =============================================================================

"""
JSON Equal
==========

Compare JSON values as JSON does: ``true`` is not ``1``.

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
# Constants
# =============================================================================

_ARRAYS = (list, tuple)

# =============================================================================
# Functions
# =============================================================================


def json_equal(left: Any, right: Any) -> bool:
    """
    Return whether two JSON values are equal.

    Python's ``==`` says ``True == 1`` and ``False == 0.0``, also deep
    inside lists and dicts; in JSON (and JSON Schema's ``enum`` and
    ``const``) a boolean is never a number. Booleans therefore only
    equal booleans, at any depth. Arrays (lists and tuples alike) are
    equal item by item, objects (mappings) key by key; numbers
    compare by value (``1 == 1.0``) and everything else with ``==``.

    Args:
        left: A JSON value.
        right: Another JSON value.

    Returns:
        Whether they are the same JSON value.

    Examples:
        >>> json_equal({"a": [1, 2]}, {"a": [1, 2.0]})
        True
        >>> json_equal([1], [True])
        False
        >>> [1] == [True]
        True
    """
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right) and left == right
    if isinstance(left, _ARRAYS) and isinstance(right, _ARRAYS):
        return len(left) == len(right) and all(map(json_equal, left, right))
    if isinstance(left, Mapping) and isinstance(right, Mapping):
        return left.keys() == right.keys() and all(
            json_equal(value, right[key]) for key, value in left.items()
        )
    return bool(left == right)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["json_equal"]
