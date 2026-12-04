# =============================================================================
# Test: mime_guess_type
# =============================================================================

"""
Tests for rite.net.mime.mime_guess_type.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.net.mime.mime_guess_type import mime_guess_type

# =============================================================================
# Test Functions
# =============================================================================


def test_mime_guess_type_known_and_unknown() -> None:
    """Guess type for known extensions and return None for unknown."""
    assert mime_guess_type("file.json") == "application/json"
    assert mime_guess_type("image.png") in {"image/png", "image/x-png"}
    # Use an unlikely extension so mimetypes has no mapping
    assert mime_guess_type("file.unknownext") is None


def test_mime_guess_type_default_path_and_strict() -> None:
    """default replaces None; paths and URLs work; strict is passed on."""
    # Import | Standard Library
    from pathlib import Path
    from unittest.mock import patch

    assert mime_guess_type("x.unknownext", "application/octet-stream") == (
        "application/octet-stream"
    )
    assert mime_guess_type("file.json", "application/octet-stream") == (
        "application/json"
    )
    assert mime_guess_type(Path("dir/file.json")) == "application/json"
    assert (
        mime_guess_type("https://example.org/a.json?x=1") == "application/json"
    )
    with patch(
        "rite.net.mime.mime_guess_type.mimetypes.guess_type",
        return_value=(None, None),
    ) as mocked:
        assert mime_guess_type("a.rtf", strict=False) is None
    mocked.assert_called_once_with("a.rtf", strict=False)
