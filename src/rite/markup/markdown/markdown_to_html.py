# =============================================================================
# Docstring
# =============================================================================

"""
Markdown to HTML
================

Convert a small, safe subset of Markdown to HTML. All input HTML is
escaped; for full Markdown use a Markdown library and ``sanitize_html``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from html import escape, unescape
import re

# Import | Local Modules
from ..sanitize.sanitize_url import sanitize_url

# =============================================================================
# Constants
# =============================================================================

_HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", re.M)
_CODE = re.compile(r"`([^`\n]+)`")
_LINK = re.compile(r"\[([^\[\]\n]+)\]\(([^()\s]+)\)")
_BOLD = re.compile(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1")
_ITALIC_STAR = re.compile(r"(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])")
_ITALIC_UNDERSCORE = re.compile(
    r"(?<![^\W_])_(?=\S)([^_\n]+?)(?<=\S)_(?![^\W_])"
)
_TOKEN = "\x00{}\x00"  # nosec B105  # placeholder
_TOKEN_RE = re.compile("\x00(\\d+)\x00")

# =============================================================================
# Functions
# =============================================================================


def markdown_to_html(markdown: str) -> str:
    """
    Convert basic Markdown to HTML, safely.

    The text is HTML-escaped first, so tags in it show as text. Then, line
    by line: ``#`` to ``######`` headings; inline ``code`` (its content is
    left alone), ``**bold**`` / ``__bold__``, ``*italic*`` / ``_italic_``
    (not inside words, so ``snake_case_name`` stays) and
    ``[text](url)`` links whose URL ``sanitize_url`` keeps (http, https,
    mailto or relative; others stay as text) with
    ``rel="nofollow noopener noreferrer"``. Paragraphs and lists are not
    built: line breaks are kept as they are.

    Args:
        markdown: Markdown text.

    Returns:
        HTML string.

    Examples:
        >>> markdown_to_html("# Heading")
        '<h1>Heading</h1>'
        >>> markdown_to_html("**bold** and *italic*")
        '<strong>bold</strong> and <em>italic</em>'
        >>> markdown_to_html("<script>x</script> snake_case_name")
        '&lt;script&gt;x&lt;/script&gt; snake_case_name'
        >>> markdown_to_html("[docs](https://example.org)")
        '<a href="https://example.org" rel="nofollow noopener noreferrer">docs</a>'
    """
    # NUL is the placeholder marker; it never belongs in the output.
    html = escape(markdown.replace("\x00", ""), quote=True)
    saved: list[str] = []

    def _keep(fragment: str) -> str:
        saved.append(fragment)
        return _TOKEN.format(len(saved) - 1)

    html = _CODE.sub(lambda m: _keep(f"<code>{m.group(1)}</code>"), html)

    def _link(match: re.Match[str]) -> str:
        url = sanitize_url(unescape(match.group(2)), allow_relative=True)
        if not url:
            return match.group(0)
        href = escape(url, quote=True)
        return (
            f'<a href="{_keep(href)}" rel="nofollow noopener noreferrer">'
            f"{match.group(1)}</a>"
        )

    html = _LINK.sub(_link, html)
    html = _HEADING.sub(
        lambda m: f"<h{len(m.group(1))}>{m.group(2)}</h{len(m.group(1))}>",
        html,
    )
    html = _BOLD.sub(r"<strong>\2</strong>", html)
    html = _ITALIC_STAR.sub(r"<em>\1</em>", html)
    html = _ITALIC_UNDERSCORE.sub(r"<em>\1</em>", html)
    return _TOKEN_RE.sub(lambda m: saved[int(m.group(1))], html)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["markdown_to_html"]
