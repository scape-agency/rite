# =============================================================================
# Test: uuid_from_name
# =============================================================================

"""
Tests for rite.crypto.uuid.uuid_from_name.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import uuid

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.uuid.uuid_from_name import uuid_from_name

# =============================================================================
# Test Functions
# =============================================================================


def test_known_value() -> None:
    """Matches uuid.uuid5 for the DNS namespace."""
    result = uuid_from_name(uuid.NAMESPACE_DNS, "example.com")
    assert str(result) == "cfbff0d1-9375-5685-968c-48ce8b15ae17"
    assert result.version == 5


def test_deterministic_and_distinct() -> None:
    """Same input gives the same UUID; different names differ."""
    first = uuid_from_name(uuid.NAMESPACE_URL, "a")
    assert first == uuid_from_name(uuid.NAMESPACE_URL, "a")
    assert first != uuid_from_name(uuid.NAMESPACE_URL, "b")
    assert first != uuid_from_name(uuid.NAMESPACE_DNS, "a")


def test_string_namespace() -> None:
    """A namespace may be given as a string."""
    assert uuid_from_name(str(uuid.NAMESPACE_DNS), "é") == uuid.uuid5(
        uuid.NAMESPACE_DNS, "é"
    )


def test_bad_namespace() -> None:
    """A malformed or wrong-typed namespace raises."""
    with pytest.raises(ValueError):
        uuid_from_name("not-a-uuid", "x")
    with pytest.raises(TypeError):
        uuid_from_name(None, "x")  # type: ignore[arg-type]


def test_bad_name() -> None:
    """A non-string name raises TypeError."""
    with pytest.raises(TypeError):
        uuid_from_name(uuid.NAMESPACE_DNS, None)  # type: ignore[arg-type]
