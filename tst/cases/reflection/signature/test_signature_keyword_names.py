# =============================================================================
# Test: signature_keyword_names
# =============================================================================

"""
Tests for rite.reflection.signature.signature_keyword_names.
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
from rite.reflection.signature.signature_keyword_names import (
    signature_keyword_names,
)

# =============================================================================
# Test Functions
# =============================================================================


def _mixed(a, /, b, *args, c=1, **kwargs): ...


def _plain(a, b=1): ...


class _Form:
    def __init__(self, data, *, files=None): ...


def test_signature_keyword_names_mixed() -> None:
    """Positional-only and *args left out; **kwargs reported."""
    assert signature_keyword_names(_mixed) == (frozenset({"b", "c"}), True)


def test_signature_keyword_names_plain() -> None:
    """No **kwargs gives False."""
    assert signature_keyword_names(_plain) == (frozenset({"a", "b"}), False)


def test_signature_keyword_names_class() -> None:
    """A class reads its __init__ without self."""
    assert signature_keyword_names(_Form) == (
        frozenset({"data", "files"}),
        False,
    )


@pytest.mark.parametrize("unknown", [False, True])
def test_signature_keyword_names_unknown(unknown: bool) -> None:
    """Unreadable: no names, ``unknown`` as the second item."""
    assert signature_keyword_names(None, unknown=unknown) == (
        frozenset(),
        unknown,
    )


def test_signature_keyword_names_value_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A builtin without a signature (ValueError) is unknown."""

    def _refuse(fn: object) -> None:
        raise ValueError("no signature found")

    monkeypatch.setattr(inspect, "signature", _refuse)
    assert signature_keyword_names(len) == (frozenset(), False)
