# =============================================================================
# Test: text_normalise_header
# =============================================================================

"""
Tests for rite.text.normalize.text_normalise_header.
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
from rite.text.normalize.text_normalise_header import text_normalise_header

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("header", "expected"),
    [
        ("File Name", "file name"),
        ("file_name", "file name"),
        ("fileName", "file name"),
        ("FILE-NAME", "file name"),
        ("  Alt-Text (EN) ", "alt text en"),
        ("page2Title", "page2 title"),
        ("URLPath", "urlpath"),
        ("expiresAt", "expires at"),
        ("caf" + chr(0xE9), "caf"),
        ("", ""),
        (None, ""),
        (42, "42"),
    ],
)
def test_normalise_header(header: Any, expected: str) -> None:
    """Lower case, camelCase split, other characters one space."""
    assert text_normalise_header(header) == expected
