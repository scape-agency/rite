# =============================================================================
# Docstring
# =============================================================================

"""
Clamp a Date Range
==================

Keep a ``since`` .. ``until`` period in order, within bounds and below a
maximum length.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.range import range_clamp_dates
>>> range_clamp_dates(date(2024, 3, 1), date(2024, 1, 1))
(datetime.date(2024, 1, 1), datetime.date(2024, 3, 1))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, timedelta

# =============================================================================
# Functions
# =============================================================================


def range_clamp_dates(
    since: date,
    until: date,
    *,
    minimum: date | None = None,
    maximum: date | None = None,
    max_days: int | None = None,
    swap: bool = True,
) -> tuple[date, date]:
    """
    Return ``(since, until)`` kept within ``minimum`` .. ``maximum``.

    Steps, in order: swap a reversed pair (with ``swap``), clamp both
    ends into the bounds, then shorten the period to at most
    ``max_days`` days (both ends counted) by moving ``since`` forward;
    the end is kept.

    Args:
        since: The first day.
        until: The last day.
        minimum: Earliest allowed day.
        maximum: Latest allowed day.
        max_days: Longest allowed period in days (at least 1).
        swap: Put a reversed pair in order first. Without it a reversed
            pair is only clamped.

    Returns:
        The clamped ``(since, until)``.

    Raises:
        ValueError: When ``minimum`` is after ``maximum`` or ``max_days``
            is below 1.

    Examples:
        >>> range_clamp_dates(
        ...     date(2020, 1, 1), date(2024, 6, 30), minimum=date(2023, 1, 1)
        ... )
        (datetime.date(2023, 1, 1), datetime.date(2024, 6, 30))
        >>> range_clamp_dates(date(2024, 1, 1), date(2024, 12, 31), max_days=7)
        (datetime.date(2024, 12, 25), datetime.date(2024, 12, 31))
    """
    if minimum is not None and maximum is not None and minimum > maximum:
        raise ValueError(f"minimum {minimum} is after maximum {maximum}")
    if max_days is not None and max_days < 1:
        raise ValueError(f"max_days must be at least 1, not {max_days}")

    if swap and since > until:
        since, until = until, since

    if minimum is not None:
        since, until = max(since, minimum), max(until, minimum)
    if maximum is not None:
        since, until = min(since, maximum), min(until, maximum)

    if max_days is not None and (until - since).days >= max_days:
        since = until - timedelta(days=max_days - 1)
    return since, until


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["range_clamp_dates"]
