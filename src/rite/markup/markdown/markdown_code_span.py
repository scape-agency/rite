# =============================================================================
# Docstring
# =============================================================================

"""
Markdown Code Span
==================

Wrap a text in a CommonMark code span that shows it as it is.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_RUN = re.compile("`+")

# =============================================================================
# Functions
# =============================================================================


def markdown_code_span(text: Any) -> str:
    """
    Return ``text`` as a CommonMark inline code span.

    The fence is a backtick run longer than any run inside the text,
    so backticks in it need no escaping. CommonMark strips one space
    from each end of a span that starts and ends with a space (and
    is not all spaces), and a span cannot start or end with a
    backtick next to its fence; in both cases a space of padding is
    added on each side, which the reader strips again. An empty text
    gives ``""``: an empty span cannot be written.

    Args:
        text: The text (``None`` gives ``""``; others ``str()``).

    Returns:
        The code span, or ``""``.

    Examples:
        >>> markdown_code_span("x = 1")
        '`x = 1`'
        >>> markdown_code_span("a `b` c")
        '``a `b` c``'
        >>> markdown_code_span("`tick")
        '`` `tick ``'
    """
    value = "" if text is None else str(text)
    if not value:
        return ""
    runs = [len(run) for run in _RUN.findall(value)]
    fence = "`" * (max(runs, default=0) + 1)
    padded = value.startswith("`") or value.endswith("`")
    if value.startswith(" ") and value.endswith(" ") and value.strip(" "):
        padded = True
    pad = " " if padded else ""
    return f"{fence}{pad}{value}{pad}{fence}"


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["markdown_code_span"]
