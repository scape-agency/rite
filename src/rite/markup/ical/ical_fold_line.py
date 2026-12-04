# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Fold Line
===================

Fold an iCalendar (RFC 5545) or vCard (RFC 6350) content line at 75
octets.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Constants
# =============================================================================

#: The longest content line, line break left out (RFC 5545 3.1).
MAX_LINE_OCTETS: int = 75

# =============================================================================
# Functions
# =============================================================================


def ical_fold_line(line: str, limit: int = MAX_LINE_OCTETS) -> str:
    r"""
    Fold a content line so no physical line exceeds ``limit`` octets.

    Continuation lines start with a single space, which counts towards
    their limit; a multi-byte UTF-8 character is never split.

    Args:
        line: One unfolded content line (no line break).
        limit: The longest physical line in octets (at least 5, so a
            continuation always fits a space and a four-byte character).

    Returns:
        The line, its parts joined by CRLF and a space.

    Raises:
        ValueError: When ``limit`` is below 5.

    Example:
        >>> folded = ical_fold_line("DESCRIPTION:" + "x" * 70)
        >>> [len(part) for part in folded.split("\r\n")]
        [75, 8]
    """
    if limit < 5:
        raise ValueError(f"limit must be at least 5, not {limit}")
    if len(line.encode("utf-8")) <= limit:
        return line
    parts: list[str] = []
    current = ""
    size = 0
    for char in line:
        width = len(char.encode("utf-8"))
        if size + width > limit:
            parts.append(current)
            current = " "
            size = 1
        current += char
        size += width
    parts.append(current)
    return "\r\n".join(parts)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "MAX_LINE_OCTETS",
    "ical_fold_line",
]
