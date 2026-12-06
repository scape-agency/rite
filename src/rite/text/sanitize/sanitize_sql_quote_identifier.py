# =============================================================================
# Docstring
# =============================================================================

"""
SQL Quote Identifier
====================

Quote a table, column or channel name as a SQL identifier.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# =============================================================================
# Constants
# =============================================================================

#: The quote character of each dialect.
_QUOTES: dict[str, str] = {
    "ansi": '"',
    "duckdb": '"',
    "postgresql": '"',
    "sqlite": '"',
    "mysql": "`",
}

# =============================================================================
# Functions
# =============================================================================


def sql_quote_identifier(
    name: str,
    *,
    dialect: str = "ansi",
    max_bytes: int | None = None,
) -> str:
    """
    Return ``name`` as a quoted SQL identifier.

    The name goes between double quotes (the SQL standard, PostgreSQL,
    SQLite, DuckDB) or backticks (``dialect="mysql"``, which reads
    double quotes as strings unless ``ANSI_QUOTES`` is on), with every
    quote inside doubled, so any name stays one identifier. Use it
    only where a statement cannot take a bound parameter (table and
    column names, ``LISTEN`` channels); values go in as parameters.

    Args:
        name: The identifier.
        dialect: ``"ansi"``, ``"postgresql"``, ``"sqlite"``,
            ``"duckdb"`` or ``"mysql"``.
        max_bytes: The longest name in UTF-8 bytes (PostgreSQL cuts
            names after 63 bytes without an error), or ``None``.

    Returns:
        The quoted identifier.

    Raises:
        TypeError: When ``name`` is not a string.
        ValueError: For an unknown dialect, an empty name, a NUL
            character, a lone surrogate or a name over ``max_bytes``.

    Examples:
        >>> sql_quote_identifier('a"b')
        '"a""b"'
        >>> sql_quote_identifier("order", dialect="mysql")
        '`order`'
    """
    if not isinstance(name, str):
        raise TypeError(f"an SQL identifier is a string, not {name!r}")
    quote = _QUOTES.get(dialect)
    if quote is None:
        raise ValueError(f"unknown SQL dialect {dialect!r}")
    if not name:
        raise ValueError("an SQL identifier cannot be empty")
    if "\x00" in name:
        raise ValueError("an SQL identifier cannot hold a NUL character")
    try:
        size = len(name.encode("utf-8"))
    except UnicodeEncodeError:
        raise ValueError(
            "an SQL identifier cannot hold a lone surrogate"
        ) from None
    if max_bytes is not None and size > max_bytes:
        raise ValueError(
            f"an SQL identifier is at most {max_bytes} bytes, not {size}"
        )
    return quote + name.replace(quote, quote * 2) + quote


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["sql_quote_identifier"]
