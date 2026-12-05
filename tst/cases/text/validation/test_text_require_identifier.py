# =============================================================================
# Test: text_require_identifier
# =============================================================================

"""
Tests for rite.text.validation.text_require_identifier.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.validation.text_require_identifier import (
    text_require_identifier,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize("name", ["a", "_", "Name_2", "_private", "A1"])
def test_text_require_identifier(name: str) -> None:
    """Plain ASCII identifiers come back."""
    assert text_require_identifier(name) == name


@pytest.mark.parametrize(
    "name",
    [
        "",
        "1abc",
        "a-b",
        "a b",
        "name\n",
        "café",
        "ａbc",
        "a.b",
        "x; DROP TABLE t",
        None,
        5,
    ],
)
def test_text_require_identifier_refuses(name: object) -> None:
    """Anything else raises ValueError naming the value."""
    with pytest.raises(ValueError, match="unsafe identifier"):
        text_require_identifier(name)


def test_text_require_identifier_label() -> None:
    """The label is part of the message."""
    with pytest.raises(ValueError, match="^unsafe Cypher label: 'a-b'$"):
        text_require_identifier("a-b", label="Cypher label")


def test_text_require_identifier_qualified() -> None:
    """qualified allows one schema qualifier, not two."""
    assert text_require_identifier("s.t", qualified=True) == "s.t"
    assert text_require_identifier("t", qualified=True) == "t"
    for name in ("a.b.c", ".t", "s.", "s.1t"):
        with pytest.raises(ValueError):
            text_require_identifier(name, qualified=True)
