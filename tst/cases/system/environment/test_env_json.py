# =============================================================================
# Test: env_json
# =============================================================================

"""
Tests for rite.system.environment.env_json.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.environment.env_json import env_json

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ('{"a": 1}', {"a": 1}),
        (" [1, 2] ", [1, 2]),
        ('"text"', "text"),
        ("3", 3),
        ("true", True),
        ("null", None),
    ],
)
def test_env_json(
    monkeypatch: pytest.MonkeyPatch, raw: str, expected: Any
) -> None:
    """Any JSON value is parsed."""
    monkeypatch.setenv("RITE_T_JSON", raw)
    assert env_json("RITE_T_JSON") == expected


@pytest.mark.parametrize("raw", [None, "", "   "])
def test_env_json_default(
    monkeypatch: pytest.MonkeyPatch, raw: str | None
) -> None:
    """Unset or blank gives the default."""
    if raw is None:
        monkeypatch.delenv("RITE_T_JSON", raising=False)
    else:
        monkeypatch.setenv("RITE_T_JSON", raw)
    assert env_json("RITE_T_JSON") is None
    assert env_json("RITE_T_JSON", []) == []


def test_env_json_invalid_does_not_echo(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Malformed JSON names the variable, not its value."""
    monkeypatch.setenv("RITE_T_JSON", "{secret-token")
    with pytest.raises(ValueError) as caught:
        env_json("RITE_T_JSON")
    assert str(caught.value) == "RITE_T_JSON is not valid JSON"
    assert caught.value.__cause__ is None
    assert caught.value.__suppress_context__


@pytest.mark.parametrize(
    ("raw", "kind", "label"),
    [
        ("[1]", dict, "object"),
        ('{"a": 1}', list, "array"),
        ("1", str, "string"),
        ("true", int, "number"),
        ("1.5", int, "number"),
        ("1", bool, "boolean"),
    ],
)
def test_env_json_kind(
    monkeypatch: pytest.MonkeyPatch, raw: str, kind: type, label: str
) -> None:
    """With kind, another type raises (bool is not a number)."""
    monkeypatch.setenv("RITE_T_JSON", raw)
    with pytest.raises(
        ValueError, match=f"^RITE_T_JSON must be a JSON {label}$"
    ):
        env_json("RITE_T_JSON", kind=kind)


def test_env_json_kind_ok(monkeypatch: pytest.MonkeyPatch) -> None:
    """A value of the kind passes; the default is not checked."""
    monkeypatch.setenv("RITE_T_JSON", "[]")
    assert env_json("RITE_T_JSON", kind=list) == []
    monkeypatch.setenv("RITE_T_JSON", "true")
    assert env_json("RITE_T_JSON", kind=bool) is True
    monkeypatch.delenv("RITE_T_JSON")
    assert env_json("RITE_T_JSON", "x", kind=list) == "x"
