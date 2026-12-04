# =============================================================================
# Docstring
# =============================================================================

"""
MIME Type Guesser
=================

Guess MIME type from filename.

Examples
--------
>>> from rite.net.mime import mime_guess_type
>>> mime_guess_type("file.json")
'application/json'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import mimetypes
import os

# =============================================================================
# Functions
# =============================================================================


def mime_guess_type(
    filename: str | os.PathLike[str],
    default: str | None = None,
    *,
    strict: bool = True,
) -> str | None:
    """
    Guess the MIME type of a file name, path or URL from its extension.

    Args:
        filename: Filename, path or URL.
        default: Returned when the type is unknown (for example
            ``"application/octet-stream"``).
        strict: Only the official IANA types (``mimetypes`` strict mode).

    Returns:
        The MIME type, or ``default``.

    Examples:
        >>> mime_guess_type("file.json")
        'application/json'
        >>> mime_guess_type("image.PNG")
        'image/png'
        >>> mime_guess_type("unknown.xyz") is None
        True
        >>> mime_guess_type("unknown.xyz", "application/octet-stream")
        'application/octet-stream'

    Notes:
        Uses the ``mimetypes`` module, whose table depends on the platform
        (system ``mime.types`` files); pin a table of your own where the
        answer must be the same on every machine.
    """
    mime_type, _ = mimetypes.guess_type(os.fspath(filename), strict=strict)
    return mime_type or default


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["mime_guess_type"]
