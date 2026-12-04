# =============================================================================
# Docstring
# =============================================================================

"""
MIME Essence
============

The ``type/subtype`` part of a MIME type, lower-cased, without
parameters.

Examples
--------
>>> from rite.net.mime import mime_essence
>>> mime_essence("audio/webm;codecs=opus")
'audio/webm'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def mime_essence(mime: Any) -> str:
    """
    Return the essence (``type/subtype``) of a MIME type, or ``""``.

    Everything from the first ``;`` (the parameters) is dropped, the rest
    is stripped and lower-cased. Never raises and does not validate (see
    :func:`mime_parse`): ``"junk"`` stays ``"junk"``.

    Args:
        mime: A ``Content-Type`` value (``None`` and non-text give ``""``).

    Returns:
        The essence, or ``""``.

    Example:
        >>> mime_essence("Text/HTML; charset=UTF-8")
        'text/html'
        >>> mime_essence(None)
        ''
    """
    if not isinstance(mime, str):
        return ""
    return mime.split(";", 1)[0].strip().lower()


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["mime_essence"]
