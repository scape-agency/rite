# =============================================================================
# Docstring
# =============================================================================

"""
Compact Duration Formatter
==========================

Write a length in seconds with unit letters: ``1d 2h 3m 4s``.

Examples
--------
>>> from rite.temporal.duration import duration_format_compact
>>> duration_format_compact(3661)
'1h 1m 1s'
>>> duration_format_compact(45.5)
'45.5s'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta
import math

# =============================================================================
# Functions
# =============================================================================


def duration_format_compact(
    seconds: float | timedelta,
    *,
    show_seconds: bool = True,
) -> str:
    """
    Format a length in seconds as ``"1d 2h 3m 4s"``, zero parts left out.

    With ``show_seconds`` (default), less than a minute is written with
    one decimal (``"45.5s"``) and longer lengths end in whole seconds.
    Without it, seconds are floored away (``"5d 3h 42m"``, an uptime) and
    less than a minute is ``"0m"``. A negative length (a clock step back)
    counts as zero.

    Args:
        seconds: The length in seconds, or a ``timedelta``.
        show_seconds: Write the seconds part.

    Returns:
        The compact text.

    Raises:
        ValueError: For NaN or an infinity.

    Examples:
        >>> duration_format_compact(90000)
        '1d 1h'
        >>> duration_format_compact(3600)
        '1h'
        >>> duration_format_compact(59.99)
        '1m'
        >>> duration_format_compact(3725, show_seconds=False)
        '1h 2m'
        >>> duration_format_compact(30, show_seconds=False)
        '0m'
    """
    if isinstance(seconds, timedelta):
        seconds = seconds.total_seconds()
    if not math.isfinite(seconds):
        raise ValueError(f"Cannot format a non-finite duration: {seconds!r}")
    seconds = max(seconds, 0.0)

    # Values in [59.95, 60) would print as "60.0s" with one decimal.
    if show_seconds and seconds < 59.95:
        return f"{seconds:.1f}s"

    whole = max(int(seconds), 60) if show_seconds else int(seconds)
    minutes, secs = divmod(whole, 60)
    hours, mins = divmod(minutes, 60)
    days, hrs = divmod(hours, 24)

    parts: list[str] = []
    if days:
        parts.append(f"{days}d")
    if hrs:
        parts.append(f"{hrs}h")
    if mins:
        parts.append(f"{mins}m")
    if secs and show_seconds:
        parts.append(f"{secs}s")
    return " ".join(parts) or "0m"


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["duration_format_compact"]
