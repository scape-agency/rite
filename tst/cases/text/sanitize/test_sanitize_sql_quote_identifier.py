# =============================================================================
# Test: sanitize_sql_quote_identifier
# =============================================================================

"""
Tests for rite.text.sanitize.sql_quote_identifier.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from contextlib import closing
import sqlite3

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_sql_quote_identifier import (
    sql_quote_identifier,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("name", "dialect", "expected"),
    [
        ("users", "ansi", '"users"'),
        ('a"b', "postgresql", '"a""b"'),
        ('"', "sqlite", '""""'),
        ("my table", "duckdb", '"my table"'),
        ("a`b", "mysql", "`a``b`"),
        ('a"b', "mysql", '`a"b`'),
        ("naïve", "ansi", '"naïve"'),
    ],
)
def test_sql_quote_identifier(name: str, dialect: str, expected: str) -> None:
    """Quotes inside are doubled, the dialect picks the quote."""
    assert sql_quote_identifier(name, dialect=dialect) == expected


def test_sql_quote_identifier_max_bytes() -> None:
    """The limit counts UTF-8 bytes (PostgreSQL's 63)."""
    assert sql_quote_identifier("a" * 63, max_bytes=63) == '"' + "a" * 63 + '"'
    with pytest.raises(ValueError, match="at most 63 bytes, not 64"):
        sql_quote_identifier("é" * 32, max_bytes=63)


@pytest.mark.parametrize(
    ("name", "dialect", "match"),
    [
        ("", "ansi", "empty"),
        ("a\x00b", "ansi", "NUL"),
        ("a\ud800", "ansi", "surrogate"),
        ("t", "oracle", "unknown SQL dialect"),
    ],
)
def test_sql_quote_identifier_refuses(
    name: str, dialect: str, match: str
) -> None:
    """Names a database cannot hold raise ValueError."""
    with pytest.raises(ValueError, match=match):
        sql_quote_identifier(name, dialect=dialect)


def test_sql_quote_identifier_refuses_non_string() -> None:
    """A name that is not a string raises TypeError."""
    with pytest.raises(TypeError, match="string"):
        sql_quote_identifier(5)  # type: ignore[arg-type]


def test_sql_quote_identifier_in_sqlite() -> None:
    """A hostile name stays one identifier."""
    name = 'x" (v); DROP TABLE t; --'
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE t (v TEXT)")
        db.execute(f"CREATE TABLE {sql_quote_identifier(name)} (v TEXT)")
        tables = {
            row[0] for row in db.execute("SELECT name FROM sqlite_master")
        }
    assert tables == {"t", name}
