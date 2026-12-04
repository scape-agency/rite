# =============================================================================
# Docstring
# =============================================================================

"""
Clock Duration Formatter
========================

Write a length in seconds as ``m:ss`` or ``h:mm:ss``.

Examples
--------
>>> from rite.temporal.duration import duration_format_clock
>>> duration_format_clock(75)
'1:15'
>>> duration_format_clock(3725.5)
'1:02:06'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def duration_format_clock(seconds: Any, unknown: str = "") -> str:
    """
    Format a length in seconds as ``m:ss``, or ``h:mm:ss`` from an hour.

    Rounded half up to the second (12.5 s is ``0:13``); a negative length
    gets a minus sign in front. Milliseconds:
    ``duration_format_clock(ms / 1000)``.

    Args:
        seconds: The length: a number, numeric text, a ``Decimal`` or a
            ``timedelta``.
        unknown: The text for a value that is not a finite number
            (``None``, ``""``, NaN, a boolean, other text) or is absurdly
            large (10^25 seconds or more).

    Returns:
        The clock text, or ``unknown``.

    Examples:
        >>> duration_format_clock(12.5)
        '0:13'
        >>> duration_format_clock(-61)
        '-1:01'
        >>> duration_format_clock(None, unknown="-")
        '-'
    """
    if seconds is None or isinstance(seconds, bool):
        return unknown
    if isinstance(seconds, timedelta):
        amount = Decimal(seconds.days * 86400 + seconds.seconds) + Decimal(
            seconds.microseconds
        ).scaleb(-6)
    elif isinstance(seconds, Decimal):
        amount = seconds
    elif isinstance(seconds, (int, float, str)):
        text = seconds.strip() if isinstance(seconds, str) else repr(seconds)
        try:
            amount = Decimal(text)
        except InvalidOperation:
            return unknown
    else:
        return unknown
    if not amount.is_finite() or amount.adjusted() >= 25:
        return unknown

    total = int(amount.quantize(Decimal(1), rounding=ROUND_HALF_UP))
    hours, rest = divmod(abs(total), 3600)
    minutes, secs = divmod(rest, 60)
    body = (
        f"{hours}:{minutes:02d}:{secs:02d}"
        if hours
        else f"{minutes}:{secs:02d}"
    )
    return f"-{body}" if total < 0 else body


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["duration_format_clock"]
