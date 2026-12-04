# =============================================================================
# Docstring
# =============================================================================

"""
Bounded Integer Conversion
==========================

Convert a value to an integer, then clamp it into a range.

Examples
--------
>>> from rite.conversion.types import types_to_bounded_int
>>> types_to_bounded_int("250", 1, 100)
100
>>> types_to_bounded_int("abc", 1, 100, default=10)
10

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
from typing import Any, overload, TypeVar

# Import | Local Modules
from .types_to_float import types_to_float
from .types_to_int import types_to_int

# =============================================================================
# Types
# =============================================================================

_D = TypeVar("_D")

# =============================================================================
# Functions
# =============================================================================


@overload
def types_to_bounded_int(
    x: Any,
    minimum: int | None = ...,
    maximum: int | None = ...,
    default: None = ...,
    *,
    rounding: bool = ...,
) -> int | None: ...


@overload
def types_to_bounded_int(
    x: Any,
    minimum: int | None = ...,
    maximum: int | None = ...,
    default: _D = ...,
    *,
    rounding: bool = ...,
) -> int | _D: ...


def types_to_bounded_int(
    x: Any,
    minimum: int | None = None,
    maximum: int | None = None,
    default: Any = None,
    *,
    rounding: bool = False,
) -> Any:
    """
    Convert ``x`` to an integer clamped to ``[minimum, maximum]``.

    Integers, finite floats, ``Decimal`` and ``Fraction`` values and
    numeric text (``"42"``, ``" 12.7 "``, ``"1e3"``) are read; a fraction
    is cut toward zero, or rounded half to even with ``rounding``.
    ``None``, booleans, NaN, infinities, text beyond the float range
    (``"1e400"``) and anything else give ``default``, which is returned
    as it is (not clamped).

    Args:
        x: Value to convert (untrusted input welcome).
        minimum: Smallest result; ``None`` for no lower bound.
        maximum: Largest result; ``None`` for no upper bound.
        default: Value returned when ``x`` is not a finite number.
        rounding: Round a fractional value instead of cutting it.

    Returns:
        The clamped integer, or ``default``.

    Raises:
        ValueError: When ``minimum`` is greater than ``maximum``.

    Examples:
        >>> types_to_bounded_int("7", 1, 5)
        5
        >>> types_to_bounded_int(-3, 0)
        0
        >>> types_to_bounded_int("12.7", 0, 100)
        12
        >>> types_to_bounded_int("12.7", 0, 100, rounding=True)
        13
        >>> types_to_bounded_int(True, 0, 10, default=3)
        3
        >>> types_to_bounded_int("inf", 0, 10, default=0)
        0
    """
    if minimum is not None and maximum is not None and minimum > maximum:
        raise ValueError(
            f"minimum {minimum} is greater than maximum {maximum}"
        )

    if x is None or isinstance(x, bool):
        return default

    number = types_to_int(x) if isinstance(x, (int, str)) else None
    if number is None:
        value = types_to_float(x, finite=True)
        if value is None:
            return default
        number = round(value) if rounding else math.trunc(value)

    if minimum is not None and number < minimum:
        return minimum
    if maximum is not None and number > maximum:
        return maximum
    return number


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_bounded_int"]
