# =============================================================================
# Test: signature_accepts_keyword
# =============================================================================

"""
Tests for rite.reflection.signature.signature_accepts_keyword.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import inspect

# Import | Libraries
import pytest

# Import | Local Modules
from rite.reflection.signature.signature_accepts_keyword import (
    signature_accepts_keyword,
)

# =============================================================================
# Test Functions
# =============================================================================


def _plain(a, b=1): ...


def _keyword_only(a, *, limit=None): ...


def _positional_only(limit, /): ...


def _var_keyword(a, **options): ...


def _var_positional(*limit): ...


class _Form:
    def __init__(self, data, *, files=None): ...


@pytest.mark.parametrize(
    ("fn", "name", "expected"),
    [
        (_plain, "b", True),
        (_plain, "c", False),
        (_keyword_only, "limit", True),
        (_positional_only, "limit", False),
        (_var_keyword, "anything", True),
        (_var_positional, "limit", False),
        (_Form, "files", True),
        (_Form, "self", False),
        (_Form(None).__init__, "data", True),
    ],
)
def test_signature_accepts_keyword(
    fn: object, name: str, expected: bool
) -> None:
    """Keyword-capable parameters and **kwargs count."""
    assert signature_accepts_keyword(fn, name) is expected


@pytest.mark.parametrize("unknown", [False, True, None])
def test_signature_accepts_keyword_unknown(unknown: object) -> None:
    """An unreadable signature gives ``unknown``."""
    assert signature_accepts_keyword(42, "x", unknown=unknown) is unknown


def test_signature_accepts_keyword_value_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A builtin without a signature (ValueError) is unknown."""

    def _refuse(fn: object) -> None:
        raise ValueError("no signature found")

    monkeypatch.setattr(inspect, "signature", _refuse)
    assert signature_accepts_keyword(len, "x") is False
