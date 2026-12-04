# =============================================================================
# Docstring
# =============================================================================

"""
Extension Guesser
=================

Guess file extension from MIME type.

Examples
--------
>>> from rite.net.mime import mime_guess_extension
>>> mime_guess_extension("application/json")
'.json'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import mimetypes

# Import | Local Modules
from .mime_essence import mime_essence

# =============================================================================
# Functions
# =============================================================================


def mime_guess_extension(
    mime_type: str | None,
    *,
    strict: bool = True,
) -> str | None:
    """
    Guess a file extension for a MIME type.

    Args:
        mime_type: MIME type string; case and parameters
            (``; charset=…``) are ignored.
        strict: Only the official IANA types (``mimetypes`` strict mode).

    Returns:
        Extension with a leading dot, or ``None`` when unknown.

    Examples:
        >>> mime_guess_extension("application/json")
        '.json'
        >>> mime_guess_extension("Image/PNG; q=1")
        '.png'
        >>> mime_guess_extension("unknown/type") is None
        True

    Notes:
        Uses the ``mimetypes`` module (platform-dependent table).
    """
    essence = mime_essence(mime_type)
    if not essence:
        return None
    return mimetypes.guess_extension(essence, strict=strict)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["mime_guess_extension"]
