# =============================================================================
# Test: slug_hash
# =============================================================================

"""
Tests for rite.text.slug.slug_hash.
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
from rite.text.slug.slug_hash import hash_slug

# =============================================================================
# Test Functions
# =============================================================================


def test_hash_slug_default() -> None:
    """Eight sha1 hex digits of the folded text, with a prefix."""
    assert hash_slug("hello") == hashlib.sha1(b"hello").hexdigest()[:8]
    assert hash_slug("Hello", "h-") == "h-aaf4c61d"
    assert hash_slug("  CAFÉ ") == hash_slug("café")
    assert hash_slug("cafe\u0301") == hash_slug("café")


def test_hash_slug_blank() -> None:
    """Blank text gives an empty string."""
    assert hash_slug("") == ""
    assert hash_slug(" \n\t", "p-") == ""


def test_hash_slug_md5_unfolded() -> None:
    """The template/idml fingerprint: full md5 of the raw slug."""
    digest = hashlib.md5(b"My-Slug", usedforsecurity=False).hexdigest()
    assert (
        hash_slug("My-Slug", length=32, algorithm="md5", fold=False) == digest
    )


def test_hash_slug_surrogates() -> None:
    """A lone surrogate is hashed, not refused."""
    assert len(hash_slug("a\ud800")) == 8


def test_hash_slug_bad_arguments() -> None:
    """A non-positive length, unknown or variable-size algorithm raise."""
    with pytest.raises(ValueError):
        hash_slug("x", length=0)
    with pytest.raises(ValueError):
        hash_slug("x", algorithm="nope")
    with pytest.raises(ValueError):
        hash_slug("x", algorithm="shake_128")
