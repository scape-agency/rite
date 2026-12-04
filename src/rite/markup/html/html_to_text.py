# =============================================================================
# Docstring
# =============================================================================

"""
HTML to Text
============

The text an HTML page or fragment shows, with the standard library's HTML
parser: no tags, scripts, styles or head; entities decoded; block
elements on lines of their own.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from html.parser import HTMLParser
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: Tags whose content is not shown text.
HIDDEN_TAGS: frozenset[str] = frozenset(
    {
        "head",
        "script",
        "style",
        "template",
        "noscript",
        "iframe",
        "object",
        "embed",
        "svg",
        "math",
        "title",
    }
)

#: Tags that start and end a line.
BLOCK_TAGS: frozenset[str] = frozenset(
    {
        "address",
        "article",
        "aside",
        "blockquote",
        "br",
        "dd",
        "details",
        "div",
        "dl",
        "dt",
        "fieldset",
        "figcaption",
        "figure",
        "footer",
        "form",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "header",
        "hr",
        "li",
        "main",
        "nav",
        "ol",
        "p",
        "pre",
        "section",
        "summary",
        "table",
        "tr",
        "ul",
    }
)

#: Block tags set off by a blank line.
PARAGRAPH_TAGS: frozenset[str] = frozenset(
    {"p", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "pre", "table"}
)

_VOID: frozenset[str] = frozenset(
    {"area", "base", "br", "col", "embed", "hr", "img", "input", "link"}
    | {"meta", "source", "track", "wbr"}
)

_LINE = "\x01"
_PARAGRAPH = "\x02"
_BREAKS = re.compile(" ?[\x01\x02][\x01\x02 ]*")

# =============================================================================
# Classes
# =============================================================================


class _TextParser(HTMLParser):
    """Collect the shown text of an HTML document."""

    def __init__(self) -> None:
        """Start with no text."""
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.hidden: list[str] = []

    def _break(self, tag: str) -> None:
        """
        Add the line break (or blank line) a block tag makes.

        Args:
            tag: The tag name.
        """
        if tag in PARAGRAPH_TAGS:
            self.parts.append(_PARAGRAPH)
        elif tag in BLOCK_TAGS:
            self.parts.append(_LINE)

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        """
        Start hiding inside a hidden tag; break the line for a block tag.

        Args:
            tag: The tag name.
            attrs: The attributes (unused).
        """
        if tag in HIDDEN_TAGS and tag not in _VOID:
            self.hidden.append(tag)
        elif not self.hidden:
            if tag in ("td", "th"):
                self.parts.append(" ")
            self._break(tag)

    def handle_startendtag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        """
        Treat ``<tag/>`` as an empty element.

        Args:
            tag: The tag name.
            attrs: The attributes (unused).
        """
        if not self.hidden and tag not in HIDDEN_TAGS:
            self._break(tag)

    def handle_endtag(self, tag: str) -> None:
        """
        Stop hiding at the end of the hidden tag; break after a block.

        Args:
            tag: The tag name.
        """
        if self.hidden:
            if tag in self.hidden:
                while self.hidden.pop() != tag:
                    pass
            return
        self._break(tag)

    def handle_data(self, data: str) -> None:
        """
        Keep shown text.

        Args:
            data: The text (entities already decoded).
        """
        if not self.hidden:
            self.parts.append(data.replace(_LINE, "").replace(_PARAGRAPH, ""))


# =============================================================================
# Functions
# =============================================================================


def html_to_text(html: Any, *, one_line: bool = False) -> str:
    r"""
    Return the text an HTML document or fragment shows.

    Tags go; the content of ``<head>``, ``<script>``, ``<style>``,
    ``<template>``, ``<noscript>``, ``<svg>`` and the like goes with them;
    entities are decoded once; comments go. White space in the source is
    collapsed to single spaces, as a browser shows it (also inside
    ``<pre>``). A block element (paragraph, heading, list item, table row,
    ``<br>``, …) stands on a line of its own, a paragraph or heading
    after a blank line, and table cells are separated by a space. With
    ``one_line`` everything is on one line, for a preview.

    Args:
        html: The HTML (``None`` gives ``""``).
        one_line: Put the text on one line.

    Returns:
        The shown text.

    Examples:
        >>> html_to_text("<p>Hello <b>World</b></p><script>x()</script>")
        'Hello World'
        >>> html_to_text("<h1>Title</h1><p>One<br>Two &amp; three</p>")
        'Title\n\nOne\nTwo & three'
        >>> html_to_text("<h1>Title</h1><p>Body</p>", one_line=True)
        'Title Body'
    """
    parser = _TextParser()
    parser.feed("" if html is None else str(html))
    parser.close()
    text = " ".join("".join(parser.parts).split())
    if one_line:
        return " ".join(
            text.replace(_LINE, " ").replace(_PARAGRAPH, " ").split()
        )
    text = _BREAKS.sub(
        lambda match: "\n\n" if _PARAGRAPH in match.group(0) else "\n", text
    )
    return "\n".join(line.strip() for line in text.split("\n")).strip()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "BLOCK_TAGS",
    "HIDDEN_TAGS",
    "PARAGRAPH_TAGS",
    "html_to_text",
]
