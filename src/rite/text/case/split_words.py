# =============================================================================
# Docstring
# =============================================================================

"""
Split Words
===========

Split text or an identifier into words, the base of the case conversions.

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

#: A run of letters and digits (any script).
_RUN = re.compile(r"[^\W_]+")

# =============================================================================
# Functions
# =============================================================================


def split_words(text: str) -> list[str]:
    """
    Split ``text`` into its words, keeping their case.

    Anything that is not a letter or digit separates words (spaces,
    underscores, hyphens, dots, punctuation), and so do case changes
    inside a run: ``camelCase`` → ``camel``, ``Case``; an acronym ends
    before the capital that starts the next word (``HTTPServer`` →
    ``HTTP``, ``Server``); a capital after a digit starts a word
    (``ID2Name`` → ``ID2``, ``Name``). Letters of every script count, so
    ``café`` stays one word.

    Args:
        text: The text or identifier.

    Returns:
        The words, in order.

    Example:
        >>> split_words("getHTTPResponse")
        ['get', 'HTTP', 'Response']
        >>> split_words("café au_lait")
        ['café', 'au', 'lait']
        >>> split_words("userID2Name")
        ['user', 'ID2', 'Name']
    """
    words: list[str] = []
    for match in _RUN.finditer(text):
        run = match.group(0)
        start = 0
        for index in range(1, len(run)):
            before, char = run[index - 1], run[index]
            if not char.isupper():
                continue
            after = run[index + 1] if index + 1 < len(run) else ""
            if (
                before.islower()
                or before.isdigit()
                or (before.isupper() and after.islower())
            ):
                words.append(run[start:index])
                start = index
        words.append(run[start:])
    return words


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "split_words",
]
