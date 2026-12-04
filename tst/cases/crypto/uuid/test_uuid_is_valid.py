# =============================================================================
# Test: uuid_is_valid
# =============================================================================

"""
Tests for rite.crypto.uuid.uuid_is_valid.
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
from rite.crypto.uuid.uuid_is_valid import uuid_is_valid

# =============================================================================
# Test Functions
# =============================================================================

V1 = "a8098c1a-f86e-11da-bd1a-00112444be1e"
V4 = "550e8400-e29b-41d4-a716-446655440000"


def test_any_version_by_default() -> None:
    """Canonical strings of any version are valid."""
    assert uuid_is_valid(V4) is True
    assert uuid_is_valid(V1) is True
    assert uuid_is_valid(str(uuid.uuid5(uuid.NAMESPACE_DNS, "x"))) is True
    assert uuid_is_valid("00000000-0000-0000-0000-000000000000") is True


def test_version_filter() -> None:
    """version= requires that version."""
    assert uuid_is_valid(V4, version=4) is True
    assert uuid_is_valid(V1, version=4) is False
    assert uuid_is_valid(V1, version=1) is True
    nil = "00000000-0000-0000-0000-000000000000"
    assert uuid_is_valid(nil, version=4) is False


def test_uuid_instances() -> None:
    """UUID objects are valid, subject to the version filter."""
    value = uuid.uuid4()
    assert uuid_is_valid(value) is True
    assert uuid_is_valid(value, version=4) is True
    assert uuid_is_valid(value, version=1) is False


@pytest.mark.parametrize(
    "value",
    [
        V4.upper(),
        V4.replace("-", ""),
        "{" + V4 + "}",
        "urn:uuid:" + V4,
        " " + V4,
        V4 + "\n",
    ],
)
def test_strict_refuses_other_forms(value: str) -> None:
    """Strict mode only takes the canonical lower-case hyphenated form."""
    assert uuid_is_valid(value) is False


@pytest.mark.parametrize(
    "value",
    [V4.upper(), V4.replace("-", ""), "{" + V4 + "}", "urn:uuid:" + V4],
)
def test_lenient_accepts_other_forms(value: str) -> None:
    """strict=False takes any form uuid.UUID parses."""
    assert uuid_is_valid(value, strict=False) is True


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "invalid",
        "550e8400-e29b-41d4-a716",
        V4 + "0",
        "g50e8400-e29b-41d4-a716-446655440000",
        "５５０e8400-e29b-41d4-a716-446655440000",
        "550e8400e29b41d4a716_4466554400",
        " 550e8400e29b41d4a716446655440000"[:32],
        "550e8400e29b41d4a71644665544000 ",
        "\x00" * 36,
        12345,
        uuid.uuid4().int,
        uuid.uuid4().bytes,
        ["550e8400-e29b-41d4-a716-446655440000"],
    ],
)
def test_invalid_never_raises(value: object) -> None:
    """Non-UUIDs and wrong types give False instead of raising."""
    assert uuid_is_valid(value) is False
    assert uuid_is_valid(value, strict=False) is False
