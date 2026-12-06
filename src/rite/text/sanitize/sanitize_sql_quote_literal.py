# =============================================================================
# Docstring
# =============================================================================

"""
SQL Quote Literal
=================

Write a Python scalar as a SQL literal.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
import math
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The dialects; ``mysql`` reads a backslash in a string as an escape.
_DIALECTS: frozenset[str] = frozenset(
    {"ansi", "duckdb", "mysql", "postgresql", "sqlite"}
)

# =============================================================================
# Functions
# =============================================================================


def sql_quote_literal(value: Any, *, dialect: str = "ansi") -> str:
    """
    Return ``value`` as a SQL literal.

    ``None`` is ``NULL``, booleans ``TRUE`` and ``FALSE``, integers,
    floats and decimals their digits (a negative number in
    parentheses, so ``a-`` followed by it cannot become a ``--``
    comment) and strings go between single quotes with every quote
    doubled. MySQL also reads a backslash as an escape (unless
    ``NO_BACKSLASH_ESCAPES`` is on), so ``dialect="mysql"`` doubles
    those too. Use it only where a statement cannot take a bound
    parameter (DuckDB file paths, generated DDL, CQL2 filters).

    Args:
        value: ``None``, a ``bool``, ``int``, ``float``, ``Decimal``
            or ``str``.
        dialect: ``"ansi"``, ``"postgresql"``, ``"sqlite"``,
            ``"duckdb"`` or ``"mysql"``.

    Returns:
        The literal.

    Raises:
        TypeError: For any other type.
        ValueError: For an unknown dialect, a NaN or infinite number
            (SQL reads ``nan`` and ``inf`` as column names), or a NUL
            character in a string.

    Examples:
        >>> sql_quote_literal("it's")
        "'it''s'"
        >>> sql_quote_literal(-2.5)
        '(-2.5)'
        >>> sql_quote_literal(None)
        'NULL'
    """
    if dialect not in _DIALECTS:
        raise ValueError(f"unknown SQL dialect {dialect!r}")
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, str):
        if "\x00" in value:
            raise ValueError("an SQL literal cannot hold a NUL character")
        text = value.replace("'", "''")
        if dialect == "mysql":
            text = text.replace("\\", "\\\\")
        return f"'{text}'"
    if isinstance(value, int):
        digits = str(value)
    elif isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"an SQL number must be finite, not {value!r}")
        digits = repr(value)
    elif isinstance(value, Decimal):
        if not value.is_finite():
            raise ValueError(f"an SQL number must be finite, not {value!r}")
        digits = str(value)
    else:
        raise TypeError(
            f"no SQL literal for a {type(value).__name__}: {value!r}"
        )
    return f"({digits})" if digits.startswith("-") else digits


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["sql_quote_literal"]
