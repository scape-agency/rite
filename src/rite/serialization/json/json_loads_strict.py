# =============================================================================
# Docstring
# =============================================================================

"""
JSON Loads Strict
=================

Parse JSON that only holds what JSON allows: no NaN or Infinity.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import math
from typing import Any, NoReturn

# =============================================================================
# Functions
# =============================================================================


def _refuse_constant(name: str) -> NoReturn:
    """Refuse ``NaN``, ``Infinity`` and ``-Infinity``."""
    raise ValueError(f"{name} is not a JSON number")


def _finite_float(text: str) -> float:
    """Read a JSON number with a fraction or exponent as a finite float."""
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(f"{text} is too large a number")
    return value


def json_loads_strict(
    text: str | bytes | bytearray, **loads_kwargs: Any
) -> Any:
    """
    Parse JSON, refusing the values JSON itself does not have.

    Python's ``json.loads`` reads ``NaN``, ``Infinity`` and
    ``-Infinity``, and turns a number too large for a float
    (``1e400``) into ``inf``; PostgreSQL's ``jsonb``, browsers and
    other parsers refuse all of them. Here they raise ``ValueError``,
    as malformed JSON does (``json.JSONDecodeError`` is a
    ``ValueError`` too). Integers stay exact ``int`` values (Python
    refuses those of more than 4300 digits, also with
    ``ValueError``).

    Args:
        text: The JSON document (bytes are decoded as ``json.loads``
            does: UTF-8, -16 or -32).
        **loads_kwargs: Passed to ``json.loads`` (``object_hook``,
            ``parse_int``, ...); ``parse_constant`` and
            ``parse_float`` are set here.

    Returns:
        The parsed value.

    Raises:
        ValueError: For malformed JSON, ``NaN``/``Infinity`` and
            numbers that overflow a float.

    Examples:
        >>> json_loads_strict('{"a": [1, 2.5]}')
        {'a': [1, 2.5]}
        >>> json_loads_strict("[NaN]")
        Traceback (most recent call last):
        ...
        ValueError: NaN is not a JSON number
    """
    return json.loads(
        text,
        **loads_kwargs,
        parse_constant=_refuse_constant,
        parse_float=_finite_float,
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["json_loads_strict"]
