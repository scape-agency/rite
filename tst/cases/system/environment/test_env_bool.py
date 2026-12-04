# =============================================================================
# Test: env_bool
# =============================================================================

"""
Tests for rite.system.environment.env_bool.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.environment import env_bool

# =============================================================================
# Tests
# =============================================================================


@pytest.mark.parametrize(
    "raw", ["1", "true", "TRUE", " yes ", "On", "\tyes\n"]
)
def test_true_words(monkeypatch: pytest.MonkeyPatch, raw: str) -> None:
    """True words in any case and spacing are True."""
    monkeypatch.setenv("RITE_T_FLAG", raw)
    assert env_bool("RITE_T_FLAG") is True


@pytest.mark.parametrize("raw", ["0", "false", "No", "off", "", "maybe", "ja"])
def test_other_values_false(monkeypatch: pytest.MonkeyPatch, raw: str) -> None:
    """Any other set value is False, even with default True."""
    monkeypatch.setenv("RITE_T_FLAG", raw)
    assert env_bool("RITE_T_FLAG", True) is False


def test_unset_and_blank_default(monkeypatch: pytest.MonkeyPatch) -> None:
    """Unset gives default; blank too with blank_is_unset."""
    monkeypatch.delenv("RITE_T_FLAG", raising=False)
    assert env_bool("RITE_T_FLAG") is False
    assert env_bool("RITE_T_FLAG", True) is True
    monkeypatch.setenv("RITE_T_FLAG", "  ")
    assert env_bool("RITE_T_FLAG", True, blank_is_unset=True) is True


def test_strict(monkeypatch: pytest.MonkeyPatch) -> None:
    """strict raises on typos and accepts false words."""
    monkeypatch.setenv("RITE_T_FLAG", "treu")
    with pytest.raises(ValueError, match="RITE_T_FLAG"):
        env_bool("RITE_T_FLAG", strict=True)
    monkeypatch.setenv("RITE_T_FLAG", "OFF")
    assert env_bool("RITE_T_FLAG", True, strict=True) is False
    monkeypatch.setenv("RITE_T_FLAG", "yes")
    assert env_bool("RITE_T_FLAG", strict=True) is True
