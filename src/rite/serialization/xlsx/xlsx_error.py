# =============================================================================
# Docstring
# =============================================================================

"""
Xlsx Error Module
=================

The error raised when a file is not a readable ``.xlsx`` workbook.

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

#: Why a workbook was refused.
XlsxErrorReason = Literal[
    "invalid",
    "not_xlsx",
    "unpacked_too_large",
    "missing_part",
    "too_large",
    "unreadable",
    "encoding",
    "dtd",
    "bad_xml",
    "no_sheet",
    "bad_reference",
]

# =============================================================================
# Classes
# =============================================================================


class XlsxError(ValueError):
    """
    Raised when a file is not a readable ``.xlsx`` workbook.

    Also when it is over a size limit, holds a DTD, or lacks the sheet
    asked for.

    ``reason`` says why, so a caller can word its own message:
    ``"not_xlsx"`` (not a zip package), ``"unpacked_too_large"`` (all
    parts together over ``max_unpacked_size``), ``"missing_part"`` (a part
    the workbook needs is absent), ``"too_large"`` (a part over
    ``max_part_size``), ``"unreadable"`` (a part that cannot be
    inflated), ``"encoding"`` (a part neither UTF-8 nor UTF-16),
    ``"dtd"`` (a DTD or entity declaration), ``"bad_xml"`` (a part that
    does not parse), ``"no_sheet"`` (no sheet by that index or name),
    ``"bad_reference"`` (a bad cell reference, column index, row number
    or shared string index) or ``"invalid"`` (the default, for an error
    raised without a reason).

    Attributes:
        reason: Why the workbook was refused.

    Examples:
        >>> XlsxError("missing part xl/workbook.xml", "missing_part").reason
        'missing_part'
        >>> XlsxError("not readable").reason
        'invalid'
    """

    def __init__(
        self, message: str, reason: XlsxErrorReason = "invalid"
    ) -> None:
        """
        Initialise the error.

        Args:
            message: The message.
            reason: Why the workbook was refused.
        """
        super().__init__(message)
        self.reason: XlsxErrorReason = reason


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "XlsxError",
    "XlsxErrorReason",
]
