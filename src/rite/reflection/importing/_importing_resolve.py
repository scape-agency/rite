# =============================================================================
# Docstring
# =============================================================================

"""
Import Path Resolver
====================

Private helper shared by the ``importing_load_*`` functions.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from importlib import import_module
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def _importing_resolve(path: str, error: type[ImportError], kind: str) -> Any:
    """
    Import ``"package.module.name"`` and return ``name`` from the module.

    Every failure to find the module or the attribute (a bad format, a
    relative path, a missing module, a failing import inside the module,
    a missing attribute) becomes ``error`` with the cause chained.
    Errors other than ImportError raised while the module runs (a
    SyntaxError, a ValueError at import time) propagate unchanged.

    Args:
        path: Dotted path, e.g. ``"json.dumps"``.
        error: ImportError subclass to raise.
        kind: Word for messages, e.g. ``"class"``.

    Returns:
        The attribute.

    Raises:
        TypeError: If ``path`` is not a string.
        ImportError: As ``error``, when the path cannot be resolved.
    """
    if not isinstance(path, str):
        raise TypeError(
            f"import path must be a string, got {type(path).__name__}"
        )
    module_path, _, name = path.strip().rpartition(".")
    if not module_path or not name or module_path.startswith("."):
        raise error(
            f"Invalid path format: {path!r}. Expected 'module.{kind}'."
        )
    try:
        module = import_module(module_path)
    except ImportError as exc:
        raise error(f"Could not import module {module_path!r}: {exc}") from exc
    try:
        return getattr(module, name)
    except AttributeError as exc:
        raise error(f"Module {module_path!r} has no {kind} {name!r}.") from exc


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = []
