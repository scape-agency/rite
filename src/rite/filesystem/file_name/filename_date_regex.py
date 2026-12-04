# =============================================================================
# Docstring
# =============================================================================

"""
Filename Date Regex Module
==========================

Turn a ``strftime`` format into a regex that finds such a date in text.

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

#: Regex for each supported ``strftime`` directive.
DATE_DIRECTIVES: dict[str, str] = {
    "%%": "%",
    "%Y": r"\d{4}",
    "%y": r"\d{2}",
    "%m": r"\d{2}",
    "%d": r"\d{2}",
    "%H": r"\d{2}",
    "%I": r"\d{2}",
    "%M": r"\d{2}",
    "%S": r"\d{2}",
    "%f": r"\d{6}",
    "%j": r"\d{3}",
    "%U": r"\d{2}",
    "%W": r"\d{2}",
    "%w": r"\d",
    "%a": r"[^\W\d_]{3}",
    "%A": r"[^\W\d_]+",
    "%b": r"[^\W\d_]{3}",
    "%B": r"[^\W\d_]+",
    "%p": r"[AaPp][Mm]",
    "%z": r"[+-]\d{4}",
    "%Z": r"[A-Za-z]+",
}

_TOKEN = re.compile("|".join(re.escape(code) for code in DATE_DIRECTIVES))

# =============================================================================
# Functions
# =============================================================================


def filename_date_regex(date_format: str) -> re.Pattern[str]:
    """
    Compile a regex that matches dates written in ``date_format``.

    The 20 common directives are supported (``%Y %y %m %d %H %I %M %S %f
    %j %U %W %w %a %A %b %B %p %z %Z``, and ``%%``); everything else is
    matched literally. Directives are replaced in one left-to-right scan,
    so a literal ``%%Y`` stays the text ``%Y``. The whole date is group 1.

    Args:
        date_format: A ``strftime`` format.

    Returns:
        The compiled regex.

    Example:
        >>> filename_date_regex("%Y-%m-%d").search("db-2024-05-01.gz").group(1)
        '2024-05-01'

    """
    parts: list[str] = []
    position = 0
    for match in _TOKEN.finditer(date_format):
        parts.append(re.escape(date_format[position : match.start()]))
        code = match.group(0)
        parts.append(re.escape("%") if code == "%%" else DATE_DIRECTIVES[code])
        position = match.end()
    parts.append(re.escape(date_format[position:]))
    return re.compile("(" + "".join(parts) + ")")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DATE_DIRECTIVES",
    "filename_date_regex",
]
