# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Date Parse
===============

Parse an HTTP date (``If-Modified-Since``, ``Retry-After``, …).

Examples
--------
>>> from rite.net.http import http_date_parse
>>> http_date_parse("Sun, 06 Nov 1994 08:49:37 GMT")
datetime.datetime(1994, 11, 6, 8, 49, 37, tzinfo=datetime.timezone.utc)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def http_date_parse(value: Any) -> datetime | None:
    """
    Parse an HTTP date into an aware UTC :class:`~datetime.datetime`.

    Accepts the IMF-fixdate form and the other RFC 2822 spellings
    ``email.utils`` reads; a date without a zone (``-0000``) is UTC.

    Args:
        value: The header value (``None``, blank and non-text give
            ``None``).

    Returns:
        The moment in UTC, or ``None`` when the value is not a date (or
        lies outside the ``datetime`` range once made UTC).

    Example:
        >>> http_date_parse("Sun, 06 Nov 1994 10:49:37 +0200").hour
        8
        >>> http_date_parse("soon") is None
        True
    """
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        when = parsedate_to_datetime(value.strip())
        if when.tzinfo is None:
            return when.replace(tzinfo=timezone.utc)
        return when.astimezone(timezone.utc)
    except (TypeError, ValueError, IndexError, OverflowError):
        return None


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_date_parse"]
