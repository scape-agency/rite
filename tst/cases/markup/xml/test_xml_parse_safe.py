# =============================================================================
# Test: xml_parse_safe
# =============================================================================

"""
Tests for rite.markup.xml.xml_parse_safe (hostile input included).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.xml.xml_parse_safe import MAX_XML_BYTES, xml_parse_safe

# =============================================================================
# Test Functions
# =============================================================================


def test_xml_parse_safe_text_and_bytes() -> None:
    """Text, UTF-8 bytes (with or without BOM) and UTF-16 bytes parse."""
    assert xml_parse_safe("<root><a>1</a></root>").find("a").text == "1"
    assert xml_parse_safe('<?xml version="1.0"?><r>é</r>').text == "é"
    assert xml_parse_safe("<r>é</r>".encode()).text == "é"
    assert xml_parse_safe(b"\xef\xbb\xbf<r>x</r>").text == "x"
    assert xml_parse_safe("\ufeff<r>x</r>").text == "x"
    data = '<?xml version="1.0" encoding="UTF-16"?><r>é</r>'
    assert xml_parse_safe(data.encode("utf-16")).text == "é"
    assert (
        xml_parse_safe(b"\xfe\xff" + "<r>y</r>".encode("utf-16-be")).text
        == "y"
    )


@pytest.mark.parametrize(
    "data",
    [
        '<!DOCTYPE x [<!ENTITY a "b">]><x>&a;</x>',
        '<!doctype x SYSTEM "file:///etc/passwd"><x/>',
        '<?xml version="1.0"?>\n<!DOCTYPE lolz [<!ENTITY lol "lol">'
        '<!ENTITY lol2 "&lol;&lol;">]><lolz>&lol2;</lolz>',
        '<! ENTITY x "y"><x/>',
        "<!ELEMENT x ANY><x/>",
        "<!ATTLIST x a CDATA #IMPLIED><x/>",
        "<!NOTATION n SYSTEM 'x'><x/>",
        "<!DOCTYPE x>".encode("utf-16"),
    ],
)
def test_xml_parse_safe_refuses_declarations(data: str | bytes) -> None:
    """DTDs and every declaration type are refused."""
    with pytest.raises(ValueError, match="not allowed"):
        xml_parse_safe(data)


@pytest.mark.parametrize(
    "data", ["<r>", "not xml", "", "<a/><b/>", "<r>\ud800</r>"]
)
def test_xml_parse_safe_refuses_malformed(data: str) -> None:
    """Malformed XML raises ValueError, not ParseError."""
    with pytest.raises(ValueError):
        xml_parse_safe(data)


def test_xml_parse_safe_refuses_bad_encoding() -> None:
    """Bytes that are neither UTF-8 nor UTF-16 are refused."""
    with pytest.raises(ValueError, match="UTF"):
        xml_parse_safe(b"<r>\xff\xfe\xfd</r>")
    with pytest.raises(ValueError, match="UTF"):
        xml_parse_safe(b"\xff\xfe\x00\xd8")


def test_xml_parse_safe_size_cap() -> None:
    """Input over the cap is refused before parsing."""
    assert MAX_XML_BYTES == 32 * 1024 * 1024
    with pytest.raises(ValueError, match="larger"):
        xml_parse_safe("<r>" + "x" * 100 + "</r>", max_bytes=50)
    assert xml_parse_safe("<r/>", max_bytes=4).tag == "r"
