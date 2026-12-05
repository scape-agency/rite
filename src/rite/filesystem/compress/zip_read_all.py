# =============================================================================
# Docstring
# =============================================================================

"""
Zip Read All Module
===================

Read every member of an untrusted zip archive into memory, within limits
on the member count, each member's size and the total size, refusing
unsafe and repeated member names.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
import re
from typing import BinaryIO
import zipfile
import zlib

# Import | Local Modules
from .zip_read_error import ZipReadError

# =============================================================================
# Constants
# =============================================================================

#: The most members read when no limit is given.
DEFAULT_MAX_MEMBERS: int = 1000

#: The largest member read when no limit is given (16 MiB).
DEFAULT_MAX_MEMBER_BYTES: int = 16 * 1024 * 1024

#: The largest total read when no limit is given (64 MiB).
DEFAULT_MAX_TOTAL_BYTES: int = 64 * 1024 * 1024

# A member name is relative, forward-slashed and never climbs out.
_UNSAFE_NAME = re.compile(r"(^/)|(^[A-Za-z]:)|\\|(^|/)\.\.?(/|$)|\x00")

_OPEN_ERRORS: tuple[type[BaseException], ...] = (
    zipfile.BadZipFile,
    ValueError,
    OSError,
)

_READ_ERRORS: tuple[type[BaseException], ...] = (
    zipfile.BadZipFile,
    NotImplementedError,
    RuntimeError,
    OSError,
    EOFError,
    zlib.error,
)

# =============================================================================
# Functions
# =============================================================================


def zip_read_all(
    source: bytes | bytearray | BinaryIO | zipfile.ZipFile,
    *,
    max_members: int = DEFAULT_MAX_MEMBERS,
    max_member_size: int = DEFAULT_MAX_MEMBER_BYTES,
    max_total_size: int = DEFAULT_MAX_TOTAL_BYTES,
) -> dict[str, bytes]:
    r"""
    Return every file member of a zip archive as ``{name: bytes}``.

    Folder entries are skipped (and not counted). More than
    ``max_members`` members, a name that is empty, absolute
    (``/x``, ``C:x``), holds a backslash, a ``.`` or ``..`` segment or a
    NUL, or appears twice, refuse the whole archive before anything is
    inflated. Sizes are measured while inflating, not taken from the
    archive's own headers: at most ``max_member_size + 1`` bytes of a
    member are inflated, so a zip bomb (also one that lies about its
    size) stops at the limit, and the running total is checked against
    ``max_total_size``.

    Args:
        source: The archive's bytes, a seekable binary file object, or an
            open :class:`zipfile.ZipFile` (left open).
        max_members: The most file members accepted.
        max_member_size: The largest member accepted, in bytes.
        max_total_size: The largest total of all members, in bytes.

    Returns:
        The members' bytes by name, in archive order.

    Raises:
        ZipReadError: (a ``ValueError``) With ``reason`` ``"not_zip"``,
            ``"members"``, ``"unsafe_name"``, ``"duplicate"``,
            ``"unreadable"``, ``"member_size"`` or ``"total_size"``.

    Example:
        >>> buf = io.BytesIO()
        >>> with zipfile.ZipFile(buf, "w") as z:
        ...     z.writestr("a.txt", b"hi")
        ...     z.writestr("dir/b.txt", b"yo")
        >>> zip_read_all(buf.getvalue())
        {'a.txt': b'hi', 'dir/b.txt': b'yo'}
    """
    if isinstance(source, zipfile.ZipFile):
        return _read_members(
            source, max_members, max_member_size, max_total_size
        )
    stream = (
        io.BytesIO(source)
        if isinstance(source, (bytes, bytearray))
        else source
    )
    try:
        archive = zipfile.ZipFile(stream)
    except _OPEN_ERRORS as error:
        raise ZipReadError(
            f"not a zip archive ({error})", "not_zip"
        ) from error
    with archive:
        return _read_members(
            archive, max_members, max_member_size, max_total_size
        )


def _read_members(
    archive: zipfile.ZipFile,
    max_members: int,
    max_member_size: int,
    max_total_size: int,
) -> dict[str, bytes]:
    """Check the names, then read the members within the limits."""
    infos = [info for info in archive.infolist() if not info.is_dir()]
    if len(infos) > max_members:
        raise ZipReadError(
            f"too many members in the archive ({len(infos)})",
            "members",
            count=len(infos),
        )
    seen: set[str] = set()
    for info in infos:
        name = info.filename
        if not name or _UNSAFE_NAME.search(name):
            raise ZipReadError(
                f"unsafe member name in the archive: {name!r}",
                "unsafe_name",
                name,
            )
        if name in seen:
            raise ZipReadError(
                f"{name} appears twice in the archive", "duplicate", name
            )
        seen.add(name)
    members: dict[str, bytes] = {}
    total = 0
    for info in infos:
        name = info.filename
        try:
            with archive.open(info) as member:
                body = member.read(max_member_size + 1)
        except _READ_ERRORS as error:
            raise ZipReadError(
                f"cannot read {name} ({error})", "unreadable", name
            ) from error
        if len(body) > max_member_size:
            raise ZipReadError(f"{name} is too large", "member_size", name)
        total += len(body)
        if total > max_total_size:
            raise ZipReadError(
                "the archive is too large once unpacked", "total_size", name
            )
        members[name] = body
    return members


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DEFAULT_MAX_MEMBERS",
    "DEFAULT_MAX_MEMBER_BYTES",
    "DEFAULT_MAX_TOTAL_BYTES",
    "zip_read_all",
]
