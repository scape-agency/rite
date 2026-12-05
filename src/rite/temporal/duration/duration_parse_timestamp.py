# =============================================================================
# Docstring
# =============================================================================

"""
Duration Parse Timestamp
========================

Read a media timestamp (``[hh:]mm:ss[.mmm]``, WebVTT and SubRip).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_STAMP = re.compile(
    r"(?:([0-9]+):)?([0-9]{1,2}):([0-9]{1,2})(?:[.,]([0-9]{1,3}))?"
)

# =============================================================================
# Functions
# =============================================================================


def duration_parse_timestamp(value: Any) -> float | None:
    """
    Return a ``[hh:]mm:ss[.,]mmm`` timestamp in seconds.

    The cue timestamps of WebVTT (``01:02.500``, ``1:01:02.500``) and
    SubRip (``01:01:02,500``): optional hours (any number of digits),
    minutes and seconds of one or two digits up to 59, and an
    optional fraction of one to three digits after a dot or a comma
    (milliseconds; ``.5`` is half a second). Surrounding white space
    is ignored. Unlike ``duration_parse``, two fields are minutes and
    seconds, not hours and minutes.

    Args:
        value: The timestamp (anything that is not a string gives
            ``None``).

    Returns:
        The time in seconds, or ``None`` when ``value`` is not one.

    Examples:
        >>> duration_parse_timestamp("01:02.500")
        62.5
        >>> duration_parse_timestamp("1:00:00,250")
        3600.25
        >>> duration_parse_timestamp("00:75.000") is None
        True
    """
    if not isinstance(value, str):
        return None
    match = _STAMP.fullmatch(value.strip())
    if match is None:
        return None
    hours, minutes, seconds, fraction = match.groups()
    if int(minutes) > 59 or int(seconds) > 59:
        return None
    millis = int((fraction or "0").ljust(3, "0"))
    whole = int(hours or 0) * 3600 + int(minutes) * 60 + int(seconds)
    return whole + millis / 1000


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["duration_parse_timestamp"]
