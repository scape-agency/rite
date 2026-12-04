# =============================================================================
# Docstring
# =============================================================================

"""
Sentence Case Conversion
=========================

Convert text to Sentence case format.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def to_sentence_case(text: str) -> str:
    """
    Convert text to Sentence case.

    Converts the input text to sentence case where only the first letter
    of the text is capitalized and the rest is lowercase (leading spaces,
    quotes or digits are kept as they are).

    Args:
        text: The text to convert.

    Returns:
        The text converted to Sentence case.

    Example:
        >>> to_sentence_case("hello world")
        'Hello world'
        >>> to_sentence_case("HELLO WORLD")
        'Hello world'
        >>> to_sentence_case("  'quoted' start")
        "  'Quoted' start"
    """
    lowered = text.lower()
    for index, char in enumerate(lowered):
        if char.isalpha():
            return lowered[:index] + char.upper() + lowered[index + 1 :]
    return lowered


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_sentence_case",
]
