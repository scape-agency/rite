# =============================================================================
# Test: hash_sha384
# =============================================================================

"""
Tests for rite.crypto.hash.hash_sha384.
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
from rite.crypto.hash import hash_sha384 as exported
from rite.crypto.hash.hash_sha384 import hash_sha384

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = (
        "59e1748777448c69de6b800d7a33bbfb9ff1b463e44354c3553bcdb9c666fa90"
        "125a3c79f90397bdf5f6a13de828684f"
    )
    assert hash_sha384("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_sha384("") == hashlib.sha384(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_sha384(data) == hash_sha384("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert hash_sha384("café") == hashlib.sha384("café".encode()).hexdigest()
    assert (
        hash_sha384("café", encoding="latin-1")
        == hashlib.sha384("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_sha384("\ud800")
    expected = hashlib.sha384(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_sha384("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_sha384
