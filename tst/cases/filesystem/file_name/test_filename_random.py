# =============================================================================
# Test: filename_random
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_random.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.file_name.filename_random import filename_random

# =============================================================================
# Test Functions
# =============================================================================


HEX = r"[0-9a-f]{32}"


@pytest.mark.parametrize(
    ("filename", "folder", "pattern"),
    [
        ("photo.JPG", "", HEX + r"\.jpg"),
        ("archive.tar.gz", "", HEX + r"\.gz"),
        ("Report.PDF", "uploads", "uploads/" + HEX + r"\.pdf"),
        ("a.png", "media/2026/", "media/2026/" + HEX + r"\.png"),
        ("README", "", HEX),
        (".bashrc", "", HEX),
        ("trailing.", "", HEX),
        ("x.p hp", "", HEX),
        ("x.ph/p", "", HEX),
        ("dir.d/file", "", HEX),
        ("c:\\dir.d\\file.TXT", "", HEX + r"\.txt"),
        ("x." + "a" * 17, "", HEX),
        ("x.caf\u00e9", "", HEX),
        ("x.\u0661", "", HEX),
        (None, "", HEX),
        ("", "f", "f/" + HEX),
    ],
)
def test_filename_random(filename: object, folder: str, pattern: str) -> None:
    """A random hex name, a clean extension, the folder in front."""
    assert re.fullmatch(pattern, filename_random(filename, folder))


def test_filename_random_is_random() -> None:
    """Two calls give different names."""
    assert filename_random("a.txt") != filename_random("a.txt")
