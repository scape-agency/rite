# =============================================================================
# Docstring
# =============================================================================

"""
JSON Canonical Module
=====================

Serialize a value to one canonical JSON text, for comparing and hashing.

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


def json_canonical(
    doc: Any,
    *,
    default: Callable[[Any], Any] | None = None,
) -> str:
    """
    Return ``doc`` as canonical JSON text.

    Keys are sorted, separators are ``,`` and ``:`` without spaces and
    non-ASCII characters are kept as they are, so equal values give equal
    text. ``NaN`` and ``Infinity`` (not JSON) are refused.

    Args:
        doc: A JSON-serialisable value.
        default: Called for values JSON cannot hold.

    Returns:
        The canonical JSON text.

    Raises:
        TypeError: For a value that cannot be serialized.
        ValueError: For ``NaN`` or ``Infinity``.

    Example:
        >>> json_canonical({"b": [1, 2], "a": "é"})
        '{"a":"é","b":[1,2]}'

    """
    return json.dumps(
        doc,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
        default=default,
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_canonical",
]
