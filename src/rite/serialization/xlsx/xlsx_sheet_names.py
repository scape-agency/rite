# =============================================================================
# Docstring
# =============================================================================

"""
Xlsx Sheet Names Module
=======================

The sheet names of an ``.xlsx`` workbook, read with the standard library
only.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from ._xlsx_package import (
    DEFAULT_MAX_PART_SIZE,
    DEFAULT_MAX_UNPACKED_SIZE,
    open_package,
    read_workbook,
    XlsxSource,
)

# =============================================================================
# Functions
# =============================================================================


def xlsx_sheet_names(
    source: XlsxSource,
    *,
    max_part_size: int = DEFAULT_MAX_PART_SIZE,
    max_unpacked_size: int | None = DEFAULT_MAX_UNPACKED_SIZE,
) -> list[str]:
    """
    Return the names of the sheets of a workbook, in workbook order.

    Hidden sheets and chart sheets are included.

    Args:
        source: A path, the workbook's bytes, or a binary file.
        max_part_size: The largest XML part read, unpacked, in bytes.
        max_unpacked_size: The largest unpacked workbook accepted (the
            sum of the declared member sizes; ``None``: not checked).

    Returns:
        The sheet names.

    Raises:
        XlsxError: (a ``ValueError``) When the file is not a readable
            workbook, a part holds a DTD, or a limit is exceeded.

    Example:
        >>> try:
        ...     xlsx_sheet_names(b"not a zip")
        ... except ValueError as error:
        ...     print(error)
        not an .xlsx workbook
    """
    with open_package(source, max_unpacked_size) as archive:
        workbook = read_workbook(archive, max_part_size)
    return [sheet.name for sheet in workbook.sheets]


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "xlsx_sheet_names",
]
