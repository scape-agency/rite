# =============================================================================
# Test: random_password
# =============================================================================

"""
Tests for rite.crypto.random.random_password.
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
from rite.crypto.random.random_password import random_password

# =============================================================================
# Test Functions
# =============================================================================


CLASSES = (
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    "!@#",
)


def test_random_password_default() -> None:
    """Sixteen letters and digits by default."""
    password = random_password()
    assert len(password) == 16
    assert set(password) <= set(string.ascii_letters + string.digits)


@pytest.mark.parametrize("length", [4, 5, 12, 64])
def test_random_password_required(length: int) -> None:
    """Exactly length characters, one of each class at least."""
    for _ in range(20):
        password = random_password(length, "abc", required=CLASSES)
        assert len(password) == length
        for group in CLASSES:
            assert any(char in group for char in password)


def test_random_password_only_required() -> None:
    """An empty alphabet is fine when the classes fill the length."""
    assert sorted(random_password(2, "", required=("a", "b"))) == ["a", "b"]


@pytest.mark.parametrize(
    ("length", "alphabet", "required", "message"),
    [
        (0, "ab", (), "at least 1"),
        (3, "ab", CLASSES, "shorter than"),
        (8, "ab", ("x", ""), "class is empty"),
        (8, "", ("x",), "alphabet is empty"),
    ],
)
def test_random_password_refuses(
    length: int, alphabet: str, required: tuple[str, ...], message: str
) -> None:
    """Impossible requests raise ValueError."""
    with pytest.raises(ValueError, match=message):
        random_password(length, alphabet, required=required)
