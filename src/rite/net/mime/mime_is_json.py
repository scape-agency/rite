# =============================================================================
# Docstring
# =============================================================================

"""
MIME Is JSON
============

Tell whether a MIME type is JSON (``application/json`` or ``*+json``).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from .mime_essence import mime_essence

# =============================================================================
# Functions
# =============================================================================


def mime_is_json(mime: Any) -> bool:
    """
    Return whether ``mime`` names a JSON type.

    ``application/json`` and every structured-syntax ``+json`` type
    (``application/problem+json``, ``application/ld+json``,
    ``application/vnd.api+json``) count, in any case and with any
    parameters (``; charset=utf-8``). ``None`` and non-text give
    ``False``.

    Args:
        mime: A ``Content-Type`` value.

    Returns:
        Whether it is JSON.

    Examples:
        >>> mime_is_json("application/json; charset=utf-8")
        True
        >>> mime_is_json("Application/Problem+JSON")
        True
        >>> mime_is_json("text/plain")
        False
    """
    essence = mime_essence(mime)
    type_, slash, subtype = essence.partition("/")
    if not slash or not type_:
        return False
    if type_ == "application" and subtype == "json":
        return True
    return subtype.endswith("+json") and len(subtype) > len("+json")


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["mime_is_json"]
