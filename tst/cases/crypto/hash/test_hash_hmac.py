# =============================================================================
# Test: hash_hmac
# =============================================================================

"""
Tests for rite.crypto.hash.hash_hmac.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib
import hmac

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.hash.hash_hmac import hash_hmac

# =============================================================================
# Test Functions
# =============================================================================


def test_default_sha256() -> None:
    """The default algorithm is SHA-256."""
    expected = hmac.new(b"key", b"message", hashlib.sha256).hexdigest()
    assert hash_hmac("key", "message") == expected


def test_rfc4231_case_2() -> None:
    """RFC 4231 test case 2 (HMAC-SHA-256 and HMAC-SHA-512)."""
    key = "Jefe"
    msg = "what do ya want for nothing?"
    assert hash_hmac(key, msg) == (
        "5bdcc146bf60754e6a042426089575c7" "5a003f089d2739839dec58b964ec3843"
    )
    assert hash_hmac(key, msg, "sha512").startswith("164b7a7bfcf819e2")


@pytest.mark.parametrize("algorithm", ["sha1", "md5", "sha3_256", "blake2b"])
def test_any_algorithm(algorithm: str) -> None:
    """Any hashlib algorithm can be used."""
    expected = hmac.new(b"k", b"m", algorithm).hexdigest()
    assert hash_hmac(b"k", b"m", algorithm) == expected


def test_str_and_bytes_agree() -> None:
    """Text and bytes inputs give the same HMAC."""
    assert hash_hmac("clé", "mésage") == hash_hmac(
        "clé".encode(), bytearray("mésage".encode())
    )


def test_errors_handler() -> None:
    """errors= lets lone surrogates through; strict raises."""
    with pytest.raises(UnicodeEncodeError):
        hash_hmac("k", "\ud800")
    expected = hmac.new(
        b"k", "\ud800".encode("utf-8", "surrogatepass"), "sha256"
    ).hexdigest()
    assert hash_hmac("k", "\ud800", errors="surrogatepass") == expected


@pytest.mark.parametrize("key", ["", b"", bytearray()])
def test_empty_key_refused(key: str | bytes) -> None:
    """An empty key cannot sign (anyone could forge it)."""
    with pytest.raises(ValueError, match="empty"):
        hash_hmac(key, "message")


@pytest.mark.parametrize("algorithm", ["shake_128", "new", "nope"])
def test_bad_algorithm_refused(algorithm: str) -> None:
    """Unsupported algorithms raise ValueError."""
    with pytest.raises(ValueError):
        hash_hmac("key", "message", algorithm)
