# =============================================================================
# Test: env_split
# =============================================================================

"""
Tests for rite.system.environment.env_split.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.environment import env_split

# =============================================================================
# Tests
# =============================================================================


def test_split_strip_drop_blank(monkeypatch: pytest.MonkeyPatch) -> None:
    """Items are stripped and blanks dropped, order kept."""
    monkeypatch.setenv("RITE_T_L", " b , a,, ,c ,")
    assert env_split("RITE_T_L") == ["b", "a", "c"]


def test_separator_and_default(monkeypatch: pytest.MonkeyPatch) -> None:
    """A custom separator; default only when no items."""
    monkeypatch.setenv("RITE_T_L", "x;y")
    assert env_split("RITE_T_L", ";") == ["x", "y"]
    monkeypatch.setenv("RITE_T_L", " , ")
    assert env_split("RITE_T_L", default=("d",)) == ["d"]
    monkeypatch.delenv("RITE_T_L")
    assert env_split("RITE_T_L") == []
    default = ["keep"]
    result = env_split("RITE_T_L", default=default)
    assert result == default and result is not default


def test_empty_separator_rejected() -> None:
    """str.split would raise anyway; say why."""
    with pytest.raises(ValueError, match="separator"):
        env_split("RITE_T_L", "")
