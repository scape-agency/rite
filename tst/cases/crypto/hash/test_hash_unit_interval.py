# =============================================================================
# Test: hash_unit_interval
# =============================================================================

"""
Tests for rite.crypto.hash.hash_unit_interval.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib
import math
from unittest import mock

# Import | Local Modules
from rite.crypto.hash import hash_unit_interval as exported
from rite.crypto.hash.hash_unit_interval import hash_unit_interval

# =============================================================================
# Test Functions
# =============================================================================


def test_matches_seeded_unit() -> None:
    """Same formula as sturnus-geometry seeded_unit."""
    digest = hashlib.sha256(b"7|a|3").digest()
    expected = int.from_bytes(digest[:8], "big") / 2**64
    assert hash_unit_interval(7, "a", 3) == expected
    assert hash_unit_interval(7, "a") == 0.5554517900382977


def test_stable_and_in_range() -> None:
    """Repeated calls agree; values stay in [0, 1)."""
    values = [hash_unit_interval("seed", index) for index in range(500)]
    assert values == [hash_unit_interval("seed", i) for i in range(500)]
    assert all(0.0 <= value < 1.0 for value in values)
    assert len(set(values)) == 500


def test_unicode_and_no_parts() -> None:
    """Unicode, lone surrogates and no parts all work."""
    assert 0.0 <= hash_unit_interval("日本", "\ud800") < 1.0
    assert 0.0 <= hash_unit_interval() < 1.0


def test_never_returns_one() -> None:
    """A digest that would round to 1.0 is clamped below 1.0."""
    fake = mock.Mock()
    fake.digest.return_value = b"\xff" * 32
    target = "rite.crypto.hash.hash_unit_interval.hashlib.sha256"
    with mock.patch(target, return_value=fake):
        value = hash_unit_interval("x")
    assert value < 1.0
    assert value == math.nextafter(1.0, 0.0)


def test_exported() -> None:
    """The function is exported from the hash package."""
    assert exported is hash_unit_interval
