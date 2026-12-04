# =============================================================================
# Docstring
# =============================================================================

"""
Bounded Float Conversion
========================

Convert a value to a float, then clamp it into a range.

Examples
--------
>>> from rite.conversion.types import types_to_bounded_float
>>> types_to_bounded_float("1.7", 0.0, 1.0)
1.0
>>> types_to_bounded_float("nan", 0.0, 1.0, default=0.8)
0.8

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any, overload, TypeVar

# Import | Local Modules
from .types_to_float import types_to_float

# =============================================================================
# Types
# =============================================================================

_D = TypeVar("_D")

# =============================================================================
# Functions
# =============================================================================


@overload
def types_to_bounded_float(
    x: Any,
    minimum: float | None = ...,
    maximum: float | None = ...,
    default: None = ...,
) -> float | None: ...


@overload
def types_to_bounded_float(
    x: Any,
    minimum: float | None = ...,
    maximum: float | None = ...,
    default: _D = ...,
) -> float | _D: ...


def types_to_bounded_float(
    x: Any,
    minimum: float | None = None,
    maximum: float | None = None,
    default: Any = None,
) -> Any:
    """
    Convert ``x`` to a float clamped to ``[minimum, maximum]``.

    Real numbers and numeric text are read. ``None``, booleans, NaN,
    infinities and anything else give ``default``, which is returned as
    it is (not clamped).

    Args:
        x: Value to convert (untrusted input welcome).
        minimum: Smallest result; ``None`` for no lower bound.
        maximum: Largest result; ``None`` for no upper bound.
        default: Value returned when ``x`` is not a finite number.

    Returns:
        The clamped float, or ``default``.

    Raises:
        ValueError: When ``minimum`` is greater than ``maximum``, or a
            bound is NaN.

    Examples:
        >>> types_to_bounded_float(150, 0.0, 100.0)
        100.0
        >>> types_to_bounded_float("0.25", 0.0, 1.0)
        0.25
        >>> types_to_bounded_float(None, 0.0, 1.0) is None
        True
    """
    for bound in (minimum, maximum):
        if bound is not None and bound != bound:
            raise ValueError("bounds must not be NaN")
    if minimum is not None and maximum is not None and minimum > maximum:
        raise ValueError(
            f"minimum {minimum} is greater than maximum {maximum}"
        )

    if x is None or isinstance(x, bool):
        return default

    value = types_to_float(x, finite=True)
    if value is None:
        return default

    if minimum is not None and value < minimum:
        return float(minimum)
    if maximum is not None and value > maximum:
        return float(maximum)
    return value


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_bounded_float"]
