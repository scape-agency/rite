# =============================================================================
# Docstring
# =============================================================================

"""
JSON Canonical Hash Module
==========================

Hash the canonical JSON of a value.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import hashlib
from typing import Any

# Import | Local Modules
from .json_canonical import json_canonical

# =============================================================================
# Functions
# =============================================================================


def json_canonical_hash(
    doc: Any,
    *,
    algorithm: str = "sha256",
    prefix: bool = True,
    default: Callable[[Any], Any] | None = None,
) -> str:
    """
    Return the digest of the UTF-8 bytes of :func:`json_canonical`.

    Args:
        doc: A JSON-serialisable value.
        algorithm: A :mod:`hashlib` algorithm name.
        prefix: Prefix the digest with ``"<algorithm>:"``.
        default: Called for values JSON cannot hold.

    Returns:
        The hex digest, e.g. ``"sha256:…"``.

    Raises:
        ValueError: For an unknown algorithm, ``NaN`` or ``Infinity``.
        TypeError: For a value that cannot be serialized.

    Example:
        >>> json_canonical_hash({"a": 1})[:15]
        'sha256:015abd7f'

    """
    raw = json_canonical(doc, default=default).encode("utf-8")
    digest = hashlib.new(algorithm, raw).hexdigest()
    return f"{algorithm}:{digest}" if prefix else digest


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_canonical_hash",
]
