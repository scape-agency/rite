# =============================================================================
# Test: hash_sha3_512
# =============================================================================

"""
Tests for rite.crypto.hash.hash_sha3_512.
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
from rite.crypto.hash import hash_sha3_512 as exported
from rite.crypto.hash.hash_sha3_512 import hash_sha3_512

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = (
        "75d527c368f2efe848ecf6b073a36767800805e9eef2b1857d5f984f036eb6df"
        "891d75f72d9b154518c1cd58835286d1da9a38deba3de98b5a53e5ed78a84976"
    )
    assert hash_sha3_512("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_sha3_512("") == hashlib.sha3_512(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_sha3_512(data) == hash_sha3_512("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert (
        hash_sha3_512("café") == hashlib.sha3_512("café".encode()).hexdigest()
    )
    assert (
        hash_sha3_512("café", encoding="latin-1")
        == hashlib.sha3_512("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_sha3_512("\ud800")
    expected = hashlib.sha3_512(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_sha3_512("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_sha3_512
