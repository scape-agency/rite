# =============================================================================
# Test: email_parse_tag_list
# =============================================================================

"""
Tests for rite.net.email.email_parse_tag_list.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.email.email_parse_tag_list import email_parse_tag_list

# =============================================================================
# Test Functions
# =============================================================================


def test_email_parse_tag_list_dmarc() -> None:
    """Names lower-cased, values stripped, inner spaces kept."""
    assert email_parse_tag_list(
        " v=DMARC1 ; P = reject; rua=mailto:a@b.example, mailto:c@d.example ;"
    ) == {
        "v": "DMARC1",
        "p": "reject",
        "rua": "mailto:a@b.example, mailto:c@d.example",
    }


def test_email_parse_tag_list_dkim() -> None:
    """remove_whitespace joins folded base64 values."""
    record = "v=DKIM1; k=rsa;\n p=MIGfMA0G\tCSqGSIb3 DQEB"
    assert email_parse_tag_list(record, remove_whitespace=True) == {
        "v": "DKIM1",
        "k": "rsa",
        "p": "MIGfMA0GCSqGSIb3DQEB",
    }


def test_email_parse_tag_list_skips_and_first_wins() -> None:
    """Parts without = or a name are skipped; first value wins."""
    assert email_parse_tag_list("a=1; junk; =x; ; A=2; b=") == {
        "a": "1",
        "b": "",
    }


@pytest.mark.parametrize("value", ["", None, b"v=DKIM1"])
def test_email_parse_tag_list_empty(value: object) -> None:
    """Empty or non-text gives {}."""
    assert email_parse_tag_list(value) == {}
