# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Unfold Lines
======================

Split iCalendar or vCard text into content lines, joining folded
continuation lines (RFC 5545 section 3.1, RFC 6350 section 3.2).

Examples
--------
>>> from rite.markup.ical import ical_unfold_lines
>>> ical_unfold_lines("SUMMARY:Long\\r\\n  title\\r\\nEND:VEVENT\\r\\n")
['SUMMARY:Long title', 'END:VEVENT']

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def ical_unfold_lines(text: str) -> list[str]:
    r"""
    Return the content lines of ``text`` with folded lines joined.

    Line breaks may be CRLF, CR or LF (files are often saved with the
    wrong one). A line that starts with a space or a tab continues the
    line before it: that one character is removed and the rest appended
    (the inverse of :func:`ical_fold_line`). Empty lines are dropped; a
    continuation line at the very start has nothing to join and is kept
    as it is.

    Args:
        text: The iCalendar or vCard text.

    Returns:
        The unfolded content lines, without line breaks.

    Examples:
        >>> ical_unfold_lines("DESCRIPTION:a\n\tb\nc\n")
        ['DESCRIPTION:ab', 'c']
        >>> ical_unfold_lines("A:1\r\rB:2")
        ['A:1', 'B:2']
    """
    lines: list[str] = []
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if raw[:1] in (" ", "\t") and lines:
            lines[-1] += raw[1:]
        elif raw:
            lines.append(raw)
    return lines


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "ical_unfold_lines",
]
