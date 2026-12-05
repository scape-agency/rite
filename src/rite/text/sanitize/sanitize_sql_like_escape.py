# =============================================================================
# Docstring
# =============================================================================

"""
SQL LIKE Escape
===============

Escape the wildcards of a text for a SQL ``LIKE`` pattern.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def sql_like_escape(text: Any, escape: str = "\\") -> str:
    r"""
    Return ``text`` with the ``LIKE`` wildcards escaped.

    ``%`` and ``_`` (and the escape character itself) get ``escape``
    in front, so the text matches literally inside a ``LIKE`` or
    ``ILIKE`` pattern: ``"%" + sql_like_escape(term) + "%"``. The
    statement must name the escape character (``LIKE %s ESCAPE
    '\\'``): PostgreSQL and MySQL default to a backslash, SQLite
    and the SQL standard have none. The value still goes in as a
    bound parameter; this is not quoting.

    Args:
        text: The search text (``None`` gives ``""``; others
            ``str()``).
        escape: The escape character (one character).

    Returns:
        The escaped text.

    Raises:
        ValueError: When ``escape`` is not one character.

    Examples:
        >>> sql_like_escape("50%_off")
        '50\\%\\_off'
        >>> sql_like_escape("a!b%", escape="!")
        'a!!b!%'
    """
    if not isinstance(escape, str) or len(escape) != 1:
        raise ValueError(f"escape must be one character, not {escape!r}")
    value = "" if text is None else str(text)
    return "".join(
        escape + char if char in ("%", "_", escape) else char for char in value
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["sql_like_escape"]
