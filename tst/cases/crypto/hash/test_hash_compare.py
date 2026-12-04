# =============================================================================
# Test: hash_compare
# =============================================================================

"""
Tests for rite.crypto.hash.hash_compare.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.hash.hash_compare import hash_compare

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("left", "right"),
    [
        ("secret", "secret"),
        (b"secret", b"secret"),
        ("secret", b"secret"),
        (bytearray(b"secret"), memoryview(b"secret")),
        ("café", "café"),
        ("", ""),
    ],
)
def test_equal(left: object, right: object) -> None:
    """Equal text or bytes compare equal."""
    assert hash_compare(left, right) is True


@pytest.mark.parametrize(
    ("left", "right"),
    [
        ("secret", "Secret"),
        ("secret", "secret "),
        ("secret", ""),
        ("café", "cafe"),
        (None, None),
        (None, "secret"),
        ("secret", None),
        (1, 1),
        (["a"], ["a"]),
        ("\ud800", "\ud800"),
        ("\ud800", b"\xed\xa0\x80"),
    ],
)
def test_unequal_or_hostile(left: object, right: object) -> None:
    """Different, missing, wrong-type or unencodable values never match."""
    assert hash_compare(left, right) is False
