# =============================================================================
# Docstring
# =============================================================================

"""
Text Levenshtein
================

The edit distance between two texts.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def text_levenshtein(a: str, b: str) -> int:
    """
    Return the Levenshtein distance between ``a`` and ``b``.

    The least number of single-character insertions, deletions and
    substitutions that turn one text into the other. Characters are
    compared as they are (fold case or accents first to ignore them).
    Time is the product of the lengths and memory the shorter one, so
    cap the input length for untrusted text.

    Args:
        a: A text.
        b: Another text.

    Returns:
        The edit distance.

    Examples:
        >>> text_levenshtein("kitten", "sitting")
        3
        >>> text_levenshtein("", "abc")
        3
    """
    if len(a) < len(b):
        a, b = b, a
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        current = [i]
        for j, char_b in enumerate(b, start=1):
            current.append(
                min(
                    previous[j] + 1,
                    current[j - 1] + 1,
                    previous[j - 1] + (char_a != char_b),
                )
            )
        previous = current
    return previous[-1]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_levenshtein"]
