# =============================================================================
# Test: hash_blake2b
# =============================================================================

"""
Tests for rite.crypto.hash.hash_blake2b.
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
from rite.crypto.hash import hash_blake2b as exported
from rite.crypto.hash.hash_blake2b import hash_blake2b

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = (
        "e4cfa39a3d37be31c59609e807970799caa68a19bfaa15135f165085e01d41a6"
        "5ba1e1b146aeb6bd0092b49eac214c103ccfa3a365954bbbe52f74a2b3620c94"
    )
    assert hash_blake2b("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_blake2b("") == hashlib.blake2b(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_blake2b(data) == hash_blake2b("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert hash_blake2b("café") == hashlib.blake2b("café".encode()).hexdigest()
    assert (
        hash_blake2b("café", encoding="latin-1")
        == hashlib.blake2b("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_blake2b("\ud800")
    expected = hashlib.blake2b(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_blake2b("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_blake2b


def test_digest_size() -> None:
    """digest_size sets the digest length; out of range raises."""
    assert len(hash_blake2b("hello", digest_size=16)) == 32
    with pytest.raises(ValueError):
        hash_blake2b("hello", digest_size=0)
    with pytest.raises(ValueError):
        hash_blake2b("hello", digest_size=65)
