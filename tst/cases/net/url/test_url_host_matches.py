# =============================================================================
# Test: url_host_matches
# =============================================================================

"""
Tests for rite.net.url.url_host_matches.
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
from rite.net.url.url_host_matches import url_host_matches

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("host", "patterns", "expected"),
    [
        ("example.org", ["example.org"], True),
        ("Example.ORG.", [" example.org. "], True),
        ("www.example.org", ["example.org"], False),
        ("www.example.org", ["*.example.org"], True),
        ("a.b.example.org", ["*.example.org"], True),
        ("example.org", ["*.example.org"], False),
        ("badexample.org", ["*.example.org"], False),
        ("x.com", ["*.com"], False),
        ("x.co.uk", ["*.co.uk"], True),
        ("example.org", ["", None, "*."], False),
        ("", ["example.org"], False),
        (None, ["example.org"], False),
        ("example.org", [], False),
        ("a.example.org", ("other.org", "*.example.org"), True),
    ],
)
def test_host_matches(host: Any, patterns: Any, expected: bool) -> None:
    """Exact names, and *.domain for strict subdomains."""
    assert url_host_matches(host, patterns) is expected
