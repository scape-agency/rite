# =============================================================================
# Test: mime_essence
# =============================================================================

"""
Tests for rite.net.mime.mime_essence.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.mime.mime_essence import mime_essence

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,expected",
    [
        ("audio/webm;codecs=opus", "audio/webm"),
        ("Text/HTML; charset=UTF-8", "text/html"),
        ("  image/PNG  ", "image/png"),
        ("junk", "junk"),
        (";charset=utf-8", ""),
        ("", ""),
        (None, ""),
        (b"text/html", ""),
        (42, ""),
    ],
)
def test_mime_essence(value: Any, expected: str) -> None:
    """The type/subtype part, lower-cased; never raises."""
    assert mime_essence(value) == expected
