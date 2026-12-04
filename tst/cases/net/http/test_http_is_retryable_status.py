# =============================================================================
# Test: http_is_retryable_status
# =============================================================================

"""
Tests for rite.net.http.http_is_retryable_status.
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
from rite.net.http.http_is_retryable_status import (
    http_is_retryable_status,
    RETRYABLE_STATUSES,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "status,expected",
    [
        (408, True),
        (425, True),
        (429, True),
        (500, True),
        (501, True),
        (503, True),
        (599, True),
        (200, False),
        (301, False),
        (400, False),
        (404, False),
        (600, False),
        (-1, False),
        (True, False),
        ("503", False),
        (503.0, False),
        (None, False),
    ],
)
def test_http_is_retryable_status(status: Any, expected: bool) -> None:
    """Throttling, timeouts and 5xx are retryable."""
    assert http_is_retryable_status(status) is expected
    assert 429 in RETRYABLE_STATUSES
