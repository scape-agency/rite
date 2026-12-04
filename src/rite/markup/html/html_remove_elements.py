# =============================================================================
# Docstring
# =============================================================================

"""
HTML Remove Elements
====================

Remove the named HTML elements, their content included, keeping the rest
of the markup as it is.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import re

# =============================================================================
# Constants
# =============================================================================

#: A valid tag name.
_NAME = re.compile(r"[A-Za-z][A-Za-z0-9-]*")

#: Elements whose content is text: the first end tag closes them.
_RAW_TEXT: frozenset[str] = frozenset(
    {"script", "style", "textarea", "title", "xmp", "iframe", "noembed"}
    | {"noframes", "plaintext"}
)

# =============================================================================
# Functions
# =============================================================================


def html_remove_elements(html: str, tags: Iterable[str]) -> str:
    """
    Remove every ``tags`` element from ``html``, with its content.

    Matching is case-insensitive and counts nesting (``<div><div></div>
    </div>`` goes whole); in a text-only element such as ``<script>`` the
    first end tag closes it, as in a browser. An element left open runs to
    the end of the text, so an unclosed ``<script>`` takes the rest with
    it; a stray end tag is removed too, and so is a self-closing
    ``<tag/>``. The rest of
    the markup is not touched. This removes elements; it does not make
    HTML safe (use ``sanitize_html``) or give its text (``html_to_text``).

    Args:
        html: The HTML.
        tags: The tag names to remove.

    Returns:
        The HTML without those elements.

    Raises:
        ValueError: When a tag name is not a valid HTML tag name.

    Examples:
        >>> html_remove_elements("<div>Keep</div><style>x</style>", ["style"])
        '<div>Keep</div>'
        >>> html_remove_elements("<p>Text</p><script>alert()", ["script"])
        '<p>Text</p>'
    """
    result = html
    for tag in tags:
        if not _NAME.fullmatch(tag):
            raise ValueError(f"invalid tag name: {tag!r}")
        pattern = re.compile(
            rf"<(/?){re.escape(tag)}(?=[\s/>])[^>]*>|<(/?){re.escape(tag)}$",
            re.IGNORECASE,
        )
        raw = tag.lower() in _RAW_TEXT
        out: list[str] = []
        depth = 0
        position = 0
        for match in pattern.finditer(result):
            closing = bool(match.group(1) or match.group(2))
            self_closing = match.group(0).endswith("/>") and not closing
            if raw and depth and not closing:
                continue
            if depth == 0:
                out.append(result[position : match.start()])
            if closing:
                depth = max(depth - 1, 0)
            elif not self_closing:
                depth += 1
            position = match.end()
        if depth == 0:
            out.append(result[position:])
        result = "".join(out)
    return result


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["html_remove_elements"]
