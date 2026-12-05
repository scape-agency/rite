# =============================================================================
# Test: mime_is_json
# =============================================================================

"""
Tests for rite.net.mime.mime_is_json.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.mime.mime_is_json import mime_is_json

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("mime", "expected"),
    [
        ("application/json", True),
        ("APPLICATION/JSON", True),
        ("application/json; charset=utf-8", True),
        (" application/json ", True),
        ("application/problem+json", True),
        ("application/vnd.api+json;ext=x", True),
        ("application/ld+json", True),
        ("text/json", False),
        ("application/jsonp", False),
        ("application/json-patch", False),
        ("application/+json", False),
        ("+json", False),
        ("/x+json", False),
        ("json", False),
        ("", False),
        (None, False),
        (b"application/json", False),
    ],
)
def test_mime_is_json(mime: object, expected: bool) -> None:
    """application/json and +json types, parameters ignored."""
    assert mime_is_json(mime) is expected
