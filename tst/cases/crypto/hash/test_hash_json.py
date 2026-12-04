# =============================================================================
# Test: hash_json
# =============================================================================

"""
Tests for rite.crypto.hash.hash_json.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date
import hashlib
import json
import math

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.hash.hash_json import hash_json

# =============================================================================
# Test Functions
# =============================================================================


def _canonical(value: object) -> bytes:
    """Return the documented canonical form of ``value``."""
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def test_canonical_form() -> None:
    """The digest is SHA-256 of the documented canonical JSON."""
    value = {"b": [1, 2.5, None, True], "a": {"z": "é", "y": "日本"}}
    assert hash_json(value) == hashlib.sha256(_canonical(value)).hexdigest()


def test_key_order_does_not_matter() -> None:
    """Dicts with the same items hash the same."""
    assert hash_json({"a": 1, "b": 2}) == hash_json({"b": 2, "a": 1})


def test_other_algorithm() -> None:
    """algorithm selects the hash."""
    expected = hashlib.md5(_canonical([1]), usedforsecurity=False).hexdigest()
    assert hash_json([1], "md5") == expected


def test_default_handles_unknown_types() -> None:
    """default= serialises values json cannot handle."""
    with pytest.raises(TypeError):
        hash_json({"d": date(2026, 1, 2)})
    assert hash_json({"d": date(2026, 1, 2)}, default=str) == hash_json(
        {"d": "2026-01-02"}
    )


def test_lone_surrogate_hashed() -> None:
    """A lone surrogate from a decoded JSON body does not raise."""
    assert len(hash_json({"k": "\ud800"})) == 64


def test_nan_is_deterministic() -> None:
    """NaN serialises as the NaN token, as json.dumps does."""
    assert hash_json(math.nan) == hash_json(float("nan"))


def test_circular_reference_raises() -> None:
    """A circular structure raises ValueError."""
    value: list[object] = []
    value.append(value)
    with pytest.raises(ValueError):
        hash_json(value)
