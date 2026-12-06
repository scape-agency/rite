# =============================================================================
# Docstring
# =============================================================================

"""
Types To Hashable
=================

A hashable stand-in for nested dicts, lists and sets.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def types_to_hashable(value: Any, *, max_depth: int = 100) -> Any:
    """
    Return a hashable value that is equal for equal data.

    Dicts become ``("dict", ((key, value), ...))`` sorted by key,
    lists and tuples ``("list", (...))`` and sets ``("set", (...))``
    sorted, recursively; the tags keep a list, a tuple-shaped dict
    and a set with the same items apart. Two things plain equality
    gets wrong for de-duplication are fixed: ``True`` is
    ``("bool", True)``, so it no longer equals ``1``, and every NaN
    is ``("nan",)``, so a row holding NaN equals itself (``nan !=
    nan`` and NaNs hash by identity). Other values come back as they
    are.

    Args:
        value: The value (JSON, an Arrow or database row cell).
        max_depth: The deepest nesting allowed.

    Returns:
        The hashable stand-in.

    Raises:
        ValueError: When ``value`` nests deeper than ``max_depth``
            (no ``RecursionError``, even for a list that contains
            itself).

    Examples:
        >>> types_to_hashable({"b": [1, 2], "a": None})
        ('dict', (('a', None), ('b', ('list', (1, 2)))))
        >>> types_to_hashable(float("nan")) == types_to_hashable(float("nan"))
        True
    """
    return _freeze(value, max_depth)


def _freeze(value: Any, depth: int) -> Any:
    """
    Return the stand-in of ``value``, with ``depth`` levels left.
    """
    if isinstance(value, bool):
        return ("bool", value)
    if isinstance(value, float) and math.isnan(value):
        return ("nan",)
    if not isinstance(value, (dict, list, tuple, set, frozenset)):
        return value
    if depth <= 0:
        raise ValueError("value nests too deep to make hashable")
    if isinstance(value, dict):
        items = (
            (key, _freeze(item, depth - 1)) for key, item in value.items()
        )
        return ("dict", tuple(sorted(items, key=repr)))
    if isinstance(value, (list, tuple)):
        return ("list", tuple(_freeze(item, depth - 1) for item in value))
    frozen = (_freeze(item, depth - 1) for item in value)
    return ("set", tuple(sorted(frozen, key=repr)))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_hashable"]
