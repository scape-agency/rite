# =============================================================================
# Test: xml_strip_invalid
# =============================================================================

"""
Tests for rite.markup.xml.xml_strip_invalid.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import xml.etree.ElementTree as ET

# Import | Local Modules
from rite.markup.xml.xml_escape import xml_escape
from rite.markup.xml.xml_strip_invalid import xml_strip_invalid

# =============================================================================
# Test Functions
# =============================================================================


def test_xml_strip_invalid_removes() -> None:
    """C0 controls but tab/LF/CR, surrogates, U+FFFE/FFFF go."""
    assert xml_strip_invalid("a\x0bb\x00c\x1f") == "abc"
    assert xml_strip_invalid("x\ud800y\udfffz") == "xyz"
    assert xml_strip_invalid("\ufffe\uffffok") == "ok"


def test_xml_strip_invalid_keeps() -> None:
    """Tab, line feed, carriage return and other characters stay."""
    text = "t\tn\nr\r é \U0001f600 \x7f \x85"
    assert xml_strip_invalid(text) == text


def test_xml_strip_invalid_any_value() -> None:
    """None gives an empty string; others are read with str()."""
    assert xml_strip_invalid(None) == ""
    assert xml_strip_invalid(7) == "7"


def test_xml_strip_invalid_output_parses() -> None:
    """Every code point below U+10000 survives an XML round trip."""
    text = "".join(chr(c) for c in range(0x10000))
    root = ET.fromstring(f"<r>{xml_escape(text)}</r>")
    assert root.text is not None
