# =============================================================================
# Test: sanitize_strip_nul
# =============================================================================

"""
Tests for rite.text.sanitize.sanitize_strip_nul.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.text.sanitize.sanitize_strip_nul import NUL, strip_nul

# =============================================================================
# Test Functions
# =============================================================================


def test_strip_nul_string() -> None:
    """NULs leave a string; other characters stay."""
    assert NUL == "\x00"
    assert strip_nul("a\x00b\x00") == "ab"
    assert strip_nul("\x01kept\n") == "\x01kept\n"
    assert strip_nul("") == ""


def test_strip_nul_nested_structures() -> None:
    """Dict keys and values, lists and tuples are cleaned recursively."""
    value = {"a\x00": ["b\x00c", 1, ("d\x00", None)], "n": {"x": "\x00"}}
    assert strip_nul(value) == {"a": ["bc", 1, ("d", None)], "n": {"x": ""}}


def test_strip_nul_shape_kept() -> None:
    """Lists stay lists and tuples stay tuples."""
    assert isinstance(strip_nul(["a"]), list)
    assert isinstance(strip_nul(("a",)), tuple)


def test_strip_nul_other_values_untouched() -> None:
    """Numbers, None, booleans and bytes come back as they are."""
    data = b"a\x00b"
    for value in (None, 1, 2.5, True, data):
        assert strip_nul(value) is value
