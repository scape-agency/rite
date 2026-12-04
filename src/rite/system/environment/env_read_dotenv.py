# =============================================================================
# Docstring
# =============================================================================

"""
Environment Read Dotenv
=======================

Read one key from ``.env`` files without loading them into the process.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import os

# =============================================================================
# Functions
# =============================================================================


def env_read_dotenv(
    name: str,
    paths: Iterable[str | os.PathLike[str]] | None = None,
    default: str = "",
) -> str:
    r"""
    Return the value of ``name`` in the first ``.env`` file that has it.

    A ``.env`` file is plain ``KEY=VALUE`` lines (an ``export `` prefix is
    allowed). Blank lines and ``#`` comments are skipped, and one pair of
    matching surrounding quotes (``"…"`` or ``'…'``) is removed. Files
    that are missing, unreadable or not UTF-8 are skipped. Nothing is
    written to ``os.environ``.

    Args:
        name: Key to look up.
        paths: Files to search in order; defaults to ``.env`` in the
            current working directory.
        default: Value when no file holds the key.

    Returns:
        The value, or ``default``.

    Example:
        >>> import pathlib, tempfile
        >>> folder = pathlib.Path(tempfile.mkdtemp())
        >>> _ = (folder / ".env").write_text('export TOKEN="abc"\n')
        >>> env_read_dotenv("TOKEN", [folder / ".env"])
        'abc'
        >>> env_read_dotenv("MISSING", [folder / ".env"], "none")
        'none'
    """
    if paths is None:
        paths = [os.path.join(os.getcwd(), ".env")]
    for path in paths:
        try:
            with open(path, encoding="utf-8") as handle:
                lines = handle.read().splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for raw in lines:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            if key.startswith("export "):
                key = key[len("export ") :].strip()
            if key == name:
                return _unquote(value.strip())
    return default


def _unquote(value: str) -> str:
    """Remove one pair of matching surrounding quotes."""
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["env_read_dotenv"]
