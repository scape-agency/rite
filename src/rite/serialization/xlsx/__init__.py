# =============================================================================
# Docstring
# =============================================================================

"""
XLSX Helpers
============

Read ``.xlsx`` workbooks with the standard library only: sheet names and
the rows of a sheet, as stored text or typed values, within size limits
and without DTDs.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .xlsx_column_index import xlsx_column_index, XLSX_MAX_COLUMNS
from .xlsx_error import XlsxError
from .xlsx_formula import XlsxFormula
from .xlsx_read_rows import xlsx_read_rows
from .xlsx_sheet_names import xlsx_sheet_names

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "XLSX_MAX_COLUMNS",
    "XlsxError",
    "XlsxFormula",
    "xlsx_column_index",
    "xlsx_read_rows",
    "xlsx_sheet_names",
]
