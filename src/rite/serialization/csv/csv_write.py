# =============================================================================
# Docstring
# =============================================================================

"""
CSV Write Module
================

Write a list of dictionaries to a CSV file, formula-safe by default.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Mapping, Sequence
import csv
from pathlib import Path
from typing import Any

# Import | Local Modules
from .csv_neutralise_row import csv_neutralise_row

# =============================================================================
# Functions
# =============================================================================


def csv_write(
    path: str | Path,
    data: Sequence[Mapping[str, Any]],
    delimiter: str = ",",
    *,
    fieldnames: Sequence[str] | None = None,
    bom: bool = False,
    neutralise: bool = True,
    keep_number_strings: bool = False,
    encoding: str = "utf-8",
) -> None:
    """
    Write rows (dictionaries) to a CSV file with a header line.

    The columns are ``fieldnames``, or else every key of every row in the
    order first seen (a key missing from a row gives an empty cell; with
    explicit ``fieldnames`` an unknown key raises ``ValueError``). Parent
    folders are created. With no rows and no ``fieldnames`` nothing is
    written.

    Args:
        path: The output file.
        data: The rows.
        delimiter: The field separator.
        fieldnames: The columns, in order.
        bom: Start with a UTF-8 byte order mark, so Excel reads accents.
        neutralise: Neutralise formula cells (header included), see
            :func:`csv_neutralise`.
        keep_number_strings: See :func:`csv_neutralise`.
        encoding: The text encoding.

    Raises:
        ValueError: If a row has a key not in ``fieldnames``.

    Example:
        >>> csv_write("out.csv", [{"a": 1}, {"a": 2, "b": "=x"}])  # doctest: +SKIP

    """
    if fieldnames is None:
        if not data:
            return
        columns: list[str] = []
        for row in data:
            columns.extend(key for key in row if key not in columns)
    else:
        columns = list(fieldnames)

    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding=encoding, newline="") as handle:
        if bom:
            handle.write("\ufeff")
        writer = csv.DictWriter(
            handle,
            fieldnames=columns,
            delimiter=delimiter,
            restval="",
        )
        header = dict(zip(columns, columns))
        rows: list[Mapping[str, Any]] = [header, *data]
        for row in rows:
            writer.writerow(
                csv_neutralise_row(
                    row, keep_number_strings=keep_number_strings
                )
                if neutralise
                else row
            )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_write",
]
