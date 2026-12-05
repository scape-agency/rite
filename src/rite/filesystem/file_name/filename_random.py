# =============================================================================
# Docstring
# =============================================================================

"""
Filename Random
===============

An unguessable file name that keeps the upload's extension.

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

_EXTENSION = re.compile(r"[a-z0-9]{1,16}")

# =============================================================================
# Functions
# =============================================================================


def filename_random(filename: Any, folder: str = "") -> str:
    r"""
    Return a random file name with the extension of ``filename``.

    The name is a random UUID4 in hex (122 random bits, so nobody can
    guess another upload's URL) plus the extension of ``filename``,
    normalised: lower-cased, taken from the last path segment (``/``
    or ``\``), and kept only when it is 1 to 16 ASCII letters and
    digits, so an odd user-supplied extension cannot change the
    path or the served type. ``folder`` is put in front with a
    ``/`` (for storage paths such as ``uploads/2026``).

    Args:
        filename: The original name (``None`` gives no extension).
        folder: A folder to put the name in (``""``: none).

    Returns:
        ``[folder/]<32 hex digits>[.ext]``.

    Examples:
        >>> name = filename_random("Report Final.PDF", "uploads")
        >>> name.startswith("uploads/"), name.endswith(".pdf"), len(name)
        (True, True, 44)
    """
    name = "" if filename is None else str(filename)
    name = name.replace("\\", "/").rpartition("/")[2]
    stem, dot, extension = name.rpartition(".")
    suffix = ""
    if dot and stem:
        extension = extension.lower()
        if _EXTENSION.fullmatch(extension):
            suffix = f".{extension}"
    random_name = f"{uuid.uuid4().hex}{suffix}"
    folder = folder.rstrip("/")
    return f"{folder}/{random_name}" if folder else random_name


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["filename_random"]
