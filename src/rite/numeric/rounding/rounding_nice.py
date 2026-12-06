# =============================================================================
# Docstring
# =============================================================================

"""
Rounding Nice
=============

Round a number to a "nice" one: 1, 2, 2.5 or 5 times a power of ten.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
from decimal import Decimal
import math
from typing import Any

# Import | Local Modules
from rite.conversion.types.types_to_finite_float import types_to_finite_float

# =============================================================================
# Constants
# =============================================================================

#: The default mantissas of a nice number.
NICE_STEPS: tuple[float, ...] = (1.0, 2.0, 2.5, 5.0)

# =============================================================================
# Functions
# =============================================================================


def _scaled(step: float, exponent: int) -> float:
    """
    Return ``step * 10**exponent`` rounded once (``0.25``, not
    ``0.25000000000000006``); ``inf`` or ``0.0`` past the float range.
    """
    return float(Decimal(repr(step)).scaleb(exponent))


def rounding_nice(
    value: Any,
    *,
    steps: Sequence[float] = NICE_STEPS,
    down: bool = False,
) -> float:
    """
    Return the nice number at or above ``value`` (at or below: ``down``).

    A nice number is a step times a power of ten: with the default
    steps 1, 2, 2.5 and 5, the numbers 0.25, 1, 50, 2000 and so on.
    Chart axes round their top up (``rounding_nice(87) == 100``),
    scale bars round their length down
    (``rounding_nice(870, steps=(1, 2, 5), down=True) == 500``). The
    power of ten is found exactly, not with a rounded ``log10``.

    Args:
        value: A positive, finite number.
        steps: Ascending mantissas, the first ``1``, all below ``10``.
        down: Round down instead of up.

    Returns:
        The nice number.

    Raises:
        TypeError: When ``value`` is not a number (``float()`` fails).
        ValueError: When ``value`` is not positive and finite, or the
            steps are not ascending numbers from 1 to below 10.
        OverflowError: When the nice number above ``value`` is larger
            than the largest float.

    Examples:
        >>> rounding_nice(87)
        100.0
        >>> rounding_nice(0.3)
        0.5
        >>> rounding_nice(870, steps=(1, 2, 5), down=True)
        500.0
    """
    number = types_to_finite_float(value, "value")
    if not number > 0:
        raise ValueError(f"value must be positive, not {value!r}")
    mantissas = [float(step) for step in steps]
    if (
        not mantissas
        or mantissas[0] != 1.0
        or mantissas[-1] >= 10.0
        or any(b <= a for a, b in zip(mantissas, mantissas[1:]))
    ):
        raise ValueError(
            f"steps must ascend from 1 to below 10, not {tuple(steps)!r}"
        )
    exponent = math.floor(math.log10(number))
    # log10 rounds near powers of ten: correct the exponent exactly.
    while _scaled(1.0, exponent) > number:
        exponent -= 1
    while _scaled(1.0, exponent + 1) <= number:
        exponent += 1
    candidates = [_scaled(step, exponent) for step in mantissas]
    if down:
        return max(c for c in candidates if c <= number)
    result = next(
        (c for c in candidates if c >= number), _scaled(1.0, exponent + 1)
    )
    if math.isinf(result):
        raise OverflowError(f"no nice number above {value!r} fits a float")
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["NICE_STEPS", "rounding_nice"]
