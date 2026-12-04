# =============================================================================
# Test: mime_guess_extension
# =============================================================================

"""
Tests for rite.net.mime.mime_guess_extension.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.net.mime.mime_guess_extension import mime_guess_extension

# =============================================================================
# Test Functions
# =============================================================================


def test_mime_guess_extension_known_and_unknown() -> None:
    """Guess extension for known and unknown MIME types."""
    assert mime_guess_extension("application/json") == ".json"
    assert mime_guess_extension("image/png") in {".png", ".png"}
    assert mime_guess_extension("unknown/type") is None


def test_mime_guess_extension_normalises_and_empty() -> None:
    """Case and parameters are ignored; empty input gives None."""
    assert mime_guess_extension("Application/JSON; charset=utf-8") == ".json"
    assert mime_guess_extension("") is None
    assert mime_guess_extension(None) is None
    assert mime_guess_extension(";x=1") is None
