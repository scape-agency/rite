# =============================================================================
# Docstring
# =============================================================================

"""
Xlsx Formula Module
===================

A formula cell read from a workbook: its formula and its cached value.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from dataclasses import dataclass
from typing import Any

# =============================================================================
# Classes
# =============================================================================


@dataclass(frozen=True)
class XlsxFormula:
    """
    A formula cell, as :func:`xlsx_read_rows` gives it with ``formulas``.

    Attributes:
        text: The formula with a leading ``=`` (``"=SUM(A1:A3)"``). A cell
            that shares the formula of another cell holds only ``"="``.
        value: The value the workbook last calculated (``None`` when it
            was not saved), read like any other cell.

    Example:
        >>> str(XlsxFormula("=1+1", 2))
        '=1+1'
    """

    text: str
    value: Any = None

    def __str__(self) -> str:
        """Return the formula."""
        return self.text


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "XlsxFormula",
]
