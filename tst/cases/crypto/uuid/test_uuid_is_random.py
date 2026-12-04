# =============================================================================
# Test: uuid_is_random
# =============================================================================

"""
Tests for rite.crypto.uuid.uuid_is_random.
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
from rite.crypto.uuid.uuid_is_random import uuid_is_random

# =============================================================================
# Test Functions
# =============================================================================


def test_random() -> None:
    """Version-4 UUIDs, as objects or strings, are random."""
    value = uuid.uuid4()
    assert uuid_is_random(value) is True
    assert uuid_is_random(str(value)) is True
    assert uuid_is_random(value.hex.upper()) is True


@pytest.mark.parametrize(
    "value",
    [
        uuid.uuid1(),
        uuid.uuid3(uuid.NAMESPACE_DNS, "x"),
        uuid.uuid5(uuid.NAMESPACE_DNS, "x"),
        uuid.UUID(int=0),
        "not a uuid",
        "",
        None,
        42,
    ],
)
def test_not_random(value: object) -> None:
    """Other versions and non-UUIDs are not random UUIDs."""
    assert uuid_is_random(value) is False
