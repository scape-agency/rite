# =============================================================================
# Docstring
# =============================================================================

"""
XLSX Sheet Name Module
======================

Turn a title into a worksheet name Excel accepts.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

#: The longest sheet name, in UTF-16 code units.
XLSX_MAX_SHEET_NAME: int = 31

#: The name used when nothing usable is left.
XLSX_DEFAULT_SHEET_NAME: str = "Sheet1"

# Characters Excel forbids, control characters and lone surrogates.
_BAD = re.compile("[][:*?/\\\\\x00-\x1f\x7f\ud800-\udfff\ufffe\uffff]")

# =============================================================================
# Functions
# =============================================================================


def xlsx_sheet_name(title: str) -> str:
    r"""
    Return a valid Excel worksheet name for ``title``.

    ``[ ] : * ? / \``, control characters, lone surrogates and the
    non-characters U+FFFE/U+FFFF are dropped; surrounding spaces and the
    apostrophes Excel refuses at either end are stripped; the name is cut
    to 31 UTF-16 code units (never splitting a surrogate pair). An empty
    result, or Excel's reserved ``History`` (any case), gives
    ``"Sheet1"``. Names are not made unique.

    Args:
        title: The title.

    Returns:
        The sheet name.

    Examples:
        >>> xlsx_sheet_name("Q1/Q2: results?")
        'Q1Q2 results'
        >>> xlsx_sheet_name("'quoted'")
        'quoted'
        >>> xlsx_sheet_name("history")
        'Sheet1'
    """
    name = _BAD.sub("", title).strip().strip("'").strip()
    while len(name.encode("utf-16-le")) // 2 > XLSX_MAX_SHEET_NAME:
        name = name[:-1]
    name = name.rstrip().rstrip("'")
    if not name.strip() or name.lower() == "history":
        return XLSX_DEFAULT_SHEET_NAME
    return name


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "XLSX_DEFAULT_SHEET_NAME",
    "XLSX_MAX_SHEET_NAME",
    "xlsx_sheet_name",
]
