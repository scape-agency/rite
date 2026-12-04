# =============================================================================
# Test: filename_truncate
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_truncate.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.file_name.filename_truncate import filename_truncate

# =============================================================================
# Test Functions
# =============================================================================


def test_short_names_unchanged() -> None:
    """Names within the limit are unchanged."""
    assert filename_truncate("a.txt", 5) == "a.txt"


def test_keeps_extension() -> None:
    """The stem is shortened, the extension kept."""
    assert filename_truncate("very_long_filename.txt", 15) == (
        "very_long_f.txt"
    )
    assert filename_truncate("dir/very_long.txt", 12) == "dir/very.txt"


def test_without_extension_preservation() -> None:
    """preserve_extension=False cuts the whole name."""
    assert filename_truncate(
        "very_long_filename.txt", 15, preserve_extension=False
    ) == ("very_long_filen")


def test_extension_too_long() -> None:
    """When the extension does not fit, the whole name is cut."""
    assert filename_truncate("a.verylongextension", 5) == "a.ver"
    assert filename_truncate("folder/abc.txt", 9) == "folder/ab"


def test_negative_raises() -> None:
    """A negative limit raises."""
    with pytest.raises(ValueError, match="negative"):
        filename_truncate("a", -1)
