# =============================================================================
# Docstring
# =============================================================================

"""
DateTime To Timestamp
=====================

Convert datetime to UNIX timestamp.

Examples
--------
>>> from rite.temporal.datetime import datetime_to_timestamp
>>> from datetime import datetime
>>> datetime_to_timestamp(datetime(2024, 12, 27))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
import math
from typing import Literal, overload

# =============================================================================
# Functions
# =============================================================================


@overload
def datetime_to_timestamp(
    dt: datetime,
    *,
    naive: Literal["utc", "local"] = ...,
    as_float: Literal[False] = ...,
) -> int: ...


@overload
def datetime_to_timestamp(
    dt: datetime,
    *,
    naive: Literal["utc", "local"] = ...,
    as_float: Literal[True],
) -> float: ...


def datetime_to_timestamp(
    dt: datetime,
    *,
    naive: Literal["utc", "local"] = "utc",
    as_float: bool = False,
) -> int | float:
    """
    Convert datetime to UNIX timestamp.

    Args:
        dt: Datetime object.
        naive: How to read a naive ``dt``: ``"utc"`` (default, the same
            on every host, like ``calendar.timegm``) or ``"local"`` (the
            host's timezone, like ``datetime.timestamp``).
        as_float: Return float seconds with the fraction instead of whole
            seconds.

    Returns:
        Seconds since the epoch: an int floored to the second (so
        ``1969-12-31T23:59:59.5Z`` is ``-1``), or a float.

    Raises:
        ValueError: For an unknown ``naive`` mode.

    Examples:
        >>> from datetime import datetime, timezone
        >>> datetime_to_timestamp(datetime(1970, 1, 1, tzinfo=timezone.utc))
        0
        >>> datetime_to_timestamp(datetime(1970, 1, 1, 0, 0, 1, 500000))
        1
        >>> datetime_to_timestamp(
        ...     datetime(1970, 1, 1, 0, 0, 1, 500000), as_float=True
        ... )
        1.5
    """
    if dt.tzinfo is None or dt.utcoffset() is None:
        if naive == "utc":
            dt = dt.replace(tzinfo=timezone.utc)
        elif naive != "local":
            raise ValueError(f"naive must be 'utc' or 'local', not {naive!r}")
    seconds = dt.timestamp()
    return seconds if as_float else math.floor(seconds)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["datetime_to_timestamp"]
