# =============================================================================
# Test: env_int
# =============================================================================

"""
Tests for rite.system.environment.env_int.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.environment import env_int

# =============================================================================
# Tests
# =============================================================================


@pytest.mark.parametrize(
    ("raw", "expected"), [("4", 4), (" -12 ", -12), ("+7", 7), ("007", 7)]
)
def test_whole_numbers(
    monkeypatch: pytest.MonkeyPatch, raw: str, expected: int
) -> None:
    """Signed ASCII whole numbers parse."""
    monkeypatch.setenv("RITE_T_N", raw)
    assert env_int("RITE_T_N", 0) == expected


@pytest.mark.parametrize(
    "raw", ["four", "1.5", "1_000", "١٢", "1e3", "", "  ", "9" * 5000]
)
def test_invalid_gives_default(
    monkeypatch: pytest.MonkeyPatch, raw: str
) -> None:
    """Anything else (incl. non-ASCII digits, huge) gives the default."""
    monkeypatch.setenv("RITE_T_N", raw)
    assert env_int("RITE_T_N", 3) == 3


def test_strict_and_minimum(monkeypatch: pytest.MonkeyPatch) -> None:
    """strict raises on junk; minimum raises small values."""
    monkeypatch.setenv("RITE_T_N", "lots")
    with pytest.raises(ValueError, match="whole number"):
        env_int("RITE_T_N", 1, strict=True)
    monkeypatch.setenv("RITE_T_N", "")
    assert env_int("RITE_T_N", 1, strict=True) == 1
    monkeypatch.setenv("RITE_T_N", "-5")
    assert env_int("RITE_T_N", 1, minimum=0) == 0
    monkeypatch.setenv("RITE_T_N", "8")
    assert env_int("RITE_T_N", 1, minimum=2) == 8
    monkeypatch.delenv("RITE_T_N")
    assert env_int("RITE_T_N", -1, minimum=0) == 0
