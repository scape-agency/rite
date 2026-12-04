# =============================================================================
# Test: hash_sha256
# =============================================================================

"""
Tests for rite.crypto.hash.hash_sha256.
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
from rite.crypto.hash import hash_sha256 as exported
from rite.crypto.hash.hash_sha256 import hash_sha256

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = (
        "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    )
    assert hash_sha256("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_sha256("") == hashlib.sha256(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_sha256(data) == hash_sha256("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert hash_sha256("café") == hashlib.sha256("café".encode()).hexdigest()
    assert (
        hash_sha256("café", encoding="latin-1")
        == hashlib.sha256("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_sha256("\ud800")
    expected = hashlib.sha256(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_sha256("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_sha256
