# =============================================================================
# Test: sanitize_sql_like_escape
# =============================================================================

"""
Tests for rite.text.sanitize.sql_like_escape.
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
from rite.text.sanitize.sanitize_sql_like_escape import sql_like_escape

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "escape", "expected"),
    [
        ("plain", "\\", "plain"),
        ("50%", "\\", "50\\%"),
        ("a_b", "\\", "a\\_b"),
        ("back\\slash", "\\", "back\\\\slash"),
        ("\\%", "\\", "\\\\\\%"),
        ("a!b%c_", "!", "a!!b!%c!_"),
        ("a\\b", "!", "a\\b"),
        (None, "\\", ""),
        (7, "\\", "7"),
    ],
)
def test_sql_like_escape(text: object, escape: str, expected: str) -> None:
    """Wildcards and the escape character get the escape in front."""
    assert sql_like_escape(text, escape) == expected


@pytest.mark.parametrize("escape", ["", "ab", None])
def test_sql_like_escape_refuses(escape: object) -> None:
    """The escape must be one character."""
    with pytest.raises(ValueError, match="one character"):
        sql_like_escape("x", escape)  # type: ignore[arg-type]


def test_sql_like_escape_in_sqlite() -> None:
    """The escaped text matches only itself in a LIKE pattern."""
    rows = ["50% off", "500 off", "a_b", "axb"]
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE t (v TEXT)")
        db.executemany("INSERT INTO t VALUES (?)", [(r,) for r in rows])

        def search(term: str) -> list[str]:
            pattern = "%" + sql_like_escape(term) + "%"
            found = db.execute(
                "SELECT v FROM t WHERE v LIKE ? ESCAPE '\\' ORDER BY v",
                (pattern,),
            )
            return [row[0] for row in found]

        assert search("50%") == ["50% off"]
        assert search("a_b") == ["a_b"]
