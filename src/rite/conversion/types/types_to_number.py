# =============================================================================
# Docstring
# =============================================================================

"""
Number Conversion
=================

Parse numbers from strings including those with units or suffixes. The one
lenient number parser of rite.

Examples
--------
>>> from rite.conversion.types import types_to_number
>>> types_to_number("45.5 %")
45.5
>>> types_to_number("20 m")
20.0
>>> types_to_number("1e3")
1000.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
import re
from typing import Any

# Import | Local Modules
from .types_to_float import types_to_float

# =============================================================================
# Pattern
# =============================================================================

#: ``"-12.5 m"``, ``"45 %"``, ``"100/ha"``, ``"1."``, ``"1e3"``, ``".5"``.
_NUMBER_PATTERN = re.compile(
    r"^\s*([-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?)"
    r"(?:\s*[a-zA-Z%/]+)?\s*$",
)

# =============================================================================
# Functions
# =============================================================================


def types_to_number(
    x: Any,
    default: float | None = None,
    *,
    finite: bool = False,
) -> float | None:
    """
    Parse a number from a value like ``20``, ``"20 m"``, ``"45.5 %"``.

    Numbers (``bool`` included, as ``0.0``/``1.0``) go through
    :func:`types_to_float`. Strings must hold one number with an optional
    exponent, followed by an optional unit of ASCII letters, ``%`` or
    ``/``. Only a ``.`` decimal point is read: digit grouping
    (``"1,234.50"``) or a decimal comma (``"1,5"``) give ``default``
    rather than a guess, since ``"1,234"`` reads differently per locale.

    Args:
        x: Value to convert.
        default: Value returned when no number is found.
        finite: Return ``default`` for NaN and infinities (``"1e400"``
            overflows to infinity).

    Returns:
        The number as a float, or ``default``.

    Examples:
        >>> types_to_number("45.5 %")
        45.5
        >>> types_to_number(100)
        100.0
        >>> types_to_number(".5")
        0.5
        >>> types_to_number("invalid", 0.0)
        0.0
        >>> types_to_number("20 meters")
        20.0
    """
    if isinstance(x, str):
        match = _NUMBER_PATTERN.match(x)
        if match is None:
            return default
        value = float(match.group(1))
        if finite and not math.isfinite(value):
            return default
        return value

    return types_to_float(x, default, finite=finite)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_number"]
