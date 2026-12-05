# =============================================================================
# Test: sanitize_is_secret_name
# =============================================================================

"""
Tests for rite.text.sanitize.is_secret_name.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_is_secret_name import is_secret_name

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("key", "expected"),
    [
        ("password", True),
        ("newPassword", True),
        ("api_key", True),
        ("X-API-KEY", True),
        ("access-token", True),
        ("client_secret", True),
        ("Authorization", True),
        ("signature", True),
        ("auth_code", True),
        ("username", False),
        ("email", False),
        ("", False),
        (None, False),
        (12, False),
    ],
)
def test_is_secret_name(key: object, expected: bool) -> None:
    """Default words, case and - / _ ignored."""
    assert is_secret_name(key) is expected


def test_is_secret_name_words() -> None:
    """Own words are folded too; blank words never match."""
    assert is_secret_name("API-Key", words=("api_key",)) is True
    assert is_secret_name("token", words=("password",)) is False
    assert is_secret_name("anything", words=("", "-")) is False
