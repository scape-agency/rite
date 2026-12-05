# =============================================================================
# Docstring
# =============================================================================

"""
Env JSON
========

Read a JSON value from an environment variable, without echoing it in
errors (it often holds secrets).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import os
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_KIND_NAMES: dict[type, str] = {
    dict: "object",
    list: "array",
    str: "string",
    int: "number",
    float: "number",
    bool: "boolean",
}

# =============================================================================
# Functions
# =============================================================================


def env_json(
    name: str,
    default: Any = None,
    *,
    kind: type | None = None,
) -> Any:
    """
    Read the JSON value of the environment variable ``name``.

    Unset or blank gives ``default``. A value that is not JSON, or (with
    ``kind``) not of that type, raises ``ValueError`` naming the variable
    but never quoting its value, which may hold secrets.

    Args:
        name: Environment variable name.
        default: Value when the variable is unset or blank.
        kind: The type the parsed value must have (``dict``, ``list`` …);
            ``bool`` is not accepted for ``int`` or ``float``.

    Returns:
        The parsed value, or ``default``.

    Raises:
        ValueError: ``"<name> is not valid JSON"`` or ``"<name> must be a
            JSON <kind>"``.

    Example:
        >>> import os
        >>> os.environ["RITE_DOC_HOSTS"] = '["a.example", "b.example"]'
        >>> env_json("RITE_DOC_HOSTS", [])
        ['a.example', 'b.example']
        >>> env_json("RITE_DOC_UNSET", {})
        {}
    """
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        value = json.loads(raw)
    except ValueError:
        raise ValueError(f"{name} is not valid JSON") from None
    if kind is not None and (
        not isinstance(value, kind)
        or (isinstance(value, bool) and kind is not bool)
    ):
        label = _KIND_NAMES.get(kind, kind.__name__)
        raise ValueError(f"{name} must be a JSON {label}")
    return value


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["env_json"]
