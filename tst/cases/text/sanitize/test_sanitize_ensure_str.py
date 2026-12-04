# =============================================================================
# Test: sanitize_ensure_str
# =============================================================================

"""
Tests for rite.text.sanitize.sanitize_ensure_str.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.text.sanitize.sanitize_ensure_str import ensure_str

# =============================================================================
# Test Functions
# =============================================================================


def test_ensure_str() -> None:
    """None gives an empty string; other values are read with str()."""
    assert ensure_str(None) == ""
    assert ensure_str(0) == "0"
    assert ensure_str(False) == "False"
    assert ensure_str("x") == "x"
