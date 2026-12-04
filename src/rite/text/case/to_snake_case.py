# =============================================================================
# Docstring
# =============================================================================

"""
Snake Case Conversion
=====================

Convert text to snake_case format.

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


def to_snake_case(text: str) -> str:
    """
    Convert text to snake_case.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends), which are lower-cased and joined with
    ``"_"``. Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to snake_case.

    Example:
        >>> to_snake_case("Hello World")
        'hello_world'
        >>> to_snake_case("helloWorld")
        'hello_world'
        >>> to_snake_case("HTTPServer")
        'http_server'
        >>> to_snake_case("café au-lait")
        'café_au_lait'
    """
    return "_".join(word.lower() for word in split_words(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_snake_case",
]
