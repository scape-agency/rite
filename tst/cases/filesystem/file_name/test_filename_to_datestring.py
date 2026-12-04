# =============================================================================
# Test: filename_to_datestring
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_to_datestring.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.filesystem.file_name.filename_to_datestring import (
    filename_to_datestring,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_default_format() -> None:
    """The default format is %Y-%m-%d-%H%M%S."""
    assert filename_to_datestring("backup_2024-01-15-120530.tar") == (
        "2024-01-15-120530"
    )


def test_last_match_by_default() -> None:
    """The last match wins unless last=False."""
    name = "db-2020-01-01-000000-host-2024-05-01-101500.gz"
    assert filename_to_datestring(name) == "2024-05-01-101500"
    assert filename_to_datestring(name, last=False) == "2020-01-01-000000"


def test_custom_format_and_missing() -> None:
    """Custom formats work; no match gives None."""
    assert filename_to_datestring("x_2024_01_15.txt", "%Y_%m_%d") == (
        "2024_01_15"
    )
    assert filename_to_datestring("regular_file.txt") is None
    assert filename_to_datestring("", "%Y") is None
