# =============================================================================
# Docstring
# =============================================================================

"""
UUID Is Valid
=============

Check whether a value is a UUID, optionally of a given version.

Examples
--------
>>> from rite.crypto.uuid import uuid_is_valid
>>> uuid_is_valid("550e8400-e29b-41d4-a716-446655440000")
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from uuid import UUID

# =============================================================================
# Functions
# =============================================================================


def uuid_is_valid(
    value: object,
    version: int | None = None,
    *,
    strict: bool = True,
) -> bool:
    """
    Return whether ``value`` is a ``UUID`` or a UUID string.

    Never raises: ``None``, numbers and other types are not UUIDs.

    Args:
        value: The value to check.
        version: Required UUID version (1-8); ``None`` accepts any
            version, including the nil UUID.
        strict: When ``True`` (default) a string must be the canonical
            lower-case hyphenated form (``str(UUID(...))``); when
            ``False`` any form ``uuid.UUID`` parses is accepted (upper
            case, no hyphens, braces, ``urn:uuid:`` prefix).

    Returns:
        ``True`` if ``value`` is a valid UUID of the wanted version.

    Example:
        >>> uuid_is_valid("550e8400-e29b-41d4-a716-446655440000", version=4)
        True
        >>> uuid_is_valid("550E8400-E29B-41D4-A716-446655440000")
        False
        >>> uuid_is_valid("550E8400-E29B-41D4-A716-446655440000", strict=False)
        True
        >>> uuid_is_valid(None)
        False
    """
    if isinstance(value, UUID):
        parsed = value
    elif isinstance(value, str):
        try:
            parsed = UUID(value)
        except ValueError:
            return False
        if strict:
            if str(parsed) != value:
                return False
        elif _compact(value) != parsed.hex:
            # uuid.UUID relies on int(..., 16), which also takes
            # non-ASCII digits, underscores and whitespace.
            return False
    else:
        return False
    return version is None or parsed.version == version


def _compact(value: str) -> str:
    """
    Return ``value`` without the decorations ``uuid.UUID`` strips.

    Args:
        value: A candidate UUID string.

    Returns:
        The lower-cased text without a ``urn:uuid:`` prefix, braces and
        hyphens; equal to ``UUID(value).hex`` for a clean UUID string.
    """
    text = value.lower()
    text = text.removeprefix("urn:").removeprefix("uuid:")
    return text.strip("{}").replace("-", "")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "uuid_is_valid",
]
