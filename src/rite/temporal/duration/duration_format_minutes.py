# =============================================================================
# Docstring
# =============================================================================

"""
Minutes Formatter
=================

Write a number of minutes as hours and minutes: ``95`` is ``1 h 35 min``.

Examples
--------
>>> from rite.temporal.duration import duration_format_minutes
>>> duration_format_minutes(95)
'1 h 35 min'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# =============================================================================
# Functions
# =============================================================================


def duration_format_minutes(
    minutes: int | float | None, *, zero: str = ""
) -> str:
    """
    Format whole minutes as ``"1 h 35 min"``, ``"2 h"`` or ``"45 min"``.

    A fraction of a minute is cut. A negative number gets a minus sign
    in front (``"-1 h 5 min"``).

    Args:
        minutes: The number of minutes, or ``None``.
        zero: The text for ``None`` and zero (e.g. ``"0 min"``).

    Returns:
        The text.

    Raises:
        TypeError: For a boolean.
        ValueError: For NaN or an infinity.

    Examples:
        >>> duration_format_minutes(120)
        '2 h'
        >>> duration_format_minutes(45)
        '45 min'
        >>> duration_format_minutes(0, zero="0 min")
        '0 min'
        >>> duration_format_minutes(None)
        ''
    """
    if isinstance(minutes, bool):
        raise TypeError("minutes must be a number, not a bool")
    if minutes is None:
        return zero
    if not math.isfinite(minutes):
        raise ValueError(f"Cannot format non-finite minutes: {minutes!r}")
    whole = int(minutes)
    if whole == 0:
        return zero
    sign = "-" if whole < 0 else ""
    hours, rest = divmod(abs(whole), 60)
    if hours and rest:
        return f"{sign}{hours} h {rest} min"
    if hours:
        return f"{sign}{hours} h"
    return f"{sign}{rest} min"


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["duration_format_minutes"]
