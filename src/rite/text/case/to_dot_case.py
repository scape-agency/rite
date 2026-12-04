# =============================================================================
# Docstring
# =============================================================================

"""
Dot Case Conversion
===================

Convert text to dot.case format.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .split_words import split_words

# =============================================================================
# Functions
# =============================================================================


def to_dot_case(text: str) -> str:
    """
    Convert text to dot.case.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends), which are lower-cased and joined with
    ``"."``. Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to dot.case.

    Example:
        >>> to_dot_case("Hello World")
        'hello.world'
        >>> to_dot_case("helloWorld")
        'hello.world'
    """
    return ".".join(word.lower() for word in split_words(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_dot_case",
]
