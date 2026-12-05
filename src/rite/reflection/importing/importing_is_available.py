# =============================================================================
# Docstring
# =============================================================================

"""
Importing Is Available
======================

Tell whether a module can be imported, without importing it.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from importlib.util import find_spec
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def importing_is_available(name: Any) -> bool:
    """
    Return whether the module ``name`` can be found.

    ``importlib.util.find_spec`` raises instead of answering for a
    dotted name whose parent package is missing or is not a package
    (``ModuleNotFoundError``), for a relative or empty name, and for
    a module whose ``__spec__`` is ``None`` (``ValueError``); all of
    these, and a name that is not a string, give ``False``. The
    module itself is not imported, but for a dotted name its parent
    packages are (``find_spec`` needs their ``__path__``).

    Args:
        name: An absolute module name (``"zoneinfo"``,
            ``"chimp.stability"``).

    Returns:
        Whether the module can be imported.

    Examples:
        >>> importing_is_available("json")
        True
        >>> importing_is_available("no_such_package.sub")
        False
        >>> importing_is_available("")
        False
    """
    if not isinstance(name, str) or not name:
        return False
    try:
        return find_spec(name) is not None
    except (ImportError, ValueError):
        return False


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["importing_is_available"]
