# =============================================================================
# Docstring
# =============================================================================

"""
Strip NUL Characters
====================

Leave NUL characters out of a string or a JSON-like structure.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The character left out (PostgreSQL refuses it in text).
NUL: str = "\x00"

# =============================================================================
# Functions
# =============================================================================


def strip_nul(value: Any) -> Any:
    r"""
    Return ``value`` with NUL characters left out of every string in it.

    Strings lose their NULs; dicts (keys and values), lists and tuples are
    rebuilt with their items cleaned, recursively; anything else (numbers,
    ``None``, booleans, bytes) is returned as it is.

    Args:
        value: A string or a JSON-like structure.

    Returns:
        The cleaned value, of the same shape.

    Example:
        >>> strip_nul("a\x00b")
        'ab'
        >>> strip_nul({"a\x00": ["b\x00c", 1]})
        {'a': ['bc', 1]}
    """
    if isinstance(value, str):
        return value.replace(NUL, "")
    if isinstance(value, dict):
        return {strip_nul(key): strip_nul(item) for key, item in value.items()}
    if isinstance(value, list):
        return [strip_nul(item) for item in value]
    if isinstance(value, tuple):
        return tuple(strip_nul(item) for item in value)
    return value


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "NUL",
    "strip_nul",
]
