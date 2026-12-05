# =============================================================================
# Docstring
# =============================================================================

"""
Sanitize CSS
============

Make untrusted CSS inert: nothing in it can fetch, script or close the
``<style>`` element it is written into.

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

_COMMENT = re.compile(r"/\*.*?\*/", re.S)
_URL = re.compile(r"url\(\s*(?:\"[^\"]*\"|'[^']*'|[^)]*)\)", re.I)
_IMPORT = re.compile(r"@import[^;]*;?", re.I)
_RISKY = re.compile(
    r"image-set\(|expression\(|-moz-binding|behavior\s*:|src\s*\(", re.I
)

# =============================================================================
# Functions
# =============================================================================


def sanitize_css(css: Any) -> str:
    r"""
    Return ``css`` with everything that fetches or scripts neutralised.

    In this order: comments become a space; every backslash goes, so an
    escape cannot spell ``url(`` or ``expression(`` again; ``@import``
    rules go (up to their ``;``); every ``url(…)`` becomes ``none``;
    ``image-set(``, ``expression(``, ``-moz-binding``, ``behavior:`` and
    ``src(`` become ``none(``; and ``</`` becomes ``<\/`` so the text
    cannot close a ``<style>`` element. The rest of the sheet (colours,
    fonts, layout) is kept as written; declarations are not parsed, so
    the result can be invalid CSS where something was removed, which a
    browser skips.

    Args:
        css: The style sheet or ``style`` attribute (``None`` or empty
            gives ``""``; anything else ``str()``).

    Returns:
        The inert CSS.

    Examples:
        >>> sanitize_css("a{background:url(https://x/t.gif)}")
        'a{background:none}'
        >>> sanitize_css("@import 'x.css'; p{color:red}")
        ' p{color:red}'
        >>> sanitize_css("p{width:expression(alert(1))}")
        'p{width:none(alert(1))}'
    """
    text = _COMMENT.sub(" ", str(css or "")).replace("\\", "")
    text = _IMPORT.sub("", text)
    text = _URL.sub("none", text)
    return _RISKY.sub("none(", text).replace("</", "<\\/")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "sanitize_css",
]
