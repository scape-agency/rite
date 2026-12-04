# =============================================================================
# Docstring
# =============================================================================

"""
Median Calculator
=================

Calculate median of numbers.

Examples
--------
>>> from rite.numeric.statistics import statistics_median
>>> statistics_median([1, 2, 3, 4, 5])
3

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
def statistics_median(values: Iterable[float]) -> float: ...


@overload
def statistics_median(values: Iterable[float], default: _D) -> float | _D: ...


def statistics_median(values: Iterable[float], default: Any = MISSING) -> Any:
    """
    Calculate median of numbers.

    Args:
        values: Numbers (any iterable, a generator too).
        default: Returned for an empty input; without it an empty input
            raises.

    Returns:
        The middle value for an odd count, the mean of the two middle
        values for an even count; NaN when any value is NaN (sorting
        cannot place it); or ``default``.

    Raises:
        ValueError: If there are no values and no ``default``.

    Examples:
        >>> statistics_median([1, 2, 3, 4, 5])
        3
        >>> statistics_median([1, 2, 3, 4])
        2.5
        >>> statistics_median([], default=0.0)
        0.0
    """
    data = list(values)
    if not data:
        if default is MISSING:
            raise ValueError("Cannot calculate median of empty list")
        return default
    if any(v != v for v in data):
        return math.nan
    data.sort()
    n = len(data)
    if n % 2 == 0:
        return (data[n // 2 - 1] + data[n // 2]) / 2
    return data[n // 2]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["statistics_median"]
