# =============================================================================
# Docstring
# =============================================================================

"""
Filename Unique Module
======================

Find a free name by appending a counter (``file_1.txt``, ``file_2.txt``).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import os
import posixpath

# =============================================================================
# Functions
# =============================================================================


def filename_unique(
    name: str,
    exists: Callable[[str], bool] = os.path.exists,
    *,
    max_length: int | None = None,
    counter_format: str = "_{count}",
    max_attempts: int = 10_000,
) -> str:
    """
    Return ``name``, or the first ``name`` + counter that does not exist.

    The counter goes between the stem and the extension. With
    ``max_length`` the stem is shortened (to one character at least) so
    the candidate fits.

    Args:
        name: The wanted file name or ``/``-separated path.
        exists: Says whether a candidate is taken (a storage's ``exists``;
            the local filesystem by default).
        max_length: Optional limit for the full candidate.
        counter_format: The suffix; must contain ``{count}``.
        max_attempts: Counters tried before giving up.

    Returns:
        A name that does not exist.

    Raises:
        ValueError: If ``counter_format`` lacks ``{count}``.
        FileExistsError: If no free name is found in ``max_attempts``.

    Example:
        >>> taken = {"file.txt", "file_1.txt"}
        >>> filename_unique("file.txt", taken.__contains__)
        'file_2.txt'

    """
    if "{count}" not in counter_format:
        raise ValueError(
            f"counter_format must contain '{{count}}', got {counter_format!r}",
        )
    if not exists(name):
        return name
    dirname, filename = posixpath.split(name)
    root, ext = posixpath.splitext(filename)
    for count in range(1, max_attempts + 1):
        suffix = counter_format.format(count=count)
        stem = root
        if max_length is not None:
            fixed = (
                len(suffix) + len(ext) + (len(dirname) + 1 if dirname else 0)
            )
            stem = root[: max(max_length - fixed, 1)]
        candidate = f"{stem}{suffix}{ext}"
        if dirname:
            candidate = posixpath.join(dirname, candidate)
        if not exists(candidate):
            return candidate
    raise FileExistsError(f"no free name for {name!r} in {max_attempts} tries")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "filename_unique",
]
