# =============================================================================
# Docstring
# =============================================================================

"""
HTML Code Spans
===============

Escape a text for HTML and wrap each `` `span` `` in ``<code>``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import html
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_SPAN = re.compile(r"`([^`\n]+)`")

# =============================================================================
# Functions
# =============================================================================


def html_code_spans(text: Any) -> str:
    r"""
    Return ``text`` HTML-escaped, with each `` `span` `` in ``<code>``.

    The whole text is escaped first (``& < > " '``, as
    :func:`html_escape`), so the result is safe HTML whatever the input.
    A span is a backtick, one or more characters other than a backtick
    or a line break, and a backtick; the backticks go. An unmatched
    backtick stays.

    Args:
        text: The text (``None`` gives ``""``; anything else ``str()``).

    Returns:
        The HTML.

    Examples:
        >>> html_code_spans("Run `make <x>` & wait")
        'Run <code>make &lt;x&gt;</code> &amp; wait'
        >>> html_code_spans("a ` b")
        'a ` b'
    """
    escaped = html.escape("" if text is None else str(text), quote=True)
    return _SPAN.sub(r"<code>\1</code>", escaped)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["html_code_spans"]
