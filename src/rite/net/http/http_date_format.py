# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Date Format
================

Format a moment as an HTTP date (IMF-fixdate, RFC 9110).

Examples
--------
>>> from datetime import datetime, timezone
>>> from rite.net.http import http_date_format
>>> http_date_format(datetime(1994, 11, 6, 8, 49, 37, tzinfo=timezone.utc))
'Sun, 06 Nov 1994 08:49:37 GMT'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from email.utils import format_datetime
import math
import time

# =============================================================================
# Functions
# =============================================================================


def http_date_format(when: datetime | float | int | None = None) -> str:
    """
    Return ``when`` as ``Sun, 06 Nov 1994 08:49:37 GMT``.

    Locale-independent (unlike ``strftime``). A naive datetime is taken
    as UTC (HTTP dates are always GMT); an aware one is converted.

    Args:
        when: A datetime, a Unix timestamp, or ``None`` for now.

    Returns:
        The IMF-fixdate string.

    Raises:
        ValueError: ``when`` is NaN, infinite or out of range.
        TypeError: ``when`` is not a datetime or a number.

    Example:
        >>> http_date_format(0)
        'Thu, 01 Jan 1970 00:00:00 GMT'
        >>> http_date_format(datetime(2026, 12, 4, 12, 0))
        'Fri, 04 Dec 2026 12:00:00 GMT'
    """
    if when is None:
        when = time.time()
    if isinstance(when, bool):
        raise TypeError("when must be a datetime or a number, not bool")
    if isinstance(when, (int, float)):
        if not math.isfinite(when):
            raise ValueError("when must be finite")
        try:
            moment = datetime.fromtimestamp(when, tz=timezone.utc)
        except (OverflowError, OSError) as error:
            raise ValueError(f"timestamp out of range: {when!r}") from error
    elif isinstance(when, datetime):
        if when.tzinfo is None:
            moment = when.replace(tzinfo=timezone.utc)
        else:
            moment = when.astimezone(timezone.utc)
    else:
        raise TypeError("when must be a datetime or a number")
    return format_datetime(moment.replace(microsecond=0), usegmt=True)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_date_format"]
