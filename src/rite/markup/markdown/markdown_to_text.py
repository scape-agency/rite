# =============================================================================
# Docstring
# =============================================================================

"""
Markdown to Text
================

Plain text from Markdown (a model's answer with stray markup), keeping
the paragraphs.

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

#: A ``#`` heading mark (up to three spaces of indent, then 1-6 ``#``).
_HEADING = re.compile(r"^\s{0,3}#{1,6}\s+")

#: A bullet (``-``, ``*``, ``+``, ``•``) or number (``1.``, ``1)``) mark.
_BULLET = re.compile(r"^\s*(?:[-*+•]|\d+[.)])\s+")

#: A horizontal rule line (``---``, ``***``, ``___``, spaced or not).
_RULE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")

#: Bold text between ``**`` or ``__``.
_BOLD = re.compile(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1")

#: Italic text between single ``*`` (not ``2 * 3``, not ``a*b*c``).
_ITALIC = re.compile(r"(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])")

#: A leading bold label: ``**Label:**`` or ``**Label**:``.
_LABEL = re.compile(r"^\s*(\*\*|__)[^*_\n]{1,60}?(?::\s*\1|\1\s*:)\s*")

# =============================================================================
# Functions
# =============================================================================


def markdown_to_text(text: str | None) -> str:
    r"""
    Return ``text`` without stray Markdown.

    A leading heading line and a leading bold label (``**Conclusion:**``
    or ``**Conclusion**:``) are dropped when text follows them; a label on
    its own line is dropped with the blank lines after it. ``#`` heading
    marks, bullet and number marks, horizontal rules, and bold and italic
    markers are removed and the words kept. Paragraph breaks stay (three
    or more line breaks become one blank line); trailing white space on
    each line and around the whole text goes. A text that is only a
    heading keeps its words. ``None`` gives ``""``.

    Unlike a Markdown-to-text conversion that joins lines, this keeps the
    paragraphs, and it drops the title or label a model puts before an
    answer it was asked to give alone.

    Args:
        text: The Markdown, or ``None``.

    Returns:
        The plain text.

    Example:
        >>> markdown_to_text("**Conclusion:** We *build* on.")
        'We build on.'
        >>> markdown_to_text("# Title\n\nFirst.\n\n- one\n- two")
        'First.\n\none\ntwo'
        >>> markdown_to_text("2 * 3 = 6")
        '2 * 3 = 6'
    """
    lines = (text or "").strip().splitlines()
    while lines:
        label = _LABEL.match(lines[0])
        if label and lines[0][label.end() :].strip():
            lines[0] = lines[0][label.end() :]
        elif (label or _HEADING.match(lines[0])) and any(
            line.strip() for line in lines[1:]
        ):
            lines.pop(0)
            while not lines[0].strip():
                lines.pop(0)
        else:
            break
    cleaned: list[str] = []
    for line in lines:
        if _RULE.match(line):
            continue
        line = _HEADING.sub("", line)
        line = _BULLET.sub("", line)
        line = _BOLD.sub(r"\2", line)
        line = _ITALIC.sub(r"\1", line)
        cleaned.append(line.replace("**", "").rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(cleaned)).strip()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["markdown_to_text"]
