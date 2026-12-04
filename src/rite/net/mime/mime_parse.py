# =============================================================================
# Docstring
# =============================================================================

"""
MIME Type Parser
================

Parse MIME type into main type and subtype.

Examples
--------
>>> from rite.net.mime import mime_parse
>>> mime_parse("application/json")
('application', 'json')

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


def mime_parse(mime_type: Any) -> tuple[str, str]:
    """
    Parse a MIME type into its lower-case main type and subtype.

    Args:
        mime_type: MIME type string; parameters (``; charset=…``) are
            dropped.

    Returns:
        Tuple of (main_type, subtype).

    Raises:
        ValueError: ``mime_type`` is not text, or not ``type/subtype``
            with both parts non-empty and free of whitespace.

    Examples:
        >>> mime_parse("application/json")
        ('application', 'json')
        >>> mime_parse("Text/HTML; charset=utf-8")
        ('text', 'html')
        >>> mime_parse("image/svg+xml")
        ('image', 'svg+xml')

    Notes:
        For a never-raising ``type/subtype`` string use
        :func:`mime_essence`.
    """
    if not isinstance(mime_type, str):
        raise ValueError(f"Invalid MIME type format: {mime_type!r}")
    main, slash, sub = mime_essence(mime_type).partition("/")
    main, sub = main.strip(), sub.strip()
    if (
        not slash
        or not main
        or not sub
        or "/" in sub
        or any(char.isspace() for char in main + sub)
    ):
        raise ValueError(f"Invalid MIME type format: {mime_type!r}")
    return main, sub


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["mime_parse"]
