# =============================================================================
# Docstring
# =============================================================================

"""
Mimetype Validate Module
========================

Validate the MIME type of a file, upload, path or bytes against allow and
deny lists.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from typing import Any

# Import | Local Modules
from .mimetype_guess import mimetype_guess
from .mimetype_match import mimetype_match
from .mimetype_validation_error import MimeValidationError

# =============================================================================
# Functions
# =============================================================================


def validate_mimetype(
    input_object: Any,
    *,
    allowed: Iterable[str] | None = None,
    forbidden: Iterable[str] | None = None,
    prefer_sniff: bool = False,
) -> str:
    """
    Validate the MIME type of ``input_object`` and return it.

    The type comes from :func:`mimetype_guess`; patterns may be exact or
    wildcards (``image/*``). Forbidden patterns are checked first.

    Args:
        input_object: An upload, file object, path, URL or bytes.
        allowed: Patterns the type must match (``None``: anything).
        forbidden: Patterns the type must not match.
        prefer_sniff: Trust the content over the name (see
            :func:`mimetype_guess`).

    Returns:
        The detected MIME type.

    Raises:
        MimeValidationError: If the type is unknown, forbidden or not
            allowed.

    Example:
        >>> validate_mimetype(b"%PDF-1.7", allowed=["application/pdf"])
        'application/pdf'

    """
    mime = mimetype_guess(input_object, prefer_sniff=prefer_sniff)
    if not mime:
        raise MimeValidationError("Could not determine MIME type.")

    for pattern in forbidden or ():
        if mimetype_match(mime, str(pattern)):
            raise MimeValidationError(
                f"Files of type '{mime}' are not allowed."
            )

    if allowed is not None:
        allowed_list = [str(pattern) for pattern in allowed]
        if not any(mimetype_match(mime, pattern) for pattern in allowed_list):
            raise MimeValidationError(
                "Only the following types are allowed: "
                f"{', '.join(allowed_list)}."
            )

    return mime


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "validate_mimetype",
]
