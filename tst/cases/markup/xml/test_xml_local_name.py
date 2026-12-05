# =============================================================================
# Test: xml_local_name
# =============================================================================

"""
Tests for rite.markup.xml.xml_local_name.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from xml.etree.ElementTree import (
    Comment,
    fromstring,
    ProcessingInstruction,
    TreeBuilder,
    XMLParser,
)

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.xml.xml_local_name import xml_local_name

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("tag", "expected"),
    [
        ("{urn:x}Point", "Point"),
        ("Point", "Point"),
        ("{}Point", "Point"),
        ("{urn:x}", ""),
        ("", ""),
        (None, ""),
        (Comment, ""),
        (ProcessingInstruction, ""),
    ],
)
def test_xml_local_name(tag: object, expected: str) -> None:
    """The part after the namespace; non-string tags give ""."""
    assert xml_local_name(tag) == expected


def test_xml_local_name_iter_skips_comments() -> None:
    """A comment kept by the parser gives "" instead of raising."""
    parser = XMLParser(target=TreeBuilder(insert_comments=True))
    root = fromstring('<a xmlns="urn:x"><!-- c --><b/></a>', parser)
    names = [xml_local_name(e.tag) for e in root.iter()]
    assert names == ["a", "", "b"]
