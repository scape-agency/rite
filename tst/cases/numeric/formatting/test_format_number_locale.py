# =============================================================================
# Test: format_number_locale
# =============================================================================

"""
Tests for rite.numeric.formatting.format_number_locale and the table.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.formatting.format_number_locale import format_number_locale
from rite.numeric.formatting.number_locale import NumberLocale
from rite.numeric.formatting.number_locales import NUMBER_LOCALES

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "tag, key",
    [
        ("nl", "nl"),
        ("nl_NL", "nl"),
        ("NL-be", "nl"),
        ("de-Latn-CH", "de-ch"),
        ("fr_CA", "fr-ca"),
        (" pt-PT ", "pt-pt"),
        ("pt-BR", "pt"),
        ("xx", "en"),
        ("", "en"),
        (None, "en"),
    ],
)
def test_format_number_locale(tag: str | None, key: str) -> None:
    """Full tag, language-region, language, then English."""
    assert format_number_locale(tag) is NUMBER_LOCALES[key]


def test_format_number_locale_passes_objects() -> None:
    """A NumberLocale comes back unchanged."""
    loc = NumberLocale()
    assert format_number_locale(loc) is loc


def test_number_locales_read_only() -> None:
    """The table cannot be changed by callers."""
    with pytest.raises(TypeError):
        NUMBER_LOCALES["xx"] = NumberLocale()  # type: ignore[index]


def test_number_locale_frozen() -> None:
    """NumberLocale is immutable and has sensible defaults."""
    loc = NumberLocale()
    assert (loc.decimal, loc.group, loc.min_group) == (".", ",", 1)
    with pytest.raises(AttributeError):
        loc.decimal = ","  # type: ignore[misc]
