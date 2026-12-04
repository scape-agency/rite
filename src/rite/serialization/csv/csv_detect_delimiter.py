# =============================================================================
# Docstring
# =============================================================================

"""
CSV Detect Delimiter Module
===========================

Pick the delimiter from a file name's extension.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os

# =============================================================================
# Functions
# =============================================================================


def csv_detect_delimiter(filename: str | os.PathLike[str]) -> str:
    r"""
    Return the delimiter a file name's extension implies.

    ``.tsv`` and ``.tab`` (any case) give a tab, anything else a comma. To
    detect the delimiter from the content use :func:`csv_sniff_dialect`.

    Args:
        filename: File name or path.

    Returns:
        ``"\t"`` or ``","``.

    Examples:
        >>> csv_detect_delimiter("data.csv")
        ','
        >>> csv_detect_delimiter("DATA.TSV")
        '\t'

    """
    if os.fspath(filename).lower().endswith((".tsv", ".tab")):
        return "\t"
    return ","


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_detect_delimiter",
]
