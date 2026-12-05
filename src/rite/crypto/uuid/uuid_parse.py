# =============================================================================
# Docstring
# =============================================================================

"""
UUID Parse
==========

Read a UUID from untrusted text, or ``None``.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from uuid import UUID

# Import | Local Modules
from .uuid_is_valid import uuid_is_valid

# =============================================================================
# Functions
# =============================================================================


def uuid_parse(value: object, *, strict: bool = True) -> UUID | None:
    """
    Return ``value`` as a ``UUID``, or ``None`` when it is not one.

    For ids from URLs, tokens and form fields: a malformed one names
    nothing, so a lookup can treat it as unknown instead of letting a
    ``ValueError`` (or Django's ``ValidationError``) escape. A
    ``UUID`` is returned as it is. A string must be the canonical
    lower-case hyphenated form unless ``strict`` is ``False``; then
    upper case, no hyphens, braces and a ``urn:uuid:`` prefix are
    read too, but never the underscores, white space and non-ASCII
    digits that ``uuid.UUID`` itself lets through. See
    ``uuid_is_valid``, which this follows.

    Args:
        value: The candidate (anything; non-strings give ``None``).
        strict: Require the canonical form.

    Returns:
        The UUID, or ``None``.

    Examples:
        >>> uuid_parse("550e8400-e29b-41d4-a716-446655440000")
        UUID('550e8400-e29b-41d4-a716-446655440000')
        >>> uuid_parse("550E8400E29B41D4A716446655440000") is None
        True
        >>> uuid_parse("{550E8400E29B41D4A716446655440000}", strict=False)
        UUID('550e8400-e29b-41d4-a716-446655440000')
    """
    if isinstance(value, UUID):
        return value
    if not isinstance(value, str) or not uuid_is_valid(value, strict=strict):
        return None
    return UUID(value)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["uuid_parse"]
