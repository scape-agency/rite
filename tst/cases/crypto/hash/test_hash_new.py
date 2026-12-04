# =============================================================================
# Test: hash_new
# =============================================================================

"""
Tests for rite.crypto.hash.hash_new.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.hash.hash_new import hash_new

# =============================================================================
# Test Functions
# =============================================================================


def test_known_algorithm_with_data() -> None:
    """A known algorithm gives a hash object fed with the data."""
    hasher = hash_new("sha256", b"hello")
    assert hasher.hexdigest() == hashlib.sha256(b"hello").hexdigest()


def test_name_is_case_insensitive() -> None:
    """Upper-case names resolve to the hashlib algorithm."""
    assert hash_new("SHA512").name == "sha512"


def test_not_for_security_allows_md5() -> None:
    """usedforsecurity=False is accepted and passed on."""
    hasher = hash_new("md5", b"hello", usedforsecurity=False)
    assert hasher.hexdigest() == "5d41402abc4b2a76b9719d911017c592"


@pytest.mark.parametrize(
    "name",
    ["shake_128", "SHAKE_256", "new", "file_digest", "", "sha256 ", "nope"],
)
def test_unsupported_names_refused(name: str) -> None:
    """SHAKE, hashlib attributes and unknown names raise ValueError."""
    with pytest.raises(ValueError, match="Unsupported hash algorithm"):
        hash_new(name)


@pytest.mark.parametrize("name", [None, 256, b"sha256"])
def test_non_string_refused(name: object) -> None:
    """A non-string algorithm raises TypeError."""
    with pytest.raises(TypeError):
        hash_new(name)  # type: ignore[arg-type]
