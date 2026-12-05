# =============================================================================
# Docstring
# =============================================================================

"""
Attributes Get Field
====================

Read a field from a mapping or an object alike.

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


def attributes_get_field(obj: Any, name: str, default: Any = None) -> Any:
    """
    Return ``obj[name]`` for a mapping, else ``obj.<name>``.

    For data that comes either as a dict (parsed JSON) or as an object
    (a dataclass, an SDK type) with the same fields. A mapping is read
    with ``.get``, so a missing key gives ``default`` and no attribute
    is consulted; anything else is read with ``getattr``.

    Args:
        obj: A mapping or an object.
        name: The key or attribute name.
        default: The value for a missing key or attribute.

    Returns:
        The field, or ``default``.

    Examples:
        >>> attributes_get_field({"role": "user"}, "role")
        'user'
        >>> from types import SimpleNamespace
        >>> attributes_get_field(SimpleNamespace(role="tool"), "role")
        'tool'
        >>> attributes_get_field({}, "role", "assistant")
        'assistant'
    """
    if isinstance(obj, Mapping):
        return obj.get(name, default)
    return getattr(obj, name, default)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["attributes_get_field"]
