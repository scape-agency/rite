# =============================================================================
# Docstring
# =============================================================================

"""
JSON Lines Write Module
=======================

Write values to a JSON Lines file (one JSON value per line).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
import json
from pathlib import Path
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def jsonl_write(
    path: str | Path,
    rows: Iterable[Any],
    *,
    sort_keys: bool = True,
    default: Callable[[Any], Any] | None = str,
    append: bool = False,
) -> int:
    """
    Write rows to a UTF-8 JSON Lines file, one compact value per line.

    Values JSON cannot hold (dates …) are written through ``default``
    (``str``). Parent folders are created.

    Args:
        path: The file.
        rows: The values.
        sort_keys: Sort object keys.
        default: Called for values JSON cannot hold (``None``: raise).
        append: Append instead of replacing the file.

    Returns:
        The number of rows written.

    Example:
        >>> jsonl_write("calls.jsonl", [{"id": 1}])  # doctest: +SKIP
        1

    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with file_path.open("a" if append else "w", encoding="utf-8") as handle:
        for row in rows:
            line = json.dumps(
                row,
                sort_keys=sort_keys,
                ensure_ascii=False,
                default=default,
            )
            handle.write(line + "\n")
            count += 1
    return count


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "jsonl_write",
]
