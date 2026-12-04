# =============================================================================
# Docstring
# =============================================================================

"""
Format Human Readable
======================

Format datetime to human-readable string.

Examples
--------
>>> from rite.temporal.formatting import format_human_readable
>>> from datetime import datetime
>>> format_human_readable(datetime(2024, 12, 27, 15, 30))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime

# =============================================================================
# Constants
# =============================================================================

_MONTHS: tuple[str, ...] = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)

# =============================================================================
# Functions
# =============================================================================


def format_human_readable(dt: datetime) -> str:
    """
    Format datetime to a human-readable English string.

    The month names and AM/PM are always English: unlike ``strftime``'s
    ``%B`` and ``%p`` the result does not depend on the host locale.
    Day and hour carry no leading zero.

    Args:
        dt: Datetime object (its own wall-clock time is written).

    Returns:
        Text like ``"December 27, 2024 at 3:30 PM"``.

    Examples:
        >>> from datetime import datetime
        >>> format_human_readable(datetime(2024, 12, 27, 15, 30))
        'December 27, 2024 at 3:30 PM'
        >>> format_human_readable(datetime(2024, 3, 5, 0, 5))
        'March 5, 2024 at 12:05 AM'
    """
    hour = dt.hour % 12 or 12
    meridiem = "AM" if dt.hour < 12 else "PM"
    return (
        f"{_MONTHS[dt.month - 1]} {dt.day}, {dt.year} "
        f"at {hour}:{dt.minute:02d} {meridiem}"
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_human_readable"]
