# =============================================================================
# Test: slugify
# =============================================================================

"""
Tests for rite.text.slug.slugify.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.slug.slugify import LATIN_FOLD, slugify

# =============================================================================
# Test Functions
# =============================================================================


def test_slugify() -> None:
    """Basic behaviour and the original options."""
    assert slugify("Hello World!") == "hello-world"
    assert slugify("Café au Lait", delimiter="_") == "cafe_au_lait"
    assert slugify("Hello World", max_length=8) == "hello-wo"
    assert (
        slugify("Hello & World", custom_replacements={"&": "and"})
        == "hello-and-world"
    )
    assert slugify("Hello World", lowercase=False) == "Hello-World"


def test_slugify_latin_fold() -> None:
    """Letters NFKD cannot split are spelled out."""
    assert slugify("Straße & Œuvre") == "strasse-oeuvre"
    assert slugify("Ærø Łódź Þór") == ("aero-lodz-thor")
    assert slugify("ẞTRASSE", lowercase=False) == "SSTRASSE"
    assert set(LATIN_FOLD) >= {"ß", "æ", "œ", "ø"}


def test_slugify_fold_modes() -> None:
    """nfkd drops accents only; none keeps plain ASCII only."""
    assert slugify("Straße café", fold="nfkd") == "stra-e-cafe"
    assert slugify("Straße café", fold="none") == "stra-e-caf"


def test_slugify_underscore() -> None:
    """Underscores separate words unless kept."""
    assert slugify("snake_case name") == "snake-case-name"
    assert (
        slugify("snake_case name", keep_underscore=True) == "snake_case-name"
    )
    assert slugify("a__b", delimiter="_") == "a_b"


def test_slugify_drop_symbols() -> None:
    """Punctuation is left out instead of separating."""
    assert slugify("Don't stop") == "don-t-stop"
    assert slugify("Don't stop", drop_symbols=True) == "dont-stop"
    assert slugify("a - b\tc", drop_symbols=True) == "a-b-c"
    assert slugify("C++ & C#", drop_symbols=True) == "c-c"


def test_slugify_max_length() -> None:
    """Zero gives an empty slug; a cut never ends with the delimiter."""
    assert slugify("Hello World", max_length=0) == ""
    assert slugify("Hello World", max_length=6) == "hello"
    assert slugify("ab cd", max_length=3, delimiter="--") == "ab"
    with pytest.raises(ValueError):
        slugify("x", max_length=-1)


def test_slugify_fallback() -> None:
    """The fallback is used when nothing is left."""
    assert slugify("!!!") == ""
    assert slugify("!!!", fallback="item") == "item"
    assert slugify("中文", fallback=lambda text: f"t{len(text)}") == "t2"
    assert slugify("ok", fallback="item") == "ok"
    assert slugify("Hello", max_length=0, fallback="x") == "x"


def test_slugify_edges() -> None:
    """None, numbers, compatibility forms, an empty delimiter."""
    assert slugify(None) == ""
    assert slugify(2026) == "2026"
    assert slugify("ﬁve ①") == "five-1"
    assert slugify("a b c", delimiter="") == "abc"
    assert slugify("--a--b--") == "a-b"
    assert slugify("  ") == ""
