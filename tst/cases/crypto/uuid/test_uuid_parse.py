# =============================================================================
# Test: uuid_parse
# =============================================================================

"""
Tests for rite.crypto.uuid.uuid_parse.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from uuid import UUID

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.uuid.uuid_parse import uuid_parse

# =============================================================================
# Test Functions
# =============================================================================


CANONICAL = "550e8400-e29b-41d4-a716-446655440000"


def test_uuid_parse_canonical() -> None:
    """The canonical form and UUID objects come back as UUIDs."""
    assert uuid_parse(CANONICAL) == UUID(CANONICAL)
    value = UUID(CANONICAL)
    assert uuid_parse(value) is value


@pytest.mark.parametrize(
    "value",
    [
        CANONICAL.upper(),
        CANONICAL.replace("-", ""),
        "{" + CANONICAL + "}",
        "urn:uuid:" + CANONICAL,
    ],
)
def test_uuid_parse_lenient_forms(value: str) -> None:
    """Other uuid.UUID forms only when strict is False."""
    assert uuid_parse(value) is None
    assert uuid_parse(value, strict=False) == UUID(CANONICAL)


@pytest.mark.parametrize(
    "value",
    [
        "",
        "not-a-uuid",
        CANONICAL[:-1],
        CANONICAL.replace("-", "_"),
        " " + CANONICAL,
        None,
        42,
        UUID(CANONICAL).bytes,
    ],
)
def test_uuid_parse_refuses(value: object) -> None:
    """Junk, decorations uuid.UUID tolerates, and non-strings give None."""
    assert uuid_parse(value) is None
    assert uuid_parse(value, strict=False) is None
