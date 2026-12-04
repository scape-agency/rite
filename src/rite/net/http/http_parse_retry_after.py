# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Parse Retry-After
======================

Seconds to wait from a ``Retry-After`` header (seconds or an HTTP date).

Examples
--------
>>> from rite.net.http import http_parse_retry_after
>>> http_parse_retry_after("120")
120.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from typing import Any

# Import | Local Modules
from .http_date_parse import http_date_parse

# =============================================================================
# Functions
# =============================================================================


def http_parse_retry_after(
    value: Any,
    *,
    now: datetime | None = None,
    default: float = 0.0,
) -> float:
    """
    Return the seconds to wait from a ``Retry-After`` value.

    The value is either a whole number of seconds (ASCII digits only) or
    an HTTP date; a date in the past gives ``0.0``.

    Args:
        value: The header value (``None``, blank and non-text give
            ``default``).
        now: The current moment (aware, or naive = UTC); defaults to now.
        default: Returned when the value is unreadable.

    Returns:
        The seconds to wait (never negative).

    Example:
        >>> from datetime import datetime, timezone
        >>> http_parse_retry_after(
        ...     "Fri, 04 Dec 2026 12:01:00 GMT",
        ...     now=datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc),
        ... )
        60.0
        >>> http_parse_retry_after("soon")
        0.0
    """
    if not isinstance(value, str):
        return default
    text = value.strip()
    if not text:
        return default
    if text.isascii() and text.isdigit():
        return float(text)
    when = http_date_parse(text)
    if when is None:
        return default
    current = now if now is not None else datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    return max(0.0, (when - current).total_seconds())


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_parse_retry_after"]
