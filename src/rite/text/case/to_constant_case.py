# =============================================================================
# Docstring
# =============================================================================

"""
Constant Case Conversion
========================

Convert text to CONSTANT_CASE format.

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


def to_constant_case(text: str) -> str:
    """
    Convert text to CONSTANT_CASE.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends), which are upper-cased and joined with
    ``"_"``. Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to CONSTANT_CASE.

    Example:
        >>> to_constant_case("Hello World")
        'HELLO_WORLD'
        >>> to_constant_case("helloWorld")
        'HELLO_WORLD'
        >>> to_constant_case("maxHTTPRetries")
        'MAX_HTTP_RETRIES'
    """
    return "_".join(word.upper() for word in split_words(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_constant_case",
]
