# =============================================================================
# Test: json_canonical / json_canonical_hash
# =============================================================================

"""
Tests for rite.serialization.json.json_canonical and json_canonical_hash.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime
import hashlib

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_canonical import json_canonical
from rite.serialization.json.json_canonical_hash import json_canonical_hash

# =============================================================================
# Test Functions
# =============================================================================


def test_canonical_text() -> None:
    """Sorted keys, compact separators, non-ASCII kept."""
    assert json_canonical({"b": [1, 2], "a": "é"}) == '{"a":"é","b":[1,2]}'
    assert json_canonical({"b": 1, "a": 2}) == json_canonical({"a": 2, "b": 1})


def test_canonical_refuses_nan_and_unknown() -> None:
    """NaN and unknown types raise; default can handle the latter."""
    with pytest.raises(ValueError):
        json_canonical(float("nan"))
    with pytest.raises(TypeError):
        json_canonical(datetime.date(2024, 5, 1))
    assert json_canonical(datetime.date(2024, 5, 1), default=str) == (
        '"2024-05-01"'
    )


def test_hash() -> None:
    """The hash is the digest of the canonical UTF-8 bytes."""
    expected = hashlib.sha256(b'{"a":1}').hexdigest()
    assert json_canonical_hash({"a": 1}) == f"sha256:{expected}"
    assert json_canonical_hash({"a": 1}, prefix=False) == expected
    assert json_canonical_hash({"a": 1}, algorithm="md5").startswith("md5:")
    assert json_canonical_hash({"a": "é"}) == (
        "sha256:" + hashlib.sha256('{"a":"é"}'.encode()).hexdigest()
    )


def test_hash_errors() -> None:
    """Unknown algorithms raise ValueError."""
    with pytest.raises(ValueError):
        json_canonical_hash({}, algorithm="nope")
    assert json_canonical_hash(datetime.date(2024, 1, 1), default=str)
