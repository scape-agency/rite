# =============================================================================
# Docstring
# =============================================================================

"""
UUID Is Random
==============

Check whether a value is a random (version 4) UUID.

Examples
--------
>>> import uuid
>>> from rite.crypto.uuid import uuid_is_random
>>> uuid_is_random(uuid.uuid4())
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .uuid_is_valid import uuid_is_valid

# =============================================================================
# Functions
# =============================================================================


def uuid_is_random(value: object) -> bool:
    """
    Return whether ``value`` is a version-4 (random) UUID.

    Accepts a ``UUID`` or any string form ``uuid.UUID`` parses; anything
    else, including ``None`` and malformed strings, gives ``False``.

    Args:
        value: The value to check.

    Returns:
        ``True`` for a version-4 UUID, ``False`` otherwise.

    Example:
        >>> import uuid
        >>> uuid_is_random(uuid.uuid1())
        False
        >>> uuid_is_random("not a uuid")
        False
    """
    return uuid_is_valid(value, version=4, strict=False)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "uuid_is_random",
]
