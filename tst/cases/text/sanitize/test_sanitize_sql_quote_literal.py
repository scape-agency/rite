# =============================================================================
# Test: sanitize_sql_quote_literal
# =============================================================================

"""
Tests for rite.text.sanitize.sql_quote_literal.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from contextlib import closing
from decimal import Decimal
import sqlite3
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_sql_quote_literal import sql_quote_literal

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "dialect", "expected"),
    [
        (None, "ansi", "NULL"),
        (True, "ansi", "TRUE"),
        (False, "sqlite", "FALSE"),
        (42, "ansi", "42"),
        (-7, "ansi", "(-7)"),
        (2.5, "duckdb", "2.5"),
        (-0.5, "ansi", "(-0.5)"),
        (1e16, "ansi", "1e+16"),
        (Decimal("1.10"), "postgresql", "1.10"),
        (Decimal("-3"), "ansi", "(-3)"),
        ("it's", "ansi", "'it''s'"),
        ("a\\b", "postgresql", "'a\\b'"),
        ("a\\'b", "mysql", "'a\\\\''b'"),
        ("", "ansi", "''"),
    ],
)
def test_sql_quote_literal(value: Any, dialect: str, expected: str) -> None:
    """Scalars become literals; strings are quoted with quotes doubled."""
    assert sql_quote_literal(value, dialect=dialect) == expected


@pytest.mark.parametrize(
    ("value", "match"),
    [
        (float("nan"), "finite"),
        (float("-inf"), "finite"),
        (Decimal("NaN"), "finite"),
        (Decimal("Infinity"), "finite"),
        ("a\x00b", "NUL"),
    ],
)
def test_sql_quote_literal_refuses(value: Any, match: str) -> None:
    """NaN, infinities and NUL raise ValueError."""
    with pytest.raises(ValueError, match=match):
        sql_quote_literal(value)


@pytest.mark.parametrize("value", [b"x", [1], object()])
def test_sql_quote_literal_refuses_type(value: Any) -> None:
    """Other types raise TypeError."""
    with pytest.raises(TypeError, match="no SQL literal"):
        sql_quote_literal(value)


def test_sql_quote_literal_refuses_dialect() -> None:
    """An unknown dialect raises ValueError."""
    with pytest.raises(ValueError, match="unknown SQL dialect"):
        sql_quote_literal("x", dialect="oracle")


def test_sql_quote_literal_round_trips_in_sqlite() -> None:
    """SQLite reads every literal back as the value."""
    values: list[Any] = ["it's", "--", "a\\'b", -3, 2.5, -0.25, None]
    with closing(sqlite3.connect(":memory:")) as db:
        for value in values:
            row = db.execute(f"SELECT {sql_quote_literal(value)}").fetchone()
            assert row[0] == value
        # A negative literal after a minus is not a comment.
        assert db.execute(f"SELECT 1-{sql_quote_literal(-1)}").fetchone()[
            0
        ] == (2)
