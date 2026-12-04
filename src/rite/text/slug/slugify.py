# =============================================================================
# Docstring
# =============================================================================

"""
Slugify Function
================

Generate URL-friendly slugs from text.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
from typing import Any, Literal
import unicodedata

# =============================================================================
# Constants
# =============================================================================

#: Latin letters NFKD does not split into a base letter and a mark.
LATIN_FOLD: dict[str, str] = {
    "ß": "ss",
    "ẞ": "SS",
    "æ": "ae",
    "Æ": "AE",
    "œ": "oe",
    "Œ": "OE",
    "ø": "o",
    "Ø": "O",
    "đ": "d",
    "Đ": "D",
    "ð": "d",
    "Ð": "D",
    "ł": "l",
    "Ł": "L",
    "þ": "th",
    "Þ": "TH",
    "ı": "i",
}

# =============================================================================
# Functions
# =============================================================================


def slugify(
    text: Any,
    delimiter: str = "-",
    max_length: int | None = None,
    lowercase: bool = True,
    custom_replacements: dict[str, str] | None = None,
    *,
    fallback: str | Callable[[str], str] | None = None,
    keep_underscore: bool = False,
    fold: Literal["latin", "nfkd", "none"] = "latin",
    drop_symbols: bool = False,
) -> str:
    """
    Generate a URL-friendly ASCII slug from text.

    Letters lose their accents (``fold="latin"`` also spells out ``ß``,
    ``æ``, ``œ``, ``ø``, ``ł`` and the like; ``"nfkd"`` only drops
    accents; ``"none"`` keeps plain ASCII only). Every run of other
    characters becomes one ``delimiter``; with ``drop_symbols`` symbols
    and punctuation are left out instead (``"don't"`` → ``"dont"``, the
    way Django does it) and only white space and hyphens separate words.
    The slug is cut at ``max_length`` (``0`` gives ``""``) and never
    starts or ends with ``delimiter``. When nothing is left, ``fallback``
    (a string, or a function of the original text) is returned.

    Args:
        text: The text to convert (``None`` gives ``""``).
        delimiter: What separates words (``"-"``).
        max_length: The longest slug, or ``None`` for no limit.
        lowercase: Lower-case the slug.
        custom_replacements: Replacements applied to the text first.
        fallback: The slug when the text gives none.
        keep_underscore: Keep ``_`` as a word character.
        fold: How non-ASCII letters are turned into ASCII.
        drop_symbols: Leave punctuation out instead of separating at it.

    Returns:
        The slug.

    Raises:
        ValueError: When ``max_length`` is negative.

    Example:
        >>> slugify("Hello World!")
        'hello-world'
        >>> slugify("Café au Lait", delimiter="_")
        'cafe_au_lait'
        >>> slugify("Straße & Œuvre")
        'strasse-oeuvre'
        >>> slugify("Don't stop", drop_symbols=True)
        'dont-stop'
        >>> slugify("Hello World", max_length=8)
        'hello-wo'
        >>> slugify("Hello & World", custom_replacements={"&": "and"})
        'hello-and-world'
        >>> slugify("!!!", fallback="item")
        'item'
    """
    if max_length is not None and max_length < 0:
        raise ValueError(f"max_length must not be negative: {max_length}")
    original = "" if text is None else str(text)
    value = original
    if custom_replacements:
        for key, replacement in custom_replacements.items():
            value = value.replace(key, replacement)
    if lowercase:
        value = value.lower()
    if fold != "none":
        value = unicodedata.normalize("NFKD", value)
    out: list[str] = []
    pending = False
    for char in value:
        if fold != "none" and unicodedata.combining(char):
            continue
        for part in LATIN_FOLD.get(char, char) if fold == "latin" else char:
            if part.isascii() and (
                part.isalnum() or (keep_underscore and part == "_")
            ):
                if pending and out:
                    out.append(delimiter)
                pending = False
                out.append(part)
            elif drop_symbols and not (
                part == "-" or (part.isascii() and part.isspace())
            ):
                continue
            else:
                pending = True
    slug = "".join(out)
    if max_length is not None:
        slug = slug[:max_length]
    if delimiter:
        slug = slug.strip(delimiter)
    if slug or fallback is None:
        return slug
    return fallback if isinstance(fallback, str) else fallback(original)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "LATIN_FOLD",
    "slugify",
]
