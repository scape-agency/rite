# =============================================================================
# Docstring
# =============================================================================

"""
JSON Dumps Module
=================

Serialize data to a JSON string.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import json
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def json_dumps(
    data: Any,
    indent: int | str | None = None,
    *,
    sort_keys: bool = False,
    ensure_ascii: bool = True,
    separators: tuple[str, str] | None = None,
    default: Callable[[Any], Any] | None = None,
    cls: type[json.JSONEncoder] | None = None,
    allow_nan: bool = True,
) -> str:
    """
    Serialize data to a JSON string.

    Args:
        data: The value.
        indent: Indentation (``None``: one line).
        sort_keys: Sort object keys.
        ensure_ascii: Escape non-ASCII characters.
        separators: ``(item, key)`` separators; ``(",", ":")`` is compact.
        default: Called for values JSON cannot hold (``str`` is common).
        cls: An encoder class, such as
            :class:`rite.serialization.json.JsonEncoder`.
        allow_nan: Allow ``NaN``/``Infinity`` (not valid JSON).

    Returns:
        The JSON text.

    Raises:
        TypeError: For a value that cannot be serialized.
        ValueError: For ``NaN``/``Infinity`` with ``allow_nan=False``.

    Examples:
        >>> json_dumps({"key": "value"})
        '{"key": "value"}'
        >>> json_dumps({"b": 1, "a": 2}, sort_keys=True, separators=(",", ":"))
        '{"a":2,"b":1}'

    """
    return json.dumps(
        data,
        indent=indent,
        sort_keys=sort_keys,
        ensure_ascii=ensure_ascii,
        separators=separators,
        default=default,
        cls=cls,
        allow_nan=allow_nan,
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_dumps",
]
