# =============================================================================
# Docstring
# =============================================================================

"""
Text Similarity
===============

A similarity ratio of two texts from their Levenshtein distance.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.text.analysis.text_levenshtein import text_levenshtein

# =============================================================================
# Functions
# =============================================================================


def text_similarity(
    a: str,
    b: str,
    *,
    max_length: int | None = None,
) -> float:
    """
    Return how alike ``a`` and ``b`` are, from 0.0 to 1.0.

    One minus the Levenshtein distance divided by the longer length:
    ``1.0`` for equal texts (two empty texts too), ``0.0`` when one
    is empty or nothing lines up. Characters are compared as they
    are (fold case or accents first to ignore them). Time is the
    product of the lengths, so give ``max_length`` for untrusted
    text.

    Args:
        a: A text.
        b: Another text.
        max_length: The longest text accepted, or ``None``.

    Returns:
        The similarity ratio.

    Raises:
        TypeError: When ``a`` or ``b`` is not a string.
        ValueError: When a text is longer than ``max_length``.

    Examples:
        >>> text_similarity("hello", "hallo")
        0.8
        >>> text_similarity("", "")
        1.0
    """
    if not isinstance(a, str) or not isinstance(b, str):
        raise TypeError("text_similarity compares two strings")
    longest = max(len(a), len(b))
    if max_length is not None and longest > max_length:
        raise ValueError(
            f"a text is longer than {max_length} characters ({longest})"
        )
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    return 1.0 - text_levenshtein(a, b) / longest


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_similarity"]
