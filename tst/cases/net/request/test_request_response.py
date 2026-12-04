# =============================================================================
# Test: RequestResponse
# =============================================================================

"""
Tests for rite.net.request.request_response.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from email.message import Message

# Import | Local Modules
from rite.net.request.request_response import RequestResponse

# =============================================================================
# Test Functions
# =============================================================================


def test_request_response_text() -> None:
    """text decodes with the charset, UTF-8 by default."""
    headers = Message()
    headers["Content-Type"] = "text/plain; charset=latin-1"
    response = RequestResponse(200, headers, "café".encode("latin-1"), "u")
    assert response.text == "café"
    assert response.status == 200 and response.url == "u"
    assert RequestResponse(200, Message(), "é".encode(), "u").text == "é"
