# =============================================================================
# Docstring
# =============================================================================

"""
Integer Conversion
==================

Convert values to integer representation.

Examples
--------
>>> from rite.conversion.types import types_to_int
>>> types_to_int("42")
42
>>> types_to_int(3.14)
3
>>> types_to_int("invalid") is None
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
from numbers import Rational, Real
from typing import Any, cast, SupportsInt

# =============================================================================
# Functions
# =============================================================================


def types_to_int(x: Any, default: int | None = None) -> int | None:
    """
    Convert a value to an integer.

    Recognises:

    - ``None`` → ``default``.
    - ``bool`` → ``0`` or ``1``.
    - ``int`` → returned as it is.
    - finite ``float``, ``Decimal`` and ``Fraction`` → truncated toward
      zero; NaN and infinities → ``default``.
    - strings holding an integer (``" 42 "``, ``"-7"``) → that integer.
      Text with a decimal point (``"3.5"``) is no integer → ``default``.

    Args:
        x: Value to convert.
        default: Value returned when ``x`` is not recognised.

    Returns:
        The integer, or ``default``.

    Examples:
        >>> types_to_int("42")
        42
        >>> types_to_int(-3.9)
        -3
        >>> types_to_int("invalid", 0)
        0
        >>> types_to_int(float("inf"), 0)
        0
        >>> types_to_int(True)
        1
    """
    if x is None:
        return default

    if isinstance(x, int):
        return int(x)

    if isinstance(x, Decimal):
        return int(x) if x.is_finite() else default

    if isinstance(x, Rational):
        return int(cast(SupportsInt, x))

    if isinstance(x, Real):
        value = float(x)
        return int(value) if math.isfinite(value) else default

    if isinstance(x, str):
        try:
            return int(x.strip())
        except ValueError:
            pass

    return default


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_int"]
