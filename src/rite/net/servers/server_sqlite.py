# =============================================================================
# Docstring
# =============================================================================

"""
Rite - SQLite Server Module
============================

This module provides a simple SQLite server implementation using Python's
built-in sqlite3 library.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Mapping, Sequence
from contextlib import closing
import logging
import re
import sqlite3
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: A plain SQL identifier (table or column name).
_IDENTIFIER: re.Pattern[str] = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

_LOGGER = logging.getLogger(__name__)

# =============================================================================
# Classes
# =============================================================================


class SQLiteServer:
    """
    A small SQLite3 helper for executing queries and basic CRUD.

    Every call opens its own connection and closes it afterwards. Table
    and column names are checked to be plain identifiers; the ``condition``
    of :meth:`update` and :meth:`delete` is raw SQL, so pass values through
    their parameters, never by formatting them into the condition.

    Attributes
    ----------
        db_path (str): Path to the SQLite3 database file.

    Methods
    -------
        execute_query(query, params): Executes a SQL query with parameters.
        fetch_all(query, params): Fetches all rows from a SQL query.
        fetch_one(query, params): Fetches the first row (or None).
        insert(table, data_dict): Inserts data into a table.
        update(table, data_dict, condition, condition_params): Updates
            rows matching a condition.
        delete(table, condition, params): Deletes rows matching a
            condition.
        transaction(queries): Executes a series of queries in a transaction.
    """

    def __init__(self, db_path: str):
        """
        Initializes the SQLite3 server with the specified database path.

        Args:
            db_path (str): Path to the SQLite3 database file.
        """
        self.db_path = db_path

    @staticmethod
    def _identifier(name: str) -> str:
        """
        Return ``name`` when it is a plain SQL identifier.

        Args:
            name (str): A table or column name.

        Returns:
            The name.

        Raises:
            ValueError: The name is not a plain identifier.
        """
        if not isinstance(name, str) or not _IDENTIFIER.fullmatch(name):
            raise ValueError(f"not a plain SQL identifier: {name!r}")
        return name

    def _execute(
        self,
        query: str,
        params: Sequence[Any] | Mapping[str, Any] = (),
        commit: bool = False,
    ) -> Any:
        """
        Private method to execute a SQL query.

        Args:
            query (str): SQL query to execute.
            params: Parameters for the SQL query.
            commit (bool): Specifies whether to commit the transaction.

        Returns:
            The rows for a statement that returns rows (``SELECT``,
            ``WITH``, ``PRAGMA``, ``RETURNING``), else None.

        Raises:
            sqlite3.Error: If an error occurs during query execution.
        """
        try:
            with closing(sqlite3.connect(self.db_path)) as conn:
                cur = conn.cursor()
                cur.execute(query, params)
                rows = cur.fetchall() if cur.description is not None else None
                if commit:
                    conn.commit()
                return rows
        except sqlite3.Error as e:
            _LOGGER.error("SQLite error: %s", e)
            raise

    def execute_query(
        self,
        query: str,
        params: Sequence[Any] | Mapping[str, Any] = (),
    ) -> None:
        """
        Executes a SQL query with parameters and commits it.

        Args:
            query (str): SQL query to execute.
            params: Parameters for the SQL query.
        """
        self._execute(query, params, commit=True)

    def fetch_all(
        self,
        query: str,
        params: Sequence[Any] | Mapping[str, Any] = (),
    ) -> list[tuple[Any, ...]]:
        """
        Fetches all rows from a SQL query.

        Args:
            query (str): SQL query to execute.
            params: Parameters for the SQL query.

        Returns:
            The rows (empty for a statement without rows).
        """
        result: list[tuple[Any, ...]] | None = self._execute(query, params)
        return result or []

    def fetch_one(
        self,
        query: str,
        params: Sequence[Any] | Mapping[str, Any] = (),
    ) -> tuple[Any, ...] | None:
        """
        Fetches the first row from a SQL query.

        Args:
            query (str): SQL query to execute.
            params: Parameters for the SQL query.

        Returns:
            The first row, or None when there is none.
        """
        rows = self.fetch_all(query, params)
        return rows[0] if rows else None

    def insert(self, table: str, data_dict: Mapping[str, Any]) -> None:
        """
        Inserts a new row into a table.

        Args:
            table (str): Name of the table to insert data into.
            data_dict (Mapping): Column names and values.

        Raises:
            ValueError: A name is not a plain identifier, or no data.
        """
        if not data_dict:
            raise ValueError("no data to insert")
        columns = [self._identifier(key) for key in data_dict]
        query = (
            f"INSERT INTO {self._identifier(table)} ({', '.join(columns)}) "
            f"VALUES ({', '.join(':' + c for c in columns)})"
        )
        self._execute(query, dict(data_dict), commit=True)

    def update(
        self,
        table: str,
        data_dict: Mapping[str, Any],
        condition: str,
        condition_params: Mapping[str, Any] | None = None,
    ) -> None:
        """
        Updates rows in a table.

        Args:
            table (str): Name of the table to update.
            data_dict (Mapping): Column names and new values.
            condition (str): SQL condition (named placeholders allowed).
            condition_params (Mapping | None): Values of the condition's
                named placeholders; names must differ from the columns.

        Raises:
            ValueError: A name is not a plain identifier, no data, or a
                condition parameter shares a column's name.
        """
        if not data_dict:
            raise ValueError("no data to update")
        columns = [self._identifier(key) for key in data_dict]
        extra = dict(condition_params or {})
        clash = set(extra) & set(columns)
        if clash:
            raise ValueError(
                f"condition parameters clash with columns: {clash}"
            )
        assignments = ", ".join(f"{c} = :{c}" for c in columns)
        query = (
            f"UPDATE {self._identifier(table)} SET {assignments} "
            f"WHERE {condition}"
        )
        self._execute(query, {**dict(data_dict), **extra}, commit=True)

    def delete(
        self,
        table: str,
        condition: str,
        params: Sequence[Any] | Mapping[str, Any] = (),
    ) -> None:
        """
        Deletes rows from a table.

        Args:
            table (str): Name of the table to delete from.
            condition (str): SQL condition for the deletion.
            params: Values of the condition's placeholders.

        Raises:
            ValueError: The table name is not a plain identifier.
        """
        query = f"DELETE FROM {self._identifier(table)} WHERE {condition}"
        self._execute(query, params, commit=True)

    def transaction(
        self,
        queries: list[tuple[str, Sequence[Any] | Mapping[str, Any]]],
    ) -> None:
        """
        Executes a series of queries in a single transaction.

        Args:
            queries: A list of queries and their parameters.

        Raises:
            sqlite3.Error: If an error occurs (everything is rolled back).
        """
        with closing(sqlite3.connect(self.db_path)) as conn:
            try:
                cur = conn.cursor()
                for query, params in queries:
                    cur.execute(query, params)
                conn.commit()
            except sqlite3.Error as e:
                conn.rollback()
                _LOGGER.error("Transaction failed: %s", e)
                raise


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "SQLiteServer",
]


# =============================================================================
# Functions
# =============================================================================


# =============================================================================
# Main
# =============================================================================

if __name__ == "__main__":

    # Import | Standard Library
    import doctest

    doctest.testmod()
