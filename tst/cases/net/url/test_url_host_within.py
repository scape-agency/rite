# =============================================================================
# Test: url_host_within
# =============================================================================

"""
Tests for rite.net.url.url_host_within.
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
from rite.net.url.url_host_within import url_host_within

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "host,domains,expected",
    [
        ("api.example.org", ["example.org"], True),
        ("example.org", ["example.org"], True),
        ("Example.ORG.", "example.org", True),
        ("a.b.example.org", [".example.org."], True),
        ("evilexample.org", ["example.org"], False),
        ("example.org.evil", ["example.org"], False),
        ("example.org", ["", "  ", None, 3], False),
        ("example.org", [], False),
        ("example.org", None, False),
        ("", ["example.org"], False),
        (".", ["example.org"], False),
        (None, ["example.org"], False),
        (42, ["example.org"], False),
    ],
)
def test_url_host_within(host: Any, domains: Any, expected: bool) -> None:
    """A host is within a domain when equal to it or a subdomain."""
    assert url_host_within(host, domains) is expected
