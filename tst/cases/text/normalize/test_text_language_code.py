# =============================================================================
# Test: text_language_code
# =============================================================================

"""
Tests for rite.text.normalize.text_language_code.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.normalize.text_language_code import text_language_code

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("tag", "expected"),
    [
        ("nl", "nl"),
        ("nl-BE", "nl"),
        ("nl_be", "nl"),
        (" NL ", "nl"),
        ("en_GB.UTF-8", "en"),
        ("de_DE@euro", "de"),
        ("zh-Hant-TW", "zh"),
        ("fil", "fil"),
        ("C", ""),
        ("POSIX", ""),
        ("C.UTF-8", ""),
        ("../etc", ""),
        ("<b>", ""),
        ("12", ""),
        ("abcdefghi", ""),
        ("nı", ""),
        ("", ""),
        (None, ""),
        (b"nl", ""),
    ],
)
def test_text_language_code(tag: object, expected: str) -> None:
    """The language part, lower-cased, or "" for anything else."""
    assert text_language_code(tag) == expected
