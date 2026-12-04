# =============================================================================
# Docstring
# =============================================================================

"""
Float Conversion
================

Convert values to floating-point representation.

Examples
--------
>>> from rite.conversion.types import types_to_float
>>> types_to_float("3.14")
3.14
>>> types_to_float(42)
42.0
>>> types_to_float("nan", finite=True) is None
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
from numbers import Real
from typing import Any, cast

# =============================================================================
# Functions
# =============================================================================


def types_to_float(
    x: Any,
    default: float | None = None,
    *,
    finite: bool = False,
) -> float | None:
    """
    Convert a value to a float.

    Recognises:

    - ``None`` → ``default``.
    - ``bool`` → ``0.0`` or ``1.0``.
    - real numbers (``int``, ``float``, ``Decimal``, ``Fraction``,
      numpy scalars) → ``float(x)``; an ``int`` too large for a float
      becomes ``±inf``.
    - strings Python's ``float()`` reads (``" 1.5e3 "``, ``"inf"``).

    Args:
        x: Value to convert.
        default: Value returned when ``x`` is not recognised.
        finite: Return ``default`` for NaN and infinities (also for
            ``"1e400"`` and huge ints, which overflow to infinity).

    Returns:
        The float, or ``default``.

    Examples:
        >>> types_to_float("3.14")
        3.14
        >>> types_to_float("1.5e3")
        1500.0
        >>> types_to_float("invalid", 0.0)
        0.0
        >>> types_to_float(True)
        1.0
        >>> types_to_float("inf", finite=True) is None
        True
    """
    if x is None:
        return default

    value: float
    if isinstance(x, (Real, Decimal)):
        try:
            value = float(x)
        except OverflowError:
            value = math.inf if cast(Any, x) > 0 else -math.inf
        except ValueError:  # Decimal("sNaN")
            return default
    elif isinstance(x, str):
        try:
            value = float(x)
        except ValueError:
            return default
    else:
        return default

    if finite and not math.isfinite(value):
        return default

    return value


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_float"]
