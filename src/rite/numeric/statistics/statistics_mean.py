# =============================================================================
# Docstring
# =============================================================================

"""
Mean Calculator
===============

Calculate arithmetic mean of numbers.

Examples
--------
>>> from rite.numeric.statistics import statistics_mean
>>> statistics_mean([1, 2, 3, 4, 5])
3.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import math
from typing import Any, cast, overload, TypeVar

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
def statistics_mean(
    values: Iterable[float | None], *, skip_none: bool = ...
) -> float: ...


@overload
def statistics_mean(
    values: Iterable[float | None], default: _D, *, skip_none: bool = ...
) -> float | _D: ...


def statistics_mean(
    values: Iterable[float | None],
    default: Any = MISSING,
    *,
    skip_none: bool = False,
) -> Any:
    """
    Calculate arithmetic mean of numbers.

    Args:
        values: Numbers (any iterable, a generator too).
        default: Returned for an empty input; without it an empty input
            raises.
        skip_none: Leave ``None`` entries out (otherwise they raise
            ``TypeError``).

    Returns:
        The mean as a float (summed with ``math.fsum``), or ``default``.

    Raises:
        ValueError: If there are no values and no ``default``.

    Examples:
        >>> statistics_mean([1, 2, 3, 4, 5])
        3.0
        >>> statistics_mean([], default=0.0)
        0.0
        >>> statistics_mean([1, None, 3], default=None, skip_none=True)
        2.0
    """
    # Without skip_none a None is left in and math.fsum raises TypeError.
    data: list[float] = (
        [v for v in values if v is not None]
        if skip_none
        else list(cast("Iterable[float]", values))
    )
    if not data:
        if default is MISSING:
            raise ValueError("Cannot calculate mean of empty list")
        return default
    return math.fsum(data) / len(data)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["statistics_mean"]
