# =============================================================================
# Test: hash_parts
# =============================================================================

"""
Tests for rite.crypto.hash.hash_parts.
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
from rite.crypto.hash.hash_parts import hash_parts

# =============================================================================
# Test Functions
# =============================================================================


def test_boundaries_count() -> None:
    """Moving a boundary changes the digest."""
    digests = {hash_parts("ab", "c"), hash_parts("a", "bc"), hash_parts("abc")}
    assert len(digests) == 3


def test_matches_sturnus_layout() -> None:
    """Each part is fed as b"<len>:" plus its bytes."""
    assert hash_parts("ab", "c") == hashlib.sha256(b"2:ab1:c").hexdigest()
    assert hash_parts("x", None)[:16] == "178af0ec716dee7f"


def test_none_and_empty_equal() -> None:
    """None hashes like an empty part."""
    assert hash_parts(None) == hash_parts("") == hash_parts(b"")


def test_no_parts() -> None:
    """No parts gives the digest of nothing."""
    assert hash_parts() == hashlib.sha256(b"").hexdigest()


def test_unicode_and_bytes() -> None:
    """Text is UTF-8; the length prefix counts bytes."""
    assert hash_parts("é") == hashlib.sha256("2:é".encode()).hexdigest()
    assert hash_parts("é") == hash_parts(bytearray("é".encode()))
    assert hash_parts(memoryview(b"a")) == hash_parts("a")


def test_lone_surrogate() -> None:
    """A lone surrogate is hashed, not refused."""
    assert len(hash_parts("\ud800")) == 64


def test_algorithm() -> None:
    """algorithm selects the hash; bad names raise."""
    assert hash_parts("a", algorithm="md5") == hashlib.md5(b"1:a").hexdigest()
    with pytest.raises(ValueError):
        hash_parts("a", algorithm="shake_256")


@pytest.mark.parametrize("part", [1, 1.5, ["a"], object()])
def test_bad_part_type(part: object) -> None:
    """Parts other than text, bytes or None raise TypeError."""
    with pytest.raises(TypeError):
        hash_parts("a", part)  # type: ignore[arg-type]
