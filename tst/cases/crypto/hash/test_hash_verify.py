# =============================================================================
# Test: hash_verify
# =============================================================================

"""
Tests for rite.crypto.hash.hash_verify.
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
from rite.crypto.hash.hash_verify import hash_verify

# =============================================================================
# Test Functions
# =============================================================================

DIGEST = hashlib.sha256(b"token").hexdigest()


def test_match() -> None:
    """The right plaintext matches its digest."""
    assert hash_verify("token", DIGEST) is True
    assert hash_verify(b"token", DIGEST) is True
    assert hash_verify(memoryview(b"token"), DIGEST) is True


def test_stored_digest_normalised() -> None:
    """Case, whitespace and ASCII bytes of the stored digest are ignored."""
    assert hash_verify("token", f"  {DIGEST.upper()}\n") is True
    assert hash_verify("token", DIGEST.encode("ascii")) is True
    assert hash_verify("token", bytearray(DIGEST.encode("ascii"))) is True


def test_other_algorithm() -> None:
    """The algorithm argument selects the hash."""
    digest = hashlib.sha512(b"token").hexdigest()
    assert hash_verify("token", digest, "sha512") is True
    assert hash_verify("token", digest) is False


def test_encoding_and_errors() -> None:
    """Text is encoded with encoding/errors before hashing."""
    latin = hashlib.sha256("é".encode("latin-1")).hexdigest()
    assert hash_verify("é", latin, encoding="latin-1") is True
    lone = hashlib.sha256(
        "\ud800".encode("utf-8", "surrogatepass")
    ).hexdigest()
    assert hash_verify("\ud800", lone, errors="surrogatepass") is True
    assert hash_verify("\ud800", lone) is False


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ("wrong", DIGEST),
        ("token", DIGEST[:-1]),
        ("token", None),
        ("token", ""),
        ("token", "   "),
        ("token", 123),
        ("token", b"\xff" * 64),
        ("token", "é" * 64),
        (None, DIGEST),
        (123, DIGEST),
        ("", DIGEST),
    ],
)
def test_mismatch_fails_closed(data: object, expected: object) -> None:
    """Wrong, missing or hostile input gives False, never an error."""
    assert hash_verify(data, expected) is False


def test_bad_algorithm_raises() -> None:
    """An unsupported algorithm is a programming error and raises."""
    with pytest.raises(ValueError):
        hash_verify("token", DIGEST, "shake_128")
