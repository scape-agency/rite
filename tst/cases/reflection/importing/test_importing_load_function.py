# =============================================================================
# Test: importing_load_function
# =============================================================================

"""
Tests for rite.reflection.importing.importing_load_function.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.reflection.importing.importing_load_function import (
    importing_load_function,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_importing_load_function_valid_paths() -> None:
    """Test importing_load_function() with valid function paths."""

    dumps = importing_load_function("json.dumps")
    assert dumps({"key": "value"}) == '{"key": "value"}'

    join = importing_load_function("os.path.join")
    # Behaviour should match the real os.path.join.
    # Import | Standard Library
    from os import path as os_path  # type: ignore

    assert join("a", "b") == os_path.join("a", "b")


def test_importing_load_function_invalid_path_format() -> None:
    """Path without a dot should raise ImportError."""

    with pytest.raises(ImportError):
        importing_load_function("not_a_valid_path_format")


def test_importing_load_function_missing_module() -> None:
    """Missing module should raise ImportError (ModuleNotFoundError)."""

    with pytest.raises(ImportError):
        importing_load_function("missing_module_xyz.func")


def test_importing_load_function_missing_attribute() -> None:
    """Existing module but missing function raises a chained ImportError."""

    with pytest.raises(ImportError, match="has no function") as info:
        importing_load_function("json.non_existing_function")
    assert isinstance(info.value.__cause__, AttributeError)


def test_importing_load_function_missing_module_wrapped() -> None:
    """A missing module is an ImportError mentioning the module."""
    with pytest.raises(ImportError, match="rite_missing_mod_xyz"):
        importing_load_function("rite_missing_mod_xyz.func")


def test_importing_load_function_not_callable() -> None:
    """Non-callables are refused unless require_callable=False."""
    # Import | Standard Library
    import math

    with pytest.raises(ImportError, match="not callable"):
        importing_load_function("math.pi")
    assert (
        importing_load_function("math.pi", require_callable=False) == math.pi
    )


@pytest.mark.parametrize("path", ["", "nodots", ".rel.func", "json."])
def test_importing_load_function_bad_formats(path: str) -> None:
    """Malformed paths raise ImportError."""
    with pytest.raises(ImportError, match="Invalid path format"):
        importing_load_function(path)


def test_importing_load_function_non_string() -> None:
    """A non-string path is a TypeError."""
    with pytest.raises(TypeError):
        importing_load_function(42)  # type: ignore[arg-type]
