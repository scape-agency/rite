# =============================================================================
# Docstring
# =============================================================================

"""
Text Find Excerpt Module
========================

Find where a quoted excerpt sits in a text, forgiving case and white
space, skipping places already taken.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Collection
import re

# =============================================================================
# Functions
# =============================================================================


def text_find_excerpt(
    text: str,
    excerpt: str,
    taken: Collection[tuple[int, int]] | None = None,
) -> tuple[int, int]:
    """
    Return ``(start, end)`` of ``excerpt`` in ``text``, or ``(-1, -1)``.

    Tried in order, each time taking the first place not in ``taken``:
    the exact excerpt; the excerpt ignoring case; and, for an excerpt of
    several words, the words with any run of white space between them
    (ignoring case). Use ``taken`` to place the same excerpt quoted twice
    at its second occurrence (for example a model citing a document).

    Args:
        text: The text searched.
        excerpt: The excerpt.
        taken: Spans already used.

    Returns:
        The span (``text[start:end]`` is the match), or ``(-1, -1)``
        when the excerpt is empty or not found.

    Examples:
        >>> text_find_excerpt("Hello big   World", "big world")
        (6, 17)
        >>> text_find_excerpt("a b a b", "a b", {(0, 3)})
        (4, 7)
        >>> text_find_excerpt("abc", "x")
        (-1, -1)
    """
    taken = taken or set()
    if not excerpt or not text:
        return -1, -1
    for haystack, needle in ((text, excerpt), (text.lower(), excerpt.lower())):
        start = haystack.find(needle)
        while start != -1:
            span = (start, start + len(needle))
            if span not in taken:
                return span
            start = haystack.find(needle, start + 1)
    words = excerpt.split()
    if len(words) > 1:
        pattern = r"\s+".join(re.escape(word) for word in words)
        for match in re.finditer(pattern, text, re.IGNORECASE):
            if match.span() not in taken:
                return match.span()
    return -1, -1


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_find_excerpt"]
