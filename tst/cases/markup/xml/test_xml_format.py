# =============================================================================
# Test: xml_format
# =============================================================================

"""
Tests for rite.markup.xml.xml_format.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.xml.xml_format import (
    xml_format,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_xml_format_basic() -> None:
    """Test xml_format formats basic XML."""
    xml = "<root><child>text</child></root>"
    result = xml_format(xml)
    assert "<root>" in result
    assert "<child>text</child>" in result
    assert "</root>" in result


def test_xml_format_adds_indentation() -> None:
    """Test xml_format adds indentation."""
    xml = "<root><child>text</child></root>"
    result = xml_format(xml)
    # Should have newlines and indentation
    assert "\n" in result


def test_xml_format_custom_indent() -> None:
    """Test xml_format with custom indentation."""
    xml = "<root><child>text</child></root>"
    result = xml_format(xml, indent="    ")  # 4 spaces
    assert result is not None
    # Verify it has some indentation
    assert "\n" in result


def test_xml_format_multiple_children() -> None:
    """Test xml_format with multiple child elements."""
    xml = "<root><a>1</a><b>2</b><c>3</c></root>"
    result = xml_format(xml)
    assert "<a>1</a>" in result
    assert "<b>2</b>" in result
    assert "<c>3</c>" in result


def test_xml_format_nested_structure() -> None:
    """Test xml_format with nested structure."""
    xml = "<root><parent><child>text</child></parent></root>"
    result = xml_format(xml)
    assert "<child>text</child>" in result


def test_xml_format_invalid_xml() -> None:
    """Test xml_format raises ValueError for invalid XML."""
    invalid_xml = "<root><unclosed>"
    with pytest.raises(ValueError):
        xml_format(invalid_xml)


def test_xml_format_malformed_xml() -> None:
    """Test xml_format raises ValueError for malformed XML."""
    malformed_xml = "<root>text</root><extra>"
    with pytest.raises(ValueError):
        xml_format(malformed_xml)


def test_xml_format_idempotent() -> None:
    """Formatting formatted XML gives the same result."""
    once = xml_format("<root><a>1</a><b><c/></b></root>")
    assert xml_format(once) == once
    assert "\n\n" not in once


def test_xml_format_keeps_text() -> None:
    """Text with content (not only white space) is kept."""
    assert "<a> x </a>" in xml_format("<root><a> x </a></root>")


@pytest.mark.parametrize(
    "xml",
    [
        '<!DOCTYPE x [<!ENTITY a "b">]><x>&a;</x>',
        '<!DOCTYPE x SYSTEM "file:///etc/passwd"><x/>',
    ],
)
def test_xml_format_refuses_declarations(xml: str) -> None:
    """DTDs and entity declarations are refused."""
    with pytest.raises(ValueError, match="not allowed"):
        xml_format(xml)


def test_xml_format_size_cap() -> None:
    """Input over the cap is refused."""
    with pytest.raises(ValueError, match="larger"):
        xml_format("<r>xxxxxxxx</r>", max_bytes=5)
