# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Escape Text
=====================

Escape a TEXT value for iCalendar (RFC 5545) or vCard (RFC 6350).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def ical_escape_text(value: Any) -> str:
    r"""
    Escape backslashes, semicolons, commas and line breaks.

    RFC 5545 section 3.3.11 (iCalendar TEXT) and RFC 6350 section 3.4
    (vCard values) escape the same way: ``\`` → ``\\``, ``;`` → ``\;``,
    ``,`` → ``\,``, and every line break (CRLF, LF or a lone CR, which
    would also end the content line) → ``\n``. The result is safe on one
    content line (fold it with ``ical_fold_line``). ``None`` gives ``""``;
    anything else is read with ``str()``.

    Args:
        value: The raw text.

    Returns:
        The escaped text.

    Example:
        >>> print(ical_escape_text("Room 1; floor 2, east\nBring a pen"))
        Room 1\; floor 2\, east\nBring a pen
    """
    text = "" if value is None else str(value)
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\\n")
        .replace("\n", "\\n")
        .replace("\r", "\\n")
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["ical_escape_text"]
