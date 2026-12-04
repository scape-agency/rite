# =============================================================================
# Docstring
# =============================================================================

"""
Data Image Sanitization
=======================

Keep a ``data:`` URL only when it holds an allowed raster image.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Collection
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The media types a ``data:`` image may have (no SVG: it can script).
DATA_IMAGE_TYPES: frozenset[str] = frozenset(
    {"image/png", "image/jpeg", "image/gif", "image/webp"}
)

# =============================================================================
# Functions
# =============================================================================


def sanitize_data_image(
    url: Any,
    *,
    types: Collection[str] = DATA_IMAGE_TYPES,
) -> str:
    """
    Keep ``url`` only if it is a ``data:`` URL of an allowed raster type.

    Args:
        url: The URL, from outside (``None`` gives ``""``).
        types: The allowed media types, lower case.

    Returns:
        The stripped URL, or ``""``.

    Example:
        >>> sanitize_data_image("data:image/png;base64,iVBO")
        'data:image/png;base64,iVBO'
        >>> sanitize_data_image("data:image/svg+xml;base64,PHN2Zz4=")
        ''
    """
    text = "" if url is None else str(url).strip()
    if text[:5].lower() != "data:" or "," not in text:
        return ""
    if any(ord(c) < 0x20 or 0x7F <= ord(c) <= 0x9F for c in text):
        return ""
    media_type = text[5:].split(",", 1)[0].split(";", 1)[0].strip().lower()
    return text if media_type in types else ""


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DATA_IMAGE_TYPES",
    "sanitize_data_image",
]
