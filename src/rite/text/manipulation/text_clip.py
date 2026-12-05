# =============================================================================
# Docstring
# =============================================================================

"""
Text Clip
=========

Strip a text and cut it hard at a limit, NULs left out and line breaks
folded to LF.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from ..sanitize.sanitize_strip_nul import NUL

# =============================================================================
# Functions
# =============================================================================


def text_clip(value: Any, limit: int) -> str:
    r"""
    Return ``value`` stripped and cut at ``limit`` characters.

    NUL characters are left out first (PostgreSQL refuses them). Line
    breaks stay, but CRLF and a lone CR become LF, so text pasted from
    Windows or posted from a ``<textarea>`` (which sends CRLF) is stored
    and counted the same as typed text; no ellipsis is added (see
    ``one_line`` and ``text_excerpt`` for that). ``None`` gives ``""``.

    Args:
        value: The text (anything; ``str()`` is taken).
        limit: The longest result; ``<= 0`` gives ``""``.

    Returns:
        The clipped text.

    Example:
        >>> text_clip("  hello world  ", 5)
        'hello'
        >>> text_clip(None, 5)
        ''
        >>> text_clip("a\r\nb\rc", 10)
        'a\nb\nc'
    """
    text = "" if value is None else str(value)
    text = text.replace(NUL, "").replace("\r\n", "\n").replace("\r", "\n")
    return text.strip()[: max(limit, 0)]


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_clip"]
