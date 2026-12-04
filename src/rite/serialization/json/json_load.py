# =============================================================================
# Docstring
# =============================================================================

"""
JSON Load Module
================

Load JSON data from a file.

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


def json_load(path: str | Path) -> Any:
    """
    Load JSON data from a UTF-8 file (a leading byte order mark is allowed).

    Args:
        path: Path to JSON file.

    Returns:
        Parsed JSON data.

    Raises:
        FileNotFoundError: If file doesn't exist.
        json.JSONDecodeError: If JSON is invalid.

    Example:
        >>> json_load("config.json")  # doctest: +SKIP
        {'key': 'value'}

    """
    with Path(path).open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_load",
]
