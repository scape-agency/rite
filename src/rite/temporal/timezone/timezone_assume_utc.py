# =============================================================================
# Docstring
# =============================================================================

"""
Timezone Assume UTC
===================

Read a naive datetime as UTC; leave an aware one as it is.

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


def timezone_assume_utc(value: _Value) -> _Value:
    """
    Return ``value`` with UTC attached when it is naive.

    For datetimes from a source that stores UTC without an offset (a
    database with ``USE_TZ = False``, a log line, an old API), so they
    can be compared with aware ones. An aware datetime is returned
    unchanged (not converted; see ``timezone_as_utc_instant``), and
    so is ``None``. A datetime whose ``tzinfo`` gives no offset counts
    as naive, as Python treats it.

    Args:
        value: A datetime, or ``None``.

    Returns:
        The aware datetime, or ``None``.

    Examples:
        >>> from datetime import datetime
        >>> timezone_assume_utc(datetime(2026, 1, 2, 3, 4))
        datetime.datetime(2026, 1, 2, 3, 4, tzinfo=datetime.timezone.utc)
        >>> timezone_assume_utc(None) is None
        True
    """
    if value is None or value.utcoffset() is not None:
        return value
    return cast(_Value, value.replace(tzinfo=timezone.utc))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["timezone_assume_utc"]
