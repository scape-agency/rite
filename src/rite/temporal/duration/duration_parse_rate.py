# =============================================================================
# Docstring
# =============================================================================

"""
Duration Parse Rate
===================

Read a rate limit such as ``"100/hour"``.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

#: The period names and their length in seconds.
_PERIODS: dict[str, int] = {
    "s": 1,
    "sec": 1,
    "secs": 1,
    "second": 1,
    "seconds": 1,
    "m": 60,
    "min": 60,
    "mins": 60,
    "minute": 60,
    "minutes": 60,
    "h": 3600,
    "hr": 3600,
    "hrs": 3600,
    "hour": 3600,
    "hours": 3600,
    "d": 86400,
    "day": 86400,
    "days": 86400,
}

#: ``<count>/<period>``: ASCII digits only, a name or whole seconds.
_RATE = re.compile(
    r"\s*([0-9]{1,18})\s*/\s*([A-Za-z]{1,7}|[0-9]{1,18})\s*", re.ASCII
)

# =============================================================================
# Functions
# =============================================================================


def duration_parse_rate(rate: str | None) -> tuple[int, int] | None:
    """
    Return a ``"<count>/<period>"`` rate as ``(count, seconds)``.

    The period is a name (``s``, ``sec``, ``second``, ``m``, ``min``,
    ``minute``, ``h``, ``hr``, ``hour``, ``d``, ``day``, plurals too,
    any case) or a whole number of seconds (``"100/30"``). The count
    may be ``0`` (deny everything, as Django REST framework reads
    it). Everything else raises: a typo must not switch a limit off
    or pick a period by its first letter. Only ASCII digits count
    (``"٥/h"`` is refused), and the count and a numeric period have
    at most 18 digits.

    Args:
        rate: The rate; ``None`` or a blank string means no limit.

    Returns:
        ``(count, seconds)``, or ``None`` when no limit applies.

    Raises:
        TypeError: When ``rate`` is not a string or ``None``.
        ValueError: For any other text, a negative count or a period
            of ``0`` seconds.

    Examples:
        >>> duration_parse_rate("100/hour")
        (100, 3600)
        >>> duration_parse_rate("5 / M")
        (5, 60)
        >>> duration_parse_rate("10/30")
        (10, 30)
        >>> duration_parse_rate("") is None
        True
    """
    if rate is None:
        return None
    if not isinstance(rate, str):
        raise TypeError(f"a rate is a string, not {rate!r}")
    if not rate.strip():
        return None
    match = _RATE.fullmatch(rate)
    if match is None:
        raise ValueError(
            f"invalid rate {rate!r}; expected '<count>/<period>', "
            "e.g. '100/hour' or '5/m'"
        )
    count, period = match.groups()
    if period.isdigit():
        seconds = int(period)
        if seconds == 0:
            raise ValueError(f"invalid rate {rate!r}: the period is 0")
    else:
        found = _PERIODS.get(period.lower())
        if found is None:
            raise ValueError(f"invalid rate {rate!r}: unknown period")
        seconds = found
    return int(count), seconds


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["duration_parse_rate"]
