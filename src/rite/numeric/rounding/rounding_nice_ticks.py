# =============================================================================
# Docstring
# =============================================================================

"""
Rounding Nice Ticks
===================

Round axis ticks for a chart: about ``count`` steps of a nice size.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
import math
from typing import Any

# Import | Local Modules
from rite.conversion.types.types_to_finite_float import types_to_finite_float
from rite.numeric.rounding.rounding_nice import rounding_nice

# =============================================================================
# Constants
# =============================================================================

#: How far past a tick a bound may lie and still count as on it.
_SLACK = 1e-9

# =============================================================================
# Functions
# =============================================================================


def rounding_nice_ticks(low: Any, high: Any, count: int = 5) -> list[float]:
    """
    Return round ticks from at most ``low`` to at least ``high``.

    The step is the nice number (1, 2, 2.5 or 5 times a power of ten,
    see :func:`rounding_nice`) at or above ``(high - low) / count``,
    so there are about ``count`` steps; the first tick is the last
    multiple of the step at or below ``low``, the last the first at
    or above ``high``. Ticks are exact decimals (``0.3``, not
    ``0.30000000000000004``). An empty range (``high <= low``) is
    widened to one unit (or one float step, for huge values) above
    ``low``.

    Args:
        low: The smallest value to show (a finite number).
        high: The largest value to show (a finite number).
        count: About how many steps (at least 1).

    Returns:
        The ticks, ascending.

    Raises:
        TypeError: When ``count`` is not an ``int``.
        ValueError: When a bound is NaN or infinite, ``count`` is
            below 1, or the range is too wide or too narrow for a
            float step.

    Examples:
        >>> rounding_nice_ticks(0, 87)
        [0.0, 20.0, 40.0, 60.0, 80.0, 100.0]
        >>> rounding_nice_ticks(0.1, 0.35, 4)
        [0.1, 0.2, 0.3, 0.4]
    """
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError(f"count is an int, not {count!r}")
    if count < 1:
        raise ValueError(f"count must be at least 1, not {count}")
    lo = types_to_finite_float(low, "low")
    hi = types_to_finite_float(high, "high")
    if hi <= lo:
        hi = lo + max(1.0, math.ulp(lo))
    # Divide before subtracting: hi - lo can overflow, the parts cannot.
    raw = hi / count - lo / count
    if not (math.isfinite(hi) and 0 < raw < math.inf):
        raise ValueError(f"no float step fits the range {low!r} to {high!r}")
    try:
        step = rounding_nice(raw)
    except OverflowError:
        raise ValueError(
            f"no float step fits the range {low!r} to {high!r}"
        ) from None
    first = math.floor(lo / step + _SLACK)
    last = math.ceil(hi / step - _SLACK)
    exact = Decimal(repr(step))
    ticks: list[float] = []
    for index in range(first, last + 1):
        tick = float(exact * index)
        # Near the top of the float range neighbouring ticks can round
        # to the same float; keep one.
        if not ticks or tick != ticks[-1]:
            ticks.append(tick)
    return ticks


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["rounding_nice_ticks"]
