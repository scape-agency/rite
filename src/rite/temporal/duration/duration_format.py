# =============================================================================
# Docstring
# =============================================================================

"""
Duration Formatter
==================

Write a timedelta as English words, unit letters, a clock or decimal hours.

Examples
--------
>>> from datetime import timedelta
>>> from rite.temporal.duration import duration_format
>>> duration_format(timedelta(hours=2, minutes=30))
'2 hours 30 minutes'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal

# =============================================================================
# Types
# =============================================================================

#: The output styles of :func:`duration_format`.
Style = Literal["long", "short", "colon", "decimal"]

# =============================================================================
# Functions
# =============================================================================


def _plural(amount: int, word: str) -> str:
    """``1 hour``, ``2 hours``."""
    return f"{amount} {word}{'' if amount == 1 else 's'}"


def duration_format(duration: timedelta, style: Style = "long") -> str:
    """
    Format a timedelta as a human-readable string.

    Whole seconds count (the fraction is cut). Hours are not folded into
    days (``25 hours``); seconds are left out from an hour on.

    Args:
        duration: The duration.
        style: ``"long"`` (``"2 hours 30 minutes"``), ``"short"``
            (``"2h 30m"``), ``"colon"`` (``"02:30:00"``, hours always
            present) or ``"decimal"`` (hours rounded half up to two
            places, ``"2.50"``).

    Returns:
        The text; a negative duration gets a leading minus sign.

    Raises:
        ValueError: For an unknown style.

    Examples:
        >>> duration_format(timedelta(hours=2, minutes=30), "short")
        '2h 30m'
        >>> duration_format(timedelta(hours=2, minutes=30), "colon")
        '02:30:00'
        >>> duration_format(timedelta(hours=2, minutes=30), "decimal")
        '2.50'
        >>> duration_format(timedelta(hours=-1, minutes=-15))
        '-1 hour 15 minutes'
    """
    total = int(duration.total_seconds())
    sign = "-" if total < 0 else ""
    total = abs(total)
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)

    if style in ("long", "short"):
        long = style == "long"
        parts: list[str] = []
        if hours:
            parts.append(_plural(hours, "hour") if long else f"{hours}h")
        if minutes:
            parts.append(_plural(minutes, "minute") if long else f"{minutes}m")
        if seconds and not hours:
            parts.append(_plural(seconds, "second") if long else f"{seconds}s")
        if not parts:
            return "0 minutes" if long else "0m"
        return sign + " ".join(parts)

    if style == "colon":
        return f"{sign}{hours:02d}:{minutes:02d}:{seconds:02d}"

    if style == "decimal":
        # Exact decimal division: 54 s is exactly 0.015 h and prints 0.02.
        decimal_hours = (Decimal(total) / Decimal(3600)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        # A negative duration that rounds to zero prints "0.00".
        return f"{sign if decimal_hours else ''}{decimal_hours}"

    raise ValueError(f"Unknown style: {style!r}")


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["Style", "duration_format"]
