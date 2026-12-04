# =============================================================================
# Docstring
# =============================================================================

"""
Zip Member Read Module
======================

Read one member of a zip archive with size and compression-ratio limits.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import zipfile

# =============================================================================
# Constants
# =============================================================================

#: The largest member read when no limit is given (2 MiB).
DEFAULT_MAX_MEMBER_SIZE: int = 2 * 1024 * 1024

_CHUNK_SIZE: int = 64 * 1024

_READ_ERRORS: tuple[type[BaseException], ...] = (
    zipfile.BadZipFile,
    OSError,
    ValueError,
    NotImplementedError,
    RuntimeError,
    EOFError,
)

_MEMBER_ERRORS: tuple[type[BaseException], ...] = (
    KeyError,
    *_READ_ERRORS,
)

# =============================================================================
# Functions
# =============================================================================


def zip_read_member(
    archive: zipfile.ZipFile,
    name: str,
    *,
    max_size: int = DEFAULT_MAX_MEMBER_SIZE,
    max_ratio: float | None = None,
    strict: bool = False,
) -> bytes | None:
    """
    Return the bytes of member ``name``, or ``None``.

    The declared size (and ratio) are checked before anything is inflated,
    then at most ``max_size + 1`` bytes are inflated, so a zip bomb (also
    one that lies about its size) stops at the limit.

    Args:
        archive: An open zip archive.
        name: The member's name.
        max_size: The largest member accepted, in bytes.
        max_ratio: The largest uncompressed/compressed ratio accepted
            (``None``: not checked).
        strict: Raise instead of returning ``None``.

    Returns:
        The member's bytes; ``None`` (unless strict) when it is missing, a
        folder, unreadable, or over a limit.

    Raises:
        KeyError: (strict) The member does not exist.
        ValueError: (strict) The member is a folder or over a limit.
        zipfile.BadZipFile: (strict) The member cannot be read; other read
            errors (``OSError``, ``NotImplementedError`` …) pass too.

    Example:
        >>> import io, zipfile
        >>> buf = io.BytesIO()
        >>> with zipfile.ZipFile(buf, "w") as z:
        ...     z.writestr("a.txt", b"hi")
        >>> zip_read_member(zipfile.ZipFile(buf), "a.txt")
        b'hi'

    """
    try:
        return _read(archive, name, max_size, max_ratio)
    except _MEMBER_ERRORS:
        if strict:
            raise
        return None


def _read(
    archive: zipfile.ZipFile,
    name: str,
    max_size: int,
    max_ratio: float | None,
) -> bytes:
    """Read the member, raising on any problem."""
    info = archive.getinfo(name)
    if info.is_dir():
        raise ValueError(f"archive member {name!r} is a folder")
    if info.file_size > max_size:
        raise ValueError(
            f"archive member {name!r} is too large "
            f"({info.file_size} bytes, limit {max_size})",
        )
    if (
        max_ratio is not None
        and info.file_size / max(info.compress_size, 1) > max_ratio
    ):
        raise ValueError(
            f"archive member {name!r} has a suspicious compression ratio "
            f"(limit {max_ratio})",
        )
    chunks: list[bytes] = []
    total = 0
    with archive.open(info, "r") as member:
        while chunk := member.read(_CHUNK_SIZE):
            total += len(chunk)
            if total > max_size:
                raise ValueError(
                    f"archive member {name!r} is too large "
                    f"(more than {max_size} bytes)",
                )
            chunks.append(chunk)
    return b"".join(chunks)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "zip_read_member",
]
