# =============================================================================
# Docstring
# =============================================================================

"""
Boolean Conversion
==================

Convert values to boolean representation. The one boolean parser of rite.

Examples
--------
>>> from rite.conversion.types import types_to_bool
>>> types_to_bool("yes")
True
>>> types_to_bool("nee")
False
>>> types_to_bool(0.5)
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
import math
from numbers import Number
from typing import Any, cast

# =============================================================================
# Constants
# =============================================================================

#: Words (lowercase, trimmed) read as ``True``.
TRUTHY: frozenset[str] = frozenset(
    {"true", "t", "yes", "y", "1", "on", "ja", "oui", "si"}
)

#: Words (lowercase, trimmed) read as ``False``; the empty string is one.
FALSY: frozenset[str] = frozenset(
    {"false", "f", "no", "n", "0", "off", "", "nee", "nein", "non"}
)

# =============================================================================
# Functions
# =============================================================================


def types_to_bool(x: Any, default: bool | None = None) -> bool | None:
    """
    Convert a value to a boolean.

    Recognises:

    - ``None`` → ``default``.
    - ``bool`` → returned as it is.
    - numbers (``int``, ``float``, ``Decimal``, ``Fraction``) →
      ``x != 0``, so ``0.5`` is ``True``; NaN → ``default``.
    - strings, case-insensitive and trimmed, matched against
      :data:`TRUTHY` and :data:`FALSY` (English, Dutch, German, French,
      Italian/Spanish words included).

    Anything else (unknown words, bytes, other objects) gives ``default``.

    Args:
        x: Value to convert.
        default: Value returned when ``x`` is not recognised.

    Returns:
        The boolean, or ``default``.

    Examples:
        >>> types_to_bool("yes")
        True
        >>> types_to_bool("Off")
        False
        >>> types_to_bool(0)
        False
        >>> types_to_bool(None, False)
        False
        >>> types_to_bool("maybe") is None
        True
        >>> types_to_bool(float("nan"), False)
        False
    """
    if x is None:
        return default

    if isinstance(x, bool):
        return x

    if isinstance(x, Number):
        if isinstance(x, Decimal):
            if x.is_nan():
                return default
        elif isinstance(x, float) and math.isnan(x):
            return default
        return bool(cast(Any, x) != 0)

    if isinstance(x, str):
        normalized = x.strip().lower()

        if normalized in TRUTHY:
            return True

        if normalized in FALSY:
            return False

    return default


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["FALSY", "TRUTHY", "types_to_bool"]
