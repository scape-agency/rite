# =============================================================================
# Docstring
# =============================================================================

"""
Has NUL Characters
==================

Tell whether a string or a JSON-like structure holds a NUL character.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from .sanitize_strip_nul import NUL

# =============================================================================
# Functions
# =============================================================================


def has_nul(value: Any) -> bool:
    r"""
    Return whether any string in ``value`` holds a NUL character.

    Looks where :func:`strip_nul` cleans: strings, dict keys and values,
    list and tuple items, recursively; anything else (numbers, ``None``,
    booleans, bytes) holds none. Use it to refuse input instead of
    cleaning it.

    Args:
        value: A string or a JSON-like structure.

    Returns:
        ``True`` when a NUL is found.

    Example:
        >>> has_nul("a\x00b")
        True
        >>> has_nul({"a": ["b", 1, None]})
        False
        >>> has_nul({"a\x00": 1})
        True
    """
    if isinstance(value, str):
        return NUL in value
    if isinstance(value, dict):
        return any(
            has_nul(key) or has_nul(item) for key, item in value.items()
        )
    if isinstance(value, (list, tuple)):
        return any(has_nul(item) for item in value)
    return False


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "has_nul",
]
