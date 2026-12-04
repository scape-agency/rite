# =============================================================================
# Test: random_string
# =============================================================================

"""
Tests for rite.crypto.random.random_string.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import string

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.random import random_string as exported
from rite.crypto.random.random_string import random_string

# =============================================================================
# Test Functions
# =============================================================================


def test_default_length_and_alphabet() -> None:
    """Default: 32 ASCII letters and digits."""
    value = random_string()
    assert len(value) == 32
    assert set(value) <= set(string.ascii_letters + string.digits)


def test_custom_alphabet() -> None:
    """Only characters of the alphabet appear, including unicode."""
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    value = random_string(500, alphabet)
    assert set(value) <= set(alphabet)
    assert len(set(value)) > 10
    assert set(random_string(50, "äöü")) <= set("äöü")


def test_single_character_alphabet() -> None:
    """A one-character alphabet repeats that character."""
    assert random_string(4, "x") == "xxxx"


def test_values_differ() -> None:
    """Two draws are (practically) never the same."""
    assert random_string(32) != random_string(32)


def test_grouping() -> None:
    """group_size splits into groups; separators are not counted."""
    value = random_string(10, "0123456789", group_size=4)
    assert len(value) == 12
    groups = value.split("-")
    assert [len(group) for group in groups] == [4, 4, 2]
    assert random_string(4, "ab", group_size=2, separator=" ")[2] == " "
    assert "-" not in random_string(4, "ab", group_size=4)
    assert "-" not in random_string(4, "ab", group_size=10)


@pytest.mark.parametrize("length", [0, -1])
def test_bad_length(length: int) -> None:
    """A length below 1 raises ValueError."""
    with pytest.raises(ValueError, match="length"):
        random_string(length)


def test_bad_group_size() -> None:
    """A negative group size raises ValueError."""
    with pytest.raises(ValueError, match="group_size"):
        random_string(4, group_size=-1)


@pytest.mark.parametrize(
    ("alphabet", "message"),
    [("", "empty"), ("aab", "repeat")],
)
def test_bad_alphabet(alphabet: str, message: str) -> None:
    """An empty alphabet or a repeated character raises ValueError."""
    with pytest.raises(ValueError, match=message):
        random_string(4, alphabet)


def test_exported() -> None:
    """random_string is exported from rite.crypto.random."""
    assert exported is random_string
