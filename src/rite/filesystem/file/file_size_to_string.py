# =============================================================================
# Docstring
# =============================================================================

"""
File Size To String Module
==========================

Format the size of an open file as a human-readable string.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from rite.conversion.units.units_bytes import units_bytes_to_string

# Import | Local Modules
from .file_handle_size import file_handle_size

# =============================================================================
# Functions
# =============================================================================


def file_size_to_string(
    filehandle: Any,
    *,
    precision: int = 2,
    unknown: str = "Unknown size",
) -> str:
    """
    Return the size of an open file as a human-readable string.

    The size comes from :func:`file_handle_size` (a ``size`` attribute,
    else seeking, the position kept) and is formatted with
    :func:`rite.conversion.units.units_bytes_to_string` (whole bytes,
    ``precision`` decimals for larger units). To format a plain byte count
    use ``units_bytes_to_string`` directly.

    Args:
        filehandle: A file object.
        precision: Decimal places for units above bytes.
        unknown: Returned when the size cannot be found.

    Returns:
        The size, e.g. ``"2.40 MB"`` or ``"12 B"``.

    Example:
        >>> import io
        >>> file_size_to_string(io.BytesIO(b"x" * 2048))
        '2.00 KB'

    """
    size = file_handle_size(filehandle)
    if size is None:
        return unknown
    return units_bytes_to_string(
        size,
        precision=precision,
        bytes_precision=0,
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "file_size_to_string",
]
