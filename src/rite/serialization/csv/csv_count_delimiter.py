# =============================================================================
# Docstring
# =============================================================================

"""
CSV Count Delimiter Module
==========================

Pick the delimiter of a CSV text by counting the candidates in its first
line (the header).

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

_LINE_BREAK = re.compile(r"\r\n|\r|\n")

# =============================================================================
# Functions
# =============================================================================


def csv_count_delimiter(
    text: str,
    delimiters: str = ";,\t",
    default: str = ",",
) -> str:
    r"""
    Return the candidate delimiter used most in the first line of ``text``.

    Only the first line counts (a header seldom holds a delimiter inside
    quotes, data rows often do); a tie goes to the candidate listed first
    in ``delimiters``, and a line without any gives ``default``. Unlike
    :func:`csv_sniff_dialect` this always gives one of the candidates and
    never guesses from the data rows.

    Args:
        text: The CSV text, or just its first line (a leading byte order
            mark is ignored).
        delimiters: Candidate delimiters, in order of preference.
        default: The delimiter when the line holds no candidate.

    Returns:
        The delimiter.

    Examples:
        >>> csv_count_delimiter("naam;bedrag\n1,5;2\n")
        ';'
        >>> csv_count_delimiter("a\tb\tc")
        '\t'
        >>> csv_count_delimiter("header")
        ','

    """
    first = _LINE_BREAK.split(text.lstrip("\ufeff"), maxsplit=1)[0]
    best = default
    most = 0
    for delimiter in delimiters:
        count = first.count(delimiter)
        if count > most:
            best, most = delimiter, count
    return best


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_count_delimiter",
]
