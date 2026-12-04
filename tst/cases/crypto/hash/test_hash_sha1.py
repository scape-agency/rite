# =============================================================================
# Test: hash_sha1
# =============================================================================

"""
Tests for rite.crypto.hash.hash_sha1.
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
from rite.crypto.hash import hash_sha1 as exported
from rite.crypto.hash.hash_sha1 import hash_sha1

# =============================================================================
# Test Functions
# =============================================================================


def test_known_vector() -> None:
    """The digest of "hello" matches hashlib."""
    expected = "aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d"
    assert hash_sha1("hello") == expected


def test_empty_input() -> None:
    """The empty string hashes like empty bytes."""
    assert hash_sha1("") == hashlib.sha1(b"").hexdigest()


@pytest.mark.parametrize(
    "data",
    [b"hello", bytearray(b"hello"), memoryview(b"hello")],
)
def test_bytes_like_input(data: bytes | bytearray | memoryview) -> None:
    """Bytes-like input hashes like the equivalent text."""
    assert hash_sha1(data) == hash_sha1("hello")


def test_unicode_and_encoding() -> None:
    """Text is encoded with the given encoding."""
    assert hash_sha1("café") == hashlib.sha1("café".encode()).hexdigest()
    assert (
        hash_sha1("café", encoding="latin-1")
        == hashlib.sha1("café".encode("latin-1")).hexdigest()
    )


def test_lone_surrogate_needs_errors() -> None:
    """A lone surrogate raises unless an error handler allows it."""
    with pytest.raises(UnicodeEncodeError):
        hash_sha1("\ud800")
    expected = hashlib.sha1(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_sha1("\ud800", errors="surrogatepass") == expected


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_sha1


def test_marked_not_for_security(monkeypatch: pytest.MonkeyPatch) -> None:
    """The hash is created with usedforsecurity=False (FIPS builds)."""
    seen: dict[str, object] = {}
    real = hashlib.sha1

    def spy(data: bytes, **kwargs: object) -> object:
        seen.update(kwargs)
        return real(data, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(hashlib, "sha1", spy)
    hash_sha1("x")
    assert seen == {"usedforsecurity": False}
