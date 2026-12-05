# =============================================================================
# Docstring
# =============================================================================

"""
Timezone To Naive UTC
=====================

Convert an aware datetime to UTC and drop the offset.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from typing import cast, TypeVar

# =============================================================================
# Types
# =============================================================================

_Value = TypeVar("_Value", bound=datetime | None)

# =============================================================================
# Functions
# =============================================================================


def timezone_to_naive_utc(value: _Value) -> _Value:
    """
    Return ``value`` as a naive datetime in UTC.

    An aware datetime is converted to UTC and its ``tzinfo`` dropped,
    for columns and libraries that only take naive values (SQLite,
    Neo4j's local datetime, ``USE_TZ = False``). A naive datetime is
    taken to be UTC already and returned unchanged, and so is
    ``None``.

    Args:
        value: A datetime, or ``None``.

    Returns:
        The naive UTC datetime, or ``None``.

    Examples:
        >>> from datetime import datetime, timedelta, timezone
        >>> cet = timezone(timedelta(hours=1))
        >>> timezone_to_naive_utc(datetime(2026, 1, 2, 13, 0, tzinfo=cet))
        datetime.datetime(2026, 1, 2, 12, 0)
    """
    if value is None or value.utcoffset() is None:
        return value
    utc = value.astimezone(timezone.utc)
    return cast(_Value, utc.replace(tzinfo=None))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["timezone_to_naive_utc"]
