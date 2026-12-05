# =============================================================================
# Docstring
# =============================================================================

"""
Types To Finite Float Module
============================

Convert a value to a float, refusing NaN, infinities and overflow.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def types_to_finite_float(
    value: Any,
    what: str = "",
    *,
    error: type[Exception] = ValueError,
) -> float:
    """
    Return ``float(value)``, raising when it is not a finite number.

    Unlike :func:`types_to_float` there is no default: NaN, ``±inf`` and
    an ``int`` too large for a float raise ``error`` with a message that
    names ``what``. A value ``float()`` cannot read at all raises what
    ``float()`` raises (``ValueError`` for ``"abc"``, ``TypeError`` for
    ``None``), whatever ``error`` is.

    Args:
        value: The number (anything ``float()`` takes).
        what: What the number is, put before the message (``"width: "``).
        error: The exception class raised for a number that is not
            finite; it is called with the message.

    Returns:
        The finite float.

    Raises:
        ValueError: (or ``error``) For NaN, an infinity or overflow:
            ``"number too large (…)"`` or ``"expected a finite number,
            got …"``.

    Examples:
        >>> types_to_finite_float("1.5")
        1.5
        >>> types_to_finite_float(float("nan"), "width")
        Traceback (most recent call last):
        ...
        ValueError: width: expected a finite number, got nan
    """
    where = f"{what}: " if what else ""
    try:
        number = float(value)
    except OverflowError:
        raise error(f"{where}number too large ({str(value)[:20]}…)") from None
    if not math.isfinite(number):
        raise error(f"{where}expected a finite number, got {value!r}")
    return number


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["types_to_finite_float"]
