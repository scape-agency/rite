# =============================================================================
# Test: env_get
# =============================================================================

"""
Tests for rite.system.environment.env_get.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.environment.env_get import (
    env_get,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_env_get() -> None:
    """Test env_get() function."""
    # Import | Standard Library
    import os

    # Set a test variable
    os.environ["TEST_VAR"] = "test_value"

    # Test get existing
    assert env_get("TEST_VAR") == "test_value"

    # Test get non-existing with default
    assert env_get("NON_EXISTENT", "default") == "default"

    # Test get non-existing without default
    assert env_get("NON_EXISTENT") is None

    # Cleanup
    del os.environ["TEST_VAR"]


def test_env_get_strips_and_blank_is_unset(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    """Values are stripped; blank counts as unset unless strip=False."""
    monkeypatch.setenv("RITE_T_NAME", "  web \n")
    assert env_get("RITE_T_NAME") == "web"
    assert env_get("RITE_T_NAME", strip=False) == "  web \n"
    monkeypatch.setenv("RITE_T_NAME", "   ")
    assert env_get("RITE_T_NAME") is None
    assert env_get("RITE_T_NAME", "fallback") == "fallback"
    assert env_get("RITE_T_NAME", "fallback", strip=False) == "   "
    monkeypatch.setenv("RITE_T_NAME", "")
    assert env_get("RITE_T_NAME", "d") == "d"
    monkeypatch.setenv("RITE_T_NAME", "zoë")
    assert env_get("RITE_T_NAME") == "zoë"
