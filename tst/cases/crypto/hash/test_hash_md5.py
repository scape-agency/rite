# =============================================================================
# Test: hash_md5
# =============================================================================

"""
Tests for rite.crypto.hash.hash_md5.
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
from rite.crypto.hash import hash_md5 as exported
from rite.crypto.hash.hash_md5 import hash_md5

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = "5d41402abc4b2a76b9719d911017c592"
    assert hash_md5("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_md5("") == hashlib.md5(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_md5(data) == hash_md5("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert hash_md5("café") == hashlib.md5("café".encode()).hexdigest()
    assert (
        hash_md5("café", encoding="latin-1")
        == hashlib.md5("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_md5("\ud800")
    expected = hashlib.md5(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_md5("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_md5


def test_marked_not_for_security(monkeypatch: pytest.MonkeyPatch) -> None:
    """The hash is created with usedforsecurity=False (FIPS builds)."""
    seen: dict[str, object] = {}
    real = hashlib.md5

    def spy(data: bytes, **kwargs: object) -> object:
        seen.update(kwargs)
        return real(data, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(hashlib, "md5", spy)
    hash_md5("x")
    assert seen == {"usedforsecurity": False}
