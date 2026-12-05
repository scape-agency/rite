# =============================================================================
# Test: uuid_find
# =============================================================================

"""
Tests for rite.crypto.uuid.uuid_find.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any
import uuid

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.uuid.uuid_find import uuid_find

# =============================================================================
# Test Functions
# =============================================================================

A = "0f8fad5b-d9cb-469f-a165-70867728950e"
B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (A, A),
        (A.upper(), A),
        (A.replace("-", ""), A),
        (f"https://x.example/brands/{A}/assets/{B}/", B),
        (f"/r/{B}?next=/b/{A}", A),
        (f"id:{A}.", A),
        ("0f8fad5b-d9cb-469f-a165-7086772895", None),
        ("no id", None),
        ("", None),
        (None, None),
    ],
)
def test_uuid_find(text: Any, expected: str | None) -> None:
    """The last UUID in the text, with or without hyphens."""
    found = uuid_find(text)
    if expected is None:
        assert found is None
    else:
        assert found == uuid.UUID(expected)
