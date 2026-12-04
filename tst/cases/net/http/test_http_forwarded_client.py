# =============================================================================
# Test: http_forwarded_client
# =============================================================================

"""
Tests for rite.net.http.http_forwarded_client.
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
from rite.net.http.http_forwarded_client import http_forwarded_client

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "remote,xff,count,expected",
    [
        # Default: one proxy, trusted only from loopback or a unix socket.
        ("127.0.0.1", "198.51.100.7", None, "198.51.100.7"),
        ("::1", "198.51.100.7", None, "198.51.100.7"),
        ("[::1]:5000", "198.51.100.7:1234", None, "198.51.100.7"),
        ("", "198.51.100.7", None, "198.51.100.7"),
        (None, None, None, None),
        ("203.0.113.5", "1.1.1.1", None, "203.0.113.5"),
        ("127.0.0.1", "", None, "127.0.0.1"),
        ("127.0.0.1", "spoof, 198.51.100.7", None, "198.51.100.7"),
        ("127.0.0.1", "junk", None, "127.0.0.1"),
        ("::ffff:127.0.0.1", "198.51.100.7", None, "198.51.100.7"),
        # Explicit counts.
        ("10.0.0.2", "1.1.1.1, 203.0.113.9", 1, "203.0.113.9"),
        ("10.0.0.2", "1.1.1.1, 203.0.113.9, 10.0.0.9", 2, "203.0.113.9"),
        ("10.0.0.2", "203.0.113.9", 2, "10.0.0.2"),
        ("", "203.0.113.9", 3, "203.0.113.9"),
        ("10.0.0.2", "1.1.1.1", 0, "10.0.0.2"),
        ("10.0.0.2", "1.1.1.1", -3, "10.0.0.2"),
        ("10.0.0.2", " , ,", 1, "10.0.0.2"),
        # Unparsable peer.
        ("not-an-ip", "1.1.1.1", 1, None),
    ],
)
def test_http_forwarded_client(
    remote: Any, xff: Any, count: int | None, expected: str | None
) -> None:
    """The client is read from the right of X-Forwarded-For."""
    assert http_forwarded_client(remote, xff, count) == expected


@pytest.mark.parametrize("count", [True, "1", 1.0])
def test_http_forwarded_client_bad_count(count: Any) -> None:
    """A proxy count that is not an int raises TypeError."""
    with pytest.raises(TypeError):
        http_forwarded_client("10.0.0.1", "1.1.1.1", count)
