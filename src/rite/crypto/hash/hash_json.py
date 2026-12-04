# =============================================================================
# Docstring
# =============================================================================

"""
Hash JSON
=========

Digest of a JSON-serialisable value in a canonical form.

Examples
--------
>>> from rite.crypto.hash import hash_json
>>> hash_json({"b": 1, "a": 2}) == hash_json({"a": 2, "b": 1})
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import json
from typing import Any

# Import | Local Modules
from .hash_new import hash_new

# =============================================================================
# Functions
# =============================================================================


def hash_json(
    value: Any,
    algorithm: str = "sha256",
    *,
    default: Callable[[Any], Any] | None = None,
) -> str:
    """
    Return the hexadecimal digest of ``value`` as canonical JSON.

    Canonical form: ``json.dumps(value, sort_keys=True,
    separators=(",", ":"), ensure_ascii=False)`` encoded as UTF-8. The
    same data therefore gives the same digest whatever the key order.
    This form is defined here on purpose; ``rite.serialization`` has its
    own canonical-JSON helper, and this function may switch to it once
    both forms are confirmed identical.

    Warning:
        Changing the canonical form changes every stored digest. Copies
        that use ``ensure_ascii=True`` (the ``json`` default) give a
        different digest for non-ASCII text. The type is not hashed:
        a tuple hashes like a list and ``{1: "a"}`` like ``{"1": "a"}``.

    Args:
        value: A JSON-serialisable value.
        algorithm: A ``hashlib`` algorithm name (default ``"sha256"``).
        default: Called for values ``json`` cannot serialise (e.g.
            ``str``), as in ``json.dumps``.

    Returns:
        Lower-case hexadecimal digest.

    Raises:
        TypeError: ``value`` is not JSON-serialisable (and no ``default``
            handles it), or ``algorithm`` is not a string.
        ValueError: ``algorithm`` is not supported, or ``value`` holds a
            circular reference.

    Example:
        >>> hash_json({"b": 1, "a": "é"})[:16]
        'aa58fba8483623be'
    """
    hasher = hash_new(algorithm, usedforsecurity=False)
    text = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        default=default,
    )
    # surrogatepass: a decoded JSON body may hold lone surrogates.
    hasher.update(text.encode("utf-8", "surrogatepass"))
    return hasher.hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_json",
]
