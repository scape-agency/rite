# =============================================================================
# Docstring
# =============================================================================

"""
Relative Path Clean Module
==========================

Normalise an untrusted relative key (a storage key, an archive member)
and refuse one that escapes its root.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
import posixpath

# =============================================================================
# Functions
# =============================================================================


def path_relative_clean(
    name: str | os.PathLike[str],
    *,
    strip_leading_slash: bool = True,
    convert_backslashes: bool = True,
    allow_empty: bool = True,
) -> str:
    r"""
    Normalise a relative key to ``a/b/c`` form, refusing traversal.

    Backslashes become ``/`` (or are refused), separators and ``.``
    segments are normalised, a leading ``/`` is stripped (or refused), and
    a key whose ``..`` would leave the root raises ``ValueError``. A NUL
    byte is always refused.

    Args:
        name: The untrusted key.
        strip_leading_slash: Strip a leading ``/``; ``False`` refuses an
            absolute key instead.
        convert_backslashes: Treat ``\`` as a separator; ``False`` refuses
            a key that holds one.
        allow_empty: Return ``""`` for a key that normalises to nothing
            (``""``, ``"."``, ``"/"``); ``False`` refuses it.

    Returns:
        The normalised key, without leading or trailing ``/``.

    Raises:
        ValueError: If the key is unsafe or (with ``allow_empty=False``)
            empty.

    Example:
        >>> path_relative_clean("./a//b/../c.txt")
        'a/c.txt'
        >>> path_relative_clean("C:\\folder\\file.txt")
        'C:/folder/file.txt'
        >>> path_relative_clean("../etc/passwd")
        Traceback (most recent call last):
        ValueError: path traversal attempt rejected: '../etc/passwd'

    """
    text = os.fspath(name)
    if "\x00" in text:
        raise ValueError(f"the key contains a NUL byte: {text!r}")
    if "\\" in text:
        if not convert_backslashes:
            raise ValueError(f"the key contains a backslash: {text!r}")
        text = text.replace("\\", "/")
    if text.startswith("/") and not strip_leading_slash:
        raise ValueError(f"the key is absolute: {text!r}")

    key = posixpath.normpath(text.lstrip("/")) if text.strip("/") else "."
    if key == ".." or key.startswith("../"):
        raise ValueError(f"path traversal attempt rejected: {text!r}")
    if key == ".":
        if not allow_empty:
            raise ValueError("the key is empty")
        return ""
    return key


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "path_relative_clean",
]
