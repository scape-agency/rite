# =============================================================================
# Docstring
# =============================================================================

"""
JSON Dump Module
================

Write data to a JSON file, optionally atomically.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import json
import os
from pathlib import Path
import tempfile
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def json_dump(
    path: str | Path,
    data: Any,
    indent: int | str | None = 2,
    *,
    sort_keys: bool = False,
    ensure_ascii: bool = False,
    default: Callable[[Any], Any] | None = None,
    cls: type[json.JSONEncoder] | None = None,
    atomic: bool = False,
) -> None:
    """
    Write data to a UTF-8 JSON file, creating parent folders.

    Non-ASCII characters are written as they are (the file is UTF-8). With
    ``atomic`` the JSON goes to a temporary file in the same folder that
    then replaces the target, so a reader never sees a half-written file;
    the target keeps its permissions (a new file gets ``0o644``).

    Args:
        path: The output file.
        data: The value.
        indent: Indentation (``None``: one line).
        sort_keys: Sort object keys.
        ensure_ascii: Escape non-ASCII characters.
        default: Called for values JSON cannot hold.
        cls: An encoder class.
        atomic: Write atomically.

    Raises:
        TypeError: For a value that cannot be serialized (the target is
            left untouched when ``atomic``).

    Example:
        >>> json_dump("output.json", {"key": "value"})  # doctest: +SKIP

    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    options: dict[str, Any] = {
        "indent": indent,
        "sort_keys": sort_keys,
        "ensure_ascii": ensure_ascii,
        "default": default,
        "cls": cls,
    }
    if not atomic:
        with file_path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, **options)
        return

    descriptor, temp_name = tempfile.mkstemp(
        dir=file_path.parent,
        prefix=f".{file_path.name}.",
        suffix=".tmp",
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            json.dump(data, handle, **options)
        mode = (
            file_path.stat().st_mode & 0o777 if file_path.exists() else 0o644
        )
        os.chmod(temp_name, mode)
        os.replace(temp_name, file_path)
    except BaseException:
        os.unlink(temp_name)
        raise


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_dump",
]
