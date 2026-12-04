# =============================================================================
# Docstring
# =============================================================================

"""
Percentile Calculator
=====================

Calculate a percentile of numbers with linear interpolation.

Examples
--------
>>> from rite.numeric.statistics import statistics_percentile
>>> statistics_percentile([1, 2, 3, 4], 50)
2.5

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import math
from typing import Any, overload, TypeVar

# Import | Local Modules
from ._missing import MISSING

# =============================================================================
# Types
# =============================================================================

_D = TypeVar("_D")

# =============================================================================
# Functions
# =============================================================================


@overload
def statistics_percentile(values: Iterable[float], pct: float) -> float: ...


@overload
def statistics_percentile(
    values: Iterable[float], pct: float, default: _D
) -> float | _D: ...


def statistics_percentile(
    values: Iterable[float],
    pct: float,
    default: Any = MISSING,
) -> Any:
    """
    Calculate the ``pct``-th percentile of ``values``.

    Uses linear interpolation between the closest ranks (numpy's default
    ``"linear"`` method): position ``(n - 1) * pct / 100`` in the sorted
    values. ``pct=50`` is the median.

    Args:
        values: Numbers (any iterable, a generator too).
        pct: The percentile, from 0 to 100.
        default: Returned for an empty input; without it an empty input
            raises.

    Returns:
        The percentile as a float; NaN when any value is NaN; or
        ``default``.

    Raises:
        ValueError: If ``pct`` is outside 0-100 or NaN, or there are no
            values and no ``default``.

    Examples:
        >>> statistics_percentile([1, 2, 3, 4, 5], 90)
        4.6
        >>> statistics_percentile([7], 25)
        7.0
        >>> statistics_percentile([], 50, default=None) is None
        True
    """
    if not 0 <= pct <= 100:
        raise ValueError(f"pct must be between 0 and 100, not {pct!r}")

    data = list(values)
    if not data:
        if default is MISSING:
            raise ValueError("Cannot calculate percentile of empty list")
        return default
    if any(v != v for v in data):
        return math.nan

    data.sort()
    position = (len(data) - 1) * pct / 100
    lower = math.floor(position)
    upper = min(lower + 1, len(data) - 1)
    fraction = position - lower
    low, high = data[lower], data[upper]
    if fraction == 0 or low == high:
        return float(low)
    return float(low + (high - low) * fraction)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["statistics_percentile"]
