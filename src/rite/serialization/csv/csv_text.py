# =============================================================================
# Docstring
# =============================================================================

"""
CSV Text Module
===============

Build a whole CSV document in memory, formula-safe by default.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import csv
import io
from typing import Any

# Import | Local Modules
from .csv_neutralise_row import csv_neutralise_row

# =============================================================================
# Functions
# =============================================================================


def csv_text(
    header: Iterable[Any] | None,
    rows: Iterable[Iterable[Any]],
    *,
    delimiter: str = ",",
    newline: str = "\r\n",
    bom: bool = False,
    neutralise: bool = True,
    keep_number_strings: bool = False,
) -> str:
    r"""
    Return a CSV document: the header (if any), then every row.

    Cells are quoted only when needed (a delimiter, quote or line break),
    quotes doubled. ``None`` is an empty cell.

    Args:
        header: The column names, or ``None`` for no header line.
        rows: The rows, each an iterable of cells.
        delimiter: The field separator.
        newline: The line ending, also after the last line (RFC 4180's
            ``\r\n`` by default).
        bom: Start with a UTF-8 byte order mark, so Excel reads accents.
        neutralise: Neutralise formula cells (:func:`csv_neutralise`).
        keep_number_strings: See :func:`csv_neutralise`.

    Returns:
        The CSV text.

    Example:
        >>> csv_text(["name", "n"], [["=cmd", -1], ["a,b", None]])
        'name,n\r\n\'=cmd,-1\r\n"a,b",\r\n'

    """
    buffer = io.StringIO()
    writer = csv.writer(buffer, delimiter=delimiter, lineterminator=newline)
    lines: list[Iterable[Any]] = [] if header is None else [header]
    for line in [*lines, *rows]:
        cells = (
            csv_neutralise_row(line, keep_number_strings=keep_number_strings)
            if neutralise
            else ["" if cell is None else cell for cell in line]
        )
        writer.writerow(cells)
    return ("\ufeff" if bom else "") + buffer.getvalue()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_text",
]
