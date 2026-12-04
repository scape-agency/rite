# =============================================================================
# Docstring
# =============================================================================

"""
Business Days Between
=====================

Count the business days between two dates.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_business_days_between
>>> calendar_business_days_between(date(2024, 1, 1), date(2024, 1, 5))
4

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
from datetime import date, timedelta

# Import | Local Modules
from ._business_day import as_date, business_day_predicate, WEEKEND

# =============================================================================
# Functions
# =============================================================================


def calendar_business_days_between(
    start: date,
    end: date,
    holidays: Iterable[date] | None = None,
    weekend: Iterable[int] = WEEKEND,
    *,
    is_business_day: Callable[[date], bool] | None = None,
    inclusive: bool = False,
) -> int:
    """
    Return the number of business days from ``start`` to ``end``.

    By default ``start`` is excluded and ``end`` included, in both
    directions, and the count is signed: for ``end >= start`` it counts
    the business days in ``(start, end]``, for ``end < start`` it is
    minus the count in ``[end, start)``. That makes it the inverse of
    :func:`calendar_add_business_days`. Monday to Friday of one week is
    4; Friday to the next Monday is 1; Monday back to Friday is -1.

    With ``inclusive`` both ends count and the result is never negative:
    the business days in ``[start, end]`` (0 when ``end`` is before
    ``start``); Monday to Friday is 5.

    Args:
        start: The first date. Datetimes count as their date.
        end: The last date.
        holidays: Dates that are not business days.
        weekend: Weekday numbers (Monday=0) that are not business days.
        is_business_day: A predicate that replaces ``holidays`` and
            ``weekend``.
        inclusive: Count both ends (an inclusive range count).

    Returns:
        The count.

    Raises:
        ValueError: When ``weekend`` is invalid.

    Examples:
        >>> calendar_business_days_between(date(2024, 1, 8), date(2024, 1, 5))
        -1
        >>> calendar_business_days_between(
        ...     date(2024, 1, 1), date(2024, 1, 7), inclusive=True
        ... )
        5
    """
    test = business_day_predicate(holidays, weekend, is_business_day)
    first, last = as_date(start), as_date(end)
    one = timedelta(days=1)
    if not inclusive and first == last:
        return 0
    if inclusive:
        sign, low, high = 1, first, last
    elif last >= first:
        sign, low, high = 1, first + one, last
    else:
        sign, low, high = -1, last, first - one
    count = 0
    current = low
    while current <= high:
        if test(current):
            count += 1
        if current == high:
            break
        current += one
    return sign * count


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_business_days_between"]
