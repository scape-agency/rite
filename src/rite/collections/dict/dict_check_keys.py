# =============================================================================
# Docstring
# =============================================================================

"""
Dict Check Keys
===============

Refuse an object with missing or unknown keys (imported files, payloads).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable, Mapping
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def dict_check_keys(
    data: Any,
    required: Iterable[str] = (),
    allowed: Iterable[str] | None = None,
    *,
    path: str = "data",
) -> None:
    """
    Raise ``ValueError`` when ``data`` misses or has unexpected keys.

    Every key in ``required`` must be present. When ``allowed`` is
    given, every key must be in ``allowed`` or ``required``; with
    ``None`` other keys are fine. Missing keys are reported in the
    order of ``required``, unknown ones sorted. ``path`` names the
    object in the message (``questions[2].options``), so the error
    can be shown to whoever wrote the file.

    Args:
        data: The object (a mapping).
        required: Keys that must be present.
        allowed: Keys that may be present (besides the required ones).
        path: Where the object is, for the message.

    Raises:
        ValueError: When ``data`` is not a mapping, misses a required
            key or has an unknown one.

    Examples:
        >>> dict_check_keys({"title": "x"}, ["title"], ["text"])
        >>> dict_check_keys({"titel": "x"}, ["title"], path="survey")
        Traceback (most recent call last):
        ...
        ValueError: survey misses required key(s): ['title'].
    """
    if not isinstance(data, Mapping):
        raise ValueError(f"{path} is not an object.")
    needed = list(required)
    missing = [key for key in needed if key not in data]
    if missing:
        raise ValueError(f"{path} misses required key(s): {missing}.")
    if allowed is None:
        return
    known = set(allowed) | set(needed)
    unknown = sorted(str(key) for key in data if key not in known)
    if unknown:
        raise ValueError(f"{path} has unknown key(s): {unknown}.")


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_check_keys"]
