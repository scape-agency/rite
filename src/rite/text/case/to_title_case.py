# =============================================================================
# Docstring
# =============================================================================

"""
Title Case Conversion
======================

Convert text to Title Case format.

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

#: A word: letters and digits, with apostrophes inside (``don't``).
_WORD = re.compile(r"[^\W_]+(?:['\u2019][^\W_]+)*")

# =============================================================================
# Functions
# =============================================================================


def to_title_case(text: str) -> str:
    """
    Convert text to Title Case.

    Converts the input text to title case: each word starts with a capital
    and the rest of it is lower case. An apostrophe inside a word does not
    start a new one (``don't`` → ``Don't``, where ``str.title`` gives
    ``Don'T``), and a word starting with a digit stays as it is
    (``1st``).

    Args:
        text: The text to convert.

    Returns:
        The text converted to Title Case.

    Example:
        >>> to_title_case("hello world")
        'Hello World'
        >>> to_title_case("HELLO WORLD")
        'Hello World'
        >>> to_title_case("don't stop")
        "Don't Stop"
    """
    return _WORD.sub(lambda match: match.group(0).capitalize(), text)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_title_case",
]
