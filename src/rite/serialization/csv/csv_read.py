# =============================================================================
# Docstring
# =============================================================================

"""
CSV Read Module
===============

Read a CSV file into a list of dictionaries.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import csv
from pathlib import Path
from typing import Any

# Import | Local Modules
from .csv_sniff_dialect import csv_sniff_dialect

# =============================================================================
# Functions
# =============================================================================


def csv_read(
    path: str | Path,
    delimiter: str | None = ",",
    *,
    encoding: str = "utf-8-sig",
) -> list[dict[str, Any]]:
    r"""
    Read a CSV file to a list of dictionaries (the first row is the header).

    The file is opened with ``newline=""`` (so quoted line breaks survive)
    and, by default, as UTF-8 with an optional byte order mark (an Excel
    export's first header is ``name``, not ``\ufeffname``).

    Args:
        path: The CSV file.
        delimiter: The field separator; ``None`` sniffs the dialect
            (:func:`csv_sniff_dialect`).
        encoding: The text encoding.

    Returns:
        One dictionary per data row.

    Example:
        >>> csv_read("data.csv")  # doctest: +SKIP
        [{'col1': 'val1', 'col2': 'val2'}]

    """
    with Path(path).open("r", encoding=encoding, newline="") as handle:
        if delimiter is None:
            dialect = csv_sniff_dialect(handle.read())
            handle.seek(0)
            reader = csv.DictReader(handle, dialect=dialect)
        else:
            reader = csv.DictReader(handle, delimiter=delimiter)
        return [dict(row) for row in reader]


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_read",
]
