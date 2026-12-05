# =============================================================================
# Docstring
# =============================================================================

"""
Text Require Identifier
=======================

Refuse a name that is not a plain ASCII identifier, before it goes into
SQL or Cypher text.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_PLAIN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_QUALIFIED = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)?")

# =============================================================================
# Functions
# =============================================================================


def text_require_identifier(
    name: Any,
    *,
    label: str = "identifier",
    qualified: bool = False,
) -> str:
    """
    Return ``name`` when it is a plain identifier, else raise.

    A plain identifier is ``[A-Za-z_][A-Za-z0-9_]*``: ASCII only (so
    no look-alike or full-width letters), matched over the whole
    string (a trailing newline does not slip through). Table, column,
    label and relationship names cannot be bound as query parameters,
    so a name that goes into SQL or Cypher text unquoted must pass
    this first. With ``qualified`` one ``schema.name`` qualifier is
    allowed too. Keywords are not refused.

    Args:
        name: The name.
        label: What the name is, for the error message.
        qualified: Allow one ``.``-separated qualifier.

    Returns:
        ``name``.

    Raises:
        ValueError: When ``name`` is not a string or not an
            identifier.

    Examples:
        >>> text_require_identifier("created_at")
        'created_at'
        >>> text_require_identifier("public.items", qualified=True)
        'public.items'
        >>> text_require_identifier("x; DROP TABLE t", label="column")
        Traceback (most recent call last):
        ...
        ValueError: unsafe column: 'x; DROP TABLE t'
    """
    pattern = _QUALIFIED if qualified else _PLAIN
    if not isinstance(name, str) or not pattern.fullmatch(name):
        raise ValueError(f"unsafe {label}: {name!r}")
    return name


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_require_identifier"]
