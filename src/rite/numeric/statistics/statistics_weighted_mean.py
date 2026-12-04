# =============================================================================
# Docstring
# =============================================================================

"""
Weighted Mean Calculator
========================

Calculate the weighted arithmetic mean of numbers.

Examples
--------
>>> from rite.numeric.statistics import statistics_weighted_mean
>>> statistics_weighted_mean([1, 3], [3, 1])
1.5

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
def statistics_weighted_mean(
    values: Iterable[float], weights: Iterable[float]
) -> float: ...


@overload
def statistics_weighted_mean(
    values: Iterable[float], weights: Iterable[float], default: _D
) -> float | _D: ...


def statistics_weighted_mean(
    values: Iterable[float],
    weights: Iterable[float],
    default: Any = MISSING,
) -> Any:
    """
    Calculate the mean of ``values`` weighted by ``weights``.

    When the weights sum to zero or less (all zero, say) the plain mean
    is returned, so a set of unweighted samples still gives an answer.

    Args:
        values: Numbers.
        weights: One weight per value.
        default: Returned for an empty input; without it an empty input
            raises.

    Returns:
        The weighted mean as a float, or ``default``.

    Raises:
        ValueError: If ``values`` and ``weights`` differ in length, or
            there are no values and no ``default``.

    Examples:
        >>> statistics_weighted_mean([10, 20], [1, 3])
        17.5
        >>> statistics_weighted_mean([10, 20], [0, 0])
        15.0
        >>> statistics_weighted_mean([], [], default=0.0)
        0.0
    """
    data = list(values)
    scale = list(weights)
    if len(data) != len(scale):
        raise ValueError(
            f"{len(data)} values but {len(scale)} weights: lengths must match"
        )
    if not data:
        if default is MISSING:
            raise ValueError("Cannot calculate weighted mean of empty list")
        return default

    total = math.fsum(scale)
    if total <= 0:
        return math.fsum(data) / len(data)
    return math.fsum(v * w for v, w in zip(data, scale)) / total


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["statistics_weighted_mean"]
