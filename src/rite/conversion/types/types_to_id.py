# =============================================================================
# Docstring
# =============================================================================

"""
Identifier Conversion
=====================

Read an untrusted value as a non-negative database identifier.

Examples
--------
>>> from rite.conversion.types import types_to_id
>>> types_to_id("42")
42
>>> types_to_id("4²") is None
True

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

#: The largest value a signed 64-bit (PostgreSQL ``bigint``) column holds.
INT64_MAX: int = 2**63 - 1

#: One to nineteen ASCII digits: enough for :data:`INT64_MAX`, no more.
_DIGITS: re.Pattern[str] = re.compile(r"[0-9]{1,19}")

# =============================================================================
# Functions
# =============================================================================


def types_to_id(value: Any, *, maximum: int = INT64_MAX) -> int | None:
    """
    Return ``value`` as an integer from 0 to ``maximum``, else ``None``.

    Accepts an ``int`` (not a ``bool``) or a string of one to nineteen
    ASCII digits, with no sign, whitespace, underscore or decimal point.
    ``str.isdigit`` and ``int()`` accept characters such as ``"²"``,
    Arabic-Indic digits or ``"1_000"``, and huge numbers overflow
    database integer columns; this fails closed, so callers can turn
    ``None`` into a 400 or 404 instead of a server error.

    Args:
        value: The untrusted value (a path segment, query parameter,
            token claim, ...).
        maximum: The largest accepted value (default: int64 max).

    Returns:
        The identifier, or ``None``.

    Examples:
        >>> types_to_id("42"), types_to_id(7)
        (42, 7)
        >>> types_to_id(True) is None, types_to_id(-1) is None
        (True, True)
        >>> types_to_id(" 42") is None, types_to_id("1_000") is None
        (True, True)
        >>> types_to_id("9223372036854775808") is None
        True
    """
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        number = int(value)
    elif isinstance(value, str) and _DIGITS.fullmatch(value):
        number = int(value)
    else:
        return None
    return number if 0 <= number <= maximum else None


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["INT64_MAX", "types_to_id"]
