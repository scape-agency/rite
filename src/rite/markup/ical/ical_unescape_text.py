# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Unescape Text
=======================

Read an escaped iCalendar (RFC 5545) or vCard (RFC 6350) TEXT value.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

_ESCAPE = re.compile(r"\\([\\;,:nN])")

_MEANING: dict[str, str] = {
    "\\": "\\",
    ";": ";",
    ",": ",",
    ":": ":",
    "n": "\n",
    "N": "\n",
}

# =============================================================================
# Functions
# =============================================================================


def ical_unescape_text(value: str) -> str:
    r"""
    Undo ``ical_escape_text``: ``\\``, ``\;``, ``\,``, ``\:`` and ``\n``
    or ``\N`` (a line break).

    The text is read in one pass, so an escaped backslash before an ``n``
    (``\\n``) stays a backslash and an ``n`` instead of becoming a line
    break, as chained ``str.replace`` calls would make it. A backslash
    before any other character is kept as it is.

    Args:
        value: The escaped value (unfolded).

    Returns:
        The text.

    Example:
        >>> print(ical_unescape_text(r"a\, b\nc"))
        a, b
        c
        >>> print(ical_unescape_text(r"C:\\new"))
        C:\new
    """
    return _ESCAPE.sub(lambda match: _MEANING[match.group(1)], value)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["ical_unescape_text"]
