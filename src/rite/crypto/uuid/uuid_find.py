# =============================================================================
# Docstring
# =============================================================================

"""
UUID Find Module
================

Pick the UUID out of a text such as a page URL.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any
import uuid

# =============================================================================
# Constants
# =============================================================================

_UUID = re.compile(
    r"[0-9a-fA-F]{8}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{4}-?"
    r"[0-9a-fA-F]{12}"
)

# =============================================================================
# Functions
# =============================================================================


def uuid_find(text: Any) -> uuid.UUID | None:
    """
    Return the last UUID written in ``text``, or ``None``.

    A UUID is 32 hex digits in the 8-4-4-4-12 groups, with or without the
    hyphens (any case). The last one wins, because a page URL often names
    its parent first (``/brands/<id>/assets/<id>/``). Nothing checks that
    the digits are not part of a longer run.

    Args:
        text: The text, for example a URL or a bare id (``None`` gives
            ``None``; anything else ``str()``).

    Returns:
        The UUID, or ``None``.

    Example:
        >>> uuid_find("/b/0f8fad5b-d9cb-469f-a165-70867728950e/x/"
        ...           "7c9e6679-7425-40de-944b-e07fc1f90ae7")
        UUID('7c9e6679-7425-40de-944b-e07fc1f90ae7')
        >>> uuid_find("no id here") is None
        True
    """
    found = _UUID.findall(str(text or ""))
    if not found:
        return None
    return uuid.UUID(found[-1])


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["uuid_find"]
