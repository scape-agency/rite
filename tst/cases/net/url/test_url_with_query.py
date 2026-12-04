# =============================================================================
# Test: url_with_query
# =============================================================================

"""
Tests for rite.net.url.url_with_query.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.net.url.url_with_query import url_with_query

# =============================================================================
# Test Functions
# =============================================================================


def test_url_with_query_appends() -> None:
    """Parameters go after the query and before the fragment."""
    assert (
        url_with_query("/lobby/?a=1#top", {"all": "1"}, skip="1")
        == "/lobby/?a=1&all=1&skip=1#top"
    )
    assert url_with_query("/search", q="a b&c") == "/search?q=a+b%26c"
    assert (
        url_with_query("https://x.org/p#f", {"n": 2})
        == "https://x.org/p?n=2#f"
    )


def test_url_with_query_trailing_separators() -> None:
    """A trailing ? or & is reused, not doubled."""
    assert url_with_query("/s?", {"a": "1"}) == "/s?a=1"
    assert url_with_query("/s?a=1&", {"b": "2"}) == "/s?a=1&b=2"


def test_url_with_query_sequences_and_overrides() -> None:
    """Sequences repeat the key; keyword arguments win."""
    assert url_with_query("/s", {"tag": ["x", "y"]}) == "/s?tag=x&tag=y"
    assert url_with_query("/s", {"a": "1"}, a="2") == "/s?a=2"
    assert url_with_query("/s", {"é": "ü"}) == "/s?%C3%A9=%C3%BC"


def test_url_with_query_nothing_to_add() -> None:
    """Nothing to add leaves the URL as it is (no lone ?)."""
    assert url_with_query("/s#top") == "/s#top"
    assert url_with_query("/s", {}) == "/s"
    assert url_with_query("/s", None) == "/s"
    assert url_with_query("/s", {"tag": []}) == "/s"
    assert url_with_query("", {"a": "1"}) == "?a=1"
