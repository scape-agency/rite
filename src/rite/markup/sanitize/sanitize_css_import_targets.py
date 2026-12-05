# =============================================================================
# Docstring
# =============================================================================

"""
Sanitize CSS Import Targets
===========================

List the ``@import`` targets of a style sheet, as written, so a caller
can resolve them against the sheet's own address before fetching (or
refusing) them.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The most of a sheet read when no limit is given (1 MiB).
CSS_IMPORTS_MAX_SIZE: int = 1024 * 1024

_COMMENT = re.compile(r"/\*.*?\*/", re.S)
_IMPORT = re.compile(r"@import\s+(?:url\(\s*)?['\"]?([^'\")\s;]+)", re.I)

# =============================================================================
# Functions
# =============================================================================


def css_import_targets(
    css: Any,
    limit: int = 20,
    *,
    distinct: bool = True,
    max_size: int | None = CSS_IMPORTS_MAX_SIZE,
) -> list[str]:
    """
    Return the ``@import`` targets of ``css``, in order, as written.

    Comments are ignored. Both ``@import "x.css"`` and ``@import
    url(x.css)`` (quoted or not) count; media queries and layers after
    the target are not part of it. Nothing is resolved or fetched.

    Args:
        css: The style sheet (``None`` gives ``[]``; anything else
            ``str()``).
        limit: The most targets returned.
        distinct: Give each target once (its first place).
        max_size: Read only this many characters of the sheet, or
            ``None`` for all of it.

    Returns:
        The targets.

    Examples:
        >>> css_import_targets("@import 'a.css'; @import url(b.css) print;")
        ['a.css', 'b.css']
        >>> css_import_targets("/* @import 'old.css'; */ p{}")
        []
    """
    text = str(css or "")
    if max_size is not None:
        text = text[:max_size]
    found = (m.group(1) for m in _IMPORT.finditer(_COMMENT.sub(" ", text)))
    targets = list(dict.fromkeys(found)) if distinct else list(found)
    return targets[:limit]


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "CSS_IMPORTS_MAX_SIZE",
    "css_import_targets",
]
