# =============================================================================
# Test: sanitize_data_image
# =============================================================================

"""
Tests for rite.markup.sanitize.sanitize_data_image.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.sanitize.sanitize_data_image import sanitize_data_image

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "url",
    [
        "data:image/png;base64,iVBO",
        "DATA:IMAGE/JPEG;base64,/9j/",
        "data:image/gif,GIF89a",
        "data:image/webp;base64,UklG",
    ],
)
def test_sanitize_data_image_keeps_raster(url: str) -> None:
    """Allowed raster types pass."""
    assert sanitize_data_image(f" {url} ") == url


@pytest.mark.parametrize(
    "url",
    [
        "data:image/svg+xml;base64,PHN2Zz4=",
        "data:text/html,<script>",
        "https://example.com/a.png",
        "data:image/png",
        "data:image/png;base64,iV\nBO",
        "data:image/png;base64,iV\x00BO",
        "",
        None,
    ],
)
def test_sanitize_data_image_refuses(url: str | None) -> None:
    """SVG, HTML, remote URLs, broken or control-character URLs."""
    assert sanitize_data_image(url) == ""


def test_sanitize_data_image_custom_types() -> None:
    """The allowed types can be replaced."""
    assert sanitize_data_image("data:image/png,x", types={"image/gif"}) == ""
