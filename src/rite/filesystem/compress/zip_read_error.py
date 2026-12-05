# =============================================================================
# Docstring
# =============================================================================

"""
Zip Read Error Module
=====================

The error :func:`zip_read_all` raises, with a reason a caller can word.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Literal

# =============================================================================
# Types
# =============================================================================

#: Why an archive was refused.
ZipReadReason = Literal[
    "not_zip",
    "members",
    "unsafe_name",
    "duplicate",
    "unreadable",
    "member_size",
    "total_size",
]

# =============================================================================
# Classes
# =============================================================================


class ZipReadError(ValueError):
    """
    Raised when a zip archive cannot be read within its limits.

    ``reason`` says why, so a caller can word its own message:
    ``"not_zip"`` (not a zip archive), ``"members"`` (too many members),
    ``"unsafe_name"`` (an absolute, drive-letter, backslashed, ``.``/``..``
    or NUL-holding member name), ``"duplicate"`` (a name that appears
    twice), ``"unreadable"`` (a member that cannot be inflated),
    ``"member_size"`` (a member over its limit) or ``"total_size"`` (all
    members together over theirs). The underlying error, if any, is the
    ``__cause__``.

    Attributes:
        reason: Why the archive was refused.
        name: The member concerned, or ``None``.
        count: The number of members, for ``"members"``; else ``None``.
    """

    def __init__(
        self,
        message: str,
        reason: ZipReadReason,
        name: str | None = None,
        count: int | None = None,
    ) -> None:
        """
        Initialise the error.

        Args:
            message: The message.
            reason: Why the archive was refused.
            name: The member concerned.
            count: The number of members.
        """
        super().__init__(message)
        self.reason: ZipReadReason = reason
        self.name: str | None = name
        self.count: int | None = count


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "ZipReadError",
    "ZipReadReason",
]
