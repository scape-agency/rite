# =============================================================================
# Test: server_sqlite
# =============================================================================

"""
Tests for rite.net.servers.server_sqlite.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.servers.server_sqlite import (
    SQLiteServer,
)

# =============================================================================
# Test Class: SQLiteServer
# =============================================================================


class TestSQLiteServer:
    """Tests for SQLiteServer class."""

    def test_instantiation(self) -> None:
        """Test SQLiteServer can be instantiated."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            assert instance is not None
            assert instance.db_path == tmp.name

    def test_execute_query(self) -> None:
        """Test SQLiteServer.execute_query() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            instance.execute_query("INSERT INTO test VALUES (1, 'test')")
            # Should not raise

    def test_fetch_all(self) -> None:
        """Test SQLiteServer.fetch_all() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            instance.execute_query("INSERT INTO test VALUES (1, 'test1')")
            instance.execute_query("INSERT INTO test VALUES (2, 'test2')")
            result = instance.fetch_all("SELECT * FROM test")
            assert len(result) == 2

    def test_fetch_one(self) -> None:
        """Test SQLiteServer.fetch_one() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            instance.execute_query("INSERT INTO test VALUES (1, 'test')")
            result = instance.fetch_one("SELECT * FROM test WHERE id=1")
            assert result is not None

    def test_insert(self) -> None:
        """Test SQLiteServer.insert() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            instance.insert("test", {"id": 1, "name": "test"})
            result = instance.fetch_all("SELECT * FROM test")
            assert len(result) == 1

    def test_update(self) -> None:
        """Test SQLiteServer.update() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            instance.execute_query("INSERT INTO test VALUES (1, 'test')")
            instance.update("test", {"name": "updated"}, "id=1")
            result = instance.fetch_one("SELECT name FROM test WHERE id=1")
            assert result[0] == "updated"

    def test_delete(self) -> None:
        """Test SQLiteServer.delete() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            instance.execute_query("INSERT INTO test VALUES (1, 'test')")
            instance.delete("test", "id=1")
            result = instance.fetch_all("SELECT * FROM test")
            assert len(result) == 0

    def test_transaction(self) -> None:
        """Test SQLiteServer.transaction() method."""
        # Import | Standard Library
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query("CREATE TABLE test (id INTEGER, name TEXT)")
            queries = [
                ("INSERT INTO test VALUES (?, ?)", (1, "test1")),
                ("INSERT INTO test VALUES (?, ?)", (2, "test2")),
            ]
            instance.transaction(queries)
            result = instance.fetch_all("SELECT * FROM test")
            assert len(result) == 2

    def test_transaction_rollback_on_error(self) -> None:
        """Test SQLiteServer.transaction() rolls back on error."""
        # Import | Standard Library
        import sqlite3
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            instance = SQLiteServer(tmp.name)
            instance.execute_query(
                "CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT)"
            )
            instance.execute_query("INSERT INTO test VALUES (1, 'test1')")
            queries = [
                ("INSERT INTO test VALUES (?, ?)", (2, "test2")),
                # This should fail due to duplicate primary key
                ("INSERT INTO test VALUES (?, ?)", (1, "duplicate")),
            ]
            with pytest.raises(sqlite3.Error):
                instance.transaction(queries)
            # Check that first insert was rolled back
            result = instance.fetch_all("SELECT * FROM test")
            assert len(result) == 1


# =============================================================================
# Test Functions: fixes
# =============================================================================


def _db(tmp_path: object) -> SQLiteServer:
    """Return a server on a fresh database with one table."""
    server = SQLiteServer(str(tmp_path) + "/t.db")  # type: ignore[operator]
    server.execute_query("CREATE TABLE t (id INTEGER PRIMARY KEY, name TEXT)")
    return server


def test_fetch_one_empty_and_rows_from_non_select(tmp_path: object) -> None:
    """fetch_one gives None for no rows; WITH/PRAGMA/RETURNING give rows."""
    server = _db(tmp_path)
    assert server.fetch_one("SELECT * FROM t") is None
    server.insert("t", {"id": 1, "name": "a"})
    assert server.fetch_one("SELECT name FROM t WHERE id = ?", (1,)) == ("a",)
    assert server.fetch_all("WITH x AS (SELECT 1) SELECT * FROM x") == [(1,)]
    assert server.fetch_all("PRAGMA table_info(t)")
    assert server.fetch_all("CREATE TABLE u (a)") == []


def test_update_and_delete_with_parameters(tmp_path: object) -> None:
    """Conditions take parameters; clashes are refused."""
    server = _db(tmp_path)
    server.insert("t", {"id": 1, "name": "a"})
    server.insert("t", {"id": 2, "name": "b"})
    server.update("t", {"name": "z"}, "id = :key", {"key": 2})
    assert server.fetch_all("SELECT name FROM t ORDER BY id") == [
        ("a",),
        ("z",),
    ]
    with pytest.raises(ValueError, match="clash"):
        server.update("t", {"name": "q"}, "name = :name", {"name": "a"})
    server.delete("t", "id = ?", (1,))
    assert server.fetch_all("SELECT id FROM t") == [(2,)]


@pytest.mark.security
@pytest.mark.parametrize(
    "table,data",
    [
        ("t; DROP TABLE t", {"id": 1}),
        ("t", {"id) VALUES (1); DROP TABLE t; --": 1}),
        ("", {"id": 1}),
        ("t", {}),
        ("1t", {"id": 1}),
    ],
)
def test_insert_refuses_bad_identifiers(
    tmp_path: object, table: str, data: dict[str, int]
) -> None:
    """Table and column names must be plain identifiers."""
    server = _db(tmp_path)
    with pytest.raises(ValueError):
        server.insert(table, data)
    with pytest.raises(ValueError):
        server.update(table, data, "1 = 1")
    assert server.fetch_all("SELECT * FROM t") == []


def test_delete_refuses_bad_table(tmp_path: object) -> None:
    """delete checks the table name too."""
    server = _db(tmp_path)
    with pytest.raises(ValueError):
        server.delete("t --", "1 = 1")
    with pytest.raises(ValueError):
        SQLiteServer._identifier(5)  # type: ignore[arg-type]


def test_sql_error_is_logged_and_raised(tmp_path: object) -> None:
    """A failing statement raises sqlite3.Error."""
    # Import | Standard Library
    import sqlite3

    server = _db(tmp_path)
    with pytest.raises(sqlite3.Error):
        server.fetch_all("SELECT * FROM missing")
