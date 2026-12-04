# =============================================================================
# Docstring
# =============================================================================

"""
Clamp Function
==============

Clamp a value between minimum and maximum bounds.

Examples
--------
>>> from rite.numeric.math import math_clamp
>>> math_clamp(5, 0, 10)
5

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import overload

# =============================================================================
# Functions
# =============================================================================


@overload
def math_clamp(value: None, minimum: float, maximum: float) -> None: ...


@overload
def math_clamp(value: float, minimum: float, maximum: float) -> float: ...


def math_clamp(
    value: float | None, minimum: float, maximum: float
) -> float | None:
    """
    Clamp a value between minimum and maximum bounds.

    The one clamp of rite. ``None`` passes through, so an optional
    reading can be clamped without a check; NaN passes through too
    (``max``/``min`` would silently turn it into a bound).

    Args:
        value: Value to clamp, or ``None``.
        minimum: Lower bound.
        maximum: Upper bound.

    Returns:
        The clamped value, ``None`` for ``None`` and NaN for NaN.

    Raises:
        ValueError: When ``minimum`` is greater than ``maximum`` or a
            bound is NaN.

    Examples:
        >>> math_clamp(5, 0, 10)
        5
        >>> math_clamp(-5, 0, 10)
        0
        >>> math_clamp(15, 0, 10)
        10
        >>> math_clamp(None, 0, 10) is None
        True
    """
    if minimum != minimum or maximum != maximum:
        raise ValueError("bounds must not be NaN")
    if minimum > maximum:
        raise ValueError(
            f"minimum {minimum} is greater than maximum {maximum}"
        )
    if value is None or value != value:
        return value
    return max(minimum, min(maximum, value))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["math_clamp"]
