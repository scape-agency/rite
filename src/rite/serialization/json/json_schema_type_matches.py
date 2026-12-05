# =============================================================================
# Docstring
# =============================================================================

"""
JSON Schema Type Matches
========================

Check a value against a JSON Schema ``type`` keyword.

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
# Constants
# =============================================================================

#: JSON Schema type names and the Python types that hold them.
_TYPES: dict[str, tuple[type, ...]] = {
    "null": (type(None),),
    "boolean": (bool,),
    "integer": (int,),
    "number": (int, float),
    "string": (str,),
    "array": (list, tuple),
    "object": (Mapping,),
}

# =============================================================================
# Functions
# =============================================================================


def json_schema_type_matches(
    value: Any,
    expected: str | Iterable[str],
    *,
    unknown: bool = False,
) -> bool:
    """
    Return whether ``value`` has the JSON Schema type ``expected``.

    ``expected`` is a type name or a list of them (any may match):
    ``null``, ``boolean``, ``integer``, ``number``, ``string``,
    ``array`` (list or tuple) and ``object`` (a mapping). A ``bool``
    is not an ``integer`` or a ``number``, although Python makes it an
    ``int``; a float without a fraction (``2.0``) is an ``integer``,
    as JSON Schema says.

    Args:
        value: A parsed JSON value.
        expected: The ``type`` keyword.
        unknown: The answer for a type name outside the seven (a
            schema error); ``True`` lets such a value through.

    Returns:
        Whether the value matches.

    Examples:
        >>> json_schema_type_matches(3, "integer")
        True
        >>> json_schema_type_matches(True, "number")
        False
        >>> json_schema_type_matches(None, ["string", "null"])
        True
    """
    names = [expected] if isinstance(expected, str) else list(expected)
    for name in names:
        if name not in _TYPES:
            if unknown:
                return True
            continue
        if isinstance(value, bool) and name in ("integer", "number"):
            continue
        if name == "integer" and isinstance(value, float):
            if value.is_integer():
                return True
            continue
        if isinstance(value, _TYPES[name]):
            return True
    return False


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["json_schema_type_matches"]
