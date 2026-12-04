# =============================================================================
# Test: formats_base64_decode validation and strict mode
# =============================================================================

"""
Validation tests for rite.conversion.formats.formats_base64_decode.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.formats.formats_base64_decode import (
    formats_base64_decode,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("aGVsbG8=", b"hello"),
        ("aGVsbG8", b"hello"),
        ("aGVs\nbG8=\r\n", b"hello"),
        (b"aGVsbG8=", b"hello"),
        ("", b""),
        ("+/+/", b"\xfb\xff\xbf"),
    ],
)
def test_valid(text: str | bytes, expected: bytes) -> None:
    """Valid input decodes; whitespace and missing padding are fine."""
    assert formats_base64_decode(text) == expected


@pytest.mark.parametrize(
    "text",
    ["@@@", "aGVsbG8=!", "a", "aGVsb", "-_8=", "aGVs=bG8", b"\xff\xfe"],
)
def test_invalid(text: str | bytes) -> None:
    """Characters outside the alphabet and bad lengths are invalid."""
    assert formats_base64_decode(text) is None
    assert formats_base64_decode(text, b"?") == b"?"
    with pytest.raises(ValueError, match="invalid base64"):
        formats_base64_decode(text, strict=True)


def test_non_text_input() -> None:
    """Non-text input gives the default or raises in strict mode."""
    assert formats_base64_decode(None) is None  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        formats_base64_decode(123, strict=True)  # type: ignore[arg-type]


def test_validate_false_discards_junk() -> None:
    """validate=False discards characters outside the alphabet."""
    assert formats_base64_decode("aGVs!bG8=", validate=False) == b"hello"
