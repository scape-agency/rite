# =============================================================================
# Docstring
# =============================================================================

"""
UUID Get Version
================

Read the version number of a UUID.

Examples
--------
>>> from rite.crypto.uuid import uuid_get_version
>>> uuid_get_version("550e8400-e29b-41d4-a716-446655440000")
4

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import uuid

# =============================================================================
# Functions
# =============================================================================


def uuid_get_version(value: uuid.UUID | str) -> int | None:
    """
    Return the version of ``value``.

    Args:
        value: A ``UUID`` or any string form ``uuid.UUID`` parses.

    Returns:
        The version number, or ``None`` for a UUID outside the RFC 4122
        variant (such as the nil UUID).

    Raises:
        ValueError: ``value`` is a string that is not a UUID.
        TypeError: ``value`` is neither a ``UUID`` nor a string.

    Example:
        >>> import uuid
        >>> uuid_get_version(uuid.uuid4())
        4
        >>> uuid_get_version(uuid.UUID(int=0)) is None
        True
    """
    if isinstance(value, str):
        value = uuid.UUID(value)
    if not isinstance(value, uuid.UUID):
        raise TypeError(
            f"value must be a UUID or string, got {type(value).__name__}"
        )
    return value.version


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "uuid_get_version",
]
