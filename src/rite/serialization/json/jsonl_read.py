# =============================================================================
# Docstring
# =============================================================================

"""
JSON Lines Read Module
======================

Read a JSON Lines file (one JSON value per line).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
from pathlib import Path
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def jsonl_read(path: str | Path, *, skip_invalid: bool = False) -> list[Any]:
    """
    Read the values of a UTF-8 JSON Lines file, skipping empty lines.

    Args:
        path: The file (a leading byte order mark is allowed).
        skip_invalid: Skip lines that are not valid JSON instead of
            raising.

    Returns:
        One decoded value per non-empty line.

    Raises:
        json.JSONDecodeError: For an invalid line (unless skipped).

    Example:
        >>> jsonl_read("calls.jsonl")  # doctest: +SKIP
        [{'id': 1}, {'id': 2}]

    """
    rows: list[Any] = []
    with Path(path).open("r", encoding="utf-8-sig") as handle:
        for line in handle:
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                if not skip_invalid:
                    raise
    return rows


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "jsonl_read",
]
