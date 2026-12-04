# =============================================================================
# Docstring
# =============================================================================

"""
UUID From Name
==============

Deterministic name-based UUID (version 5).

Examples
--------
>>> import uuid
>>> from rite.crypto.uuid import uuid_from_name
>>> str(uuid_from_name(uuid.NAMESPACE_DNS, "example.com"))
'cfbff0d1-9375-5685-968c-48ce8b15ae17'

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


def uuid_from_name(namespace: uuid.UUID | str, name: str) -> uuid.UUID:
    """
    Return the version-5 (SHA-1) UUID of ``name`` in ``namespace``.

    The same namespace and name always give the same UUID.

    Args:
        namespace: The namespace UUID, or its string form.
        name: The name to derive the UUID from.

    Returns:
        The name-based UUID.

    Raises:
        ValueError: ``namespace`` is a string that is not a UUID.
        TypeError: ``namespace`` or ``name`` has the wrong type.

    Example:
        >>> import uuid
        >>> uuid_from_name(uuid.NAMESPACE_URL, "a").version
        5
    """
    if isinstance(namespace, str):
        namespace = uuid.UUID(namespace)
    if not isinstance(namespace, uuid.UUID):
        raise TypeError(
            f"namespace must be a UUID, got {type(namespace).__name__}"
        )
    if not isinstance(name, str):
        raise TypeError(f"name must be a string, got {type(name).__name__}")
    return uuid.uuid5(namespace, name)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "uuid_from_name",
]
