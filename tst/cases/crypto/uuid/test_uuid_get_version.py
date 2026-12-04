# =============================================================================
# Test: uuid_get_version
# =============================================================================

"""
Tests for rite.crypto.uuid.uuid_get_version.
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
from rite.crypto.uuid.uuid_get_version import uuid_get_version

# =============================================================================
# Test Functions
# =============================================================================


def test_versions() -> None:
    """Returns the version of UUID objects."""
    assert uuid_get_version(uuid.uuid4()) == 4
    assert uuid_get_version(uuid.uuid1()) == 1
    assert uuid_get_version(uuid.uuid3(uuid.NAMESPACE_DNS, "x")) == 3
    assert uuid_get_version(uuid.uuid5(uuid.NAMESPACE_DNS, "x")) == 5


def test_strings() -> None:
    """Accepts any string form uuid.UUID parses."""
    text = "550E8400E29B41D4A716446655440000"
    assert uuid_get_version(text) == 4


def test_nil_has_no_version() -> None:
    """The nil UUID is not RFC 4122 and has no version."""
    assert uuid_get_version(uuid.UUID(int=0)) is None


def test_invalid() -> None:
    """Malformed strings raise ValueError, other types TypeError."""
    with pytest.raises(ValueError):
        uuid_get_version("nope")
    with pytest.raises(TypeError):
        uuid_get_version(None)  # type: ignore[arg-type]
