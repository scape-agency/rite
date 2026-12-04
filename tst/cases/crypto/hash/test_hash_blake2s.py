# =============================================================================
# Test: hash_blake2s
# =============================================================================

"""
Tests for rite.crypto.hash.hash_blake2s.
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
from rite.crypto.hash import hash_blake2s as exported
from rite.crypto.hash.hash_blake2s import hash_blake2s

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = (
        "19213bacc58dee6dbde3ceb9a47cbb330b3d86f8cca8997eb00be456f140ca25"
    )
    assert hash_blake2s("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_blake2s("") == hashlib.blake2s(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_blake2s(data) == hash_blake2s("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert hash_blake2s("café") == hashlib.blake2s("café".encode()).hexdigest()
    assert (
        hash_blake2s("café", encoding="latin-1")
        == hashlib.blake2s("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_blake2s("\ud800")
    expected = hashlib.blake2s(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_blake2s("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_blake2s


def test_digest_size() -> None:
    """digest_size sets the digest length; out of range raises."""
    assert len(hash_blake2s("hello", digest_size=16)) == 32
    with pytest.raises(ValueError):
        hash_blake2s("hello", digest_size=0)
    with pytest.raises(ValueError):
        hash_blake2s("hello", digest_size=33)
