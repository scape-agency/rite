# =============================================================================
# Docstring
# =============================================================================

"""
Format Date Long Module
=======================

Write a date in words for a locale: ``2 October 2026`` (en-GB),
``October 2, 2026`` (en-US), ``2. Oktober 2026`` (de), ``2026年10月2日``
(ja).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime as dt

# =============================================================================
# Constants
# =============================================================================

# Month names in the form a long date uses (genitive where the language
# has one: pl, cs, fi).
_MONTHS: dict[str, str] = {
    "en": (
        "January February March April May June July August September "
        "October November December"
    ),
    "nl": (
        "januari februari maart april mei juni juli augustus "
        "september oktober november december"
    ),
    "de": (
        "Januar Februar März April Mai Juni Juli August September "
        "Oktober November Dezember"
    ),
    "fr": (
        "janvier février mars avril mai juin juillet août septembre "
        "octobre novembre décembre"
    ),
    "es": (
        "enero febrero marzo abril mayo junio julio agosto septiembre "
        "octubre noviembre diciembre"
    ),
    "it": (
        "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre "
        "ottobre novembre dicembre"
    ),
    "pt": (
        "janeiro fevereiro março abril maio junho julho agosto "
        "setembro outubro novembro dezembro"
    ),
    "da": (
        "januar februar marts april maj juni juli august september "
        "oktober november december"
    ),
    "sv": (
        "januari februari mars april maj juni juli augusti september "
        "oktober november december"
    ),
    "nb": (
        "januar februar mars april mai juni juli august september "
        "oktober november desember"
    ),
    "fi": (
        "tammikuuta helmikuuta maaliskuuta huhtikuuta toukokuuta "
        "kesäkuuta heinäkuuta elokuuta syyskuuta lokakuuta marraskuuta "
        "joulukuuta"
    ),
    "pl": (
        "stycznia lutego marca kwietnia maja czerwca lipca sierpnia "
        "września października listopada grudnia"
    ),
    "cs": (
        "ledna února března dubna května června července srpna září "
        "října listopadu prosince"
    ),
}
_MONTHS["no"] = _MONTHS["nb"]
_MONTHS["ja"] = _MONTHS["zh"] = " ".join(f"{i}月" for i in range(1, 13))

# Long date patterns: {d} day, {m} month name, {y} year. Full tags win
# over the language.
_PATTERNS: dict[str, str] = {
    "en": "{d} {m} {y}",
    "en-us": "{m} {d}, {y}",
    "nl": "{d} {m} {y}",
    "de": "{d}. {m} {y}",
    "fr": "{d} {m} {y}",
    "es": "{d} de {m} de {y}",
    "it": "{d} {m} {y}",
    "pt": "{d} de {m} de {y}",
    "da": "{d}. {m} {y}",
    "sv": "{d} {m} {y}",
    "nb": "{d}. {m} {y}",
    "no": "{d}. {m} {y}",
    "fi": "{d}. {m} {y}",
    "pl": "{d} {m} {y}",
    "cs": "{d}. {m} {y}",
    "ja": "{y}年{m}{d}日",
    "zh": "{y}年{m}{d}日",
}

#: The language codes with month names (``en`` is the fallback).
DATE_LONG_LANGUAGES: frozenset[str] = frozenset(_MONTHS)

# =============================================================================
# Functions
# =============================================================================


def format_date_long(
    date: dt.date | None = None,
    locale: str = "en-GB",
) -> str:
    """
    Write ``date`` (default: today) in words for ``locale``.

    The locale is a BCP 47 tag (``-`` or ``_``, any case). The month names
    come from its language (en, nl, de, fr, es, it, pt, da, sv, nb/no,
    fi, pl, cs, ja, zh; anything else is English); the pattern from the
    full tag where one is known (``en-US`` puts the month first), else
    the language. A tag with a script, such as ``zh-Hant-TW``, is also
    tried as language and region. The day has no leading zero.

    Args:
        date: The date (a ``datetime`` gives its date part).
        locale: The locale tag.

    Returns:
        The date in words.

    Examples:
        >>> format_date_long(dt.date(2026, 10, 2))
        '2 October 2026'
        >>> format_date_long(dt.date(2026, 10, 2), "en_US")
        'October 2, 2026'
        >>> format_date_long(dt.date(2026, 3, 1), "es")
        '1 de marzo de 2026'
    """
    day = date or dt.date.today()
    tag = (locale or "").replace("_", "-").lower()
    parts = tag.split("-")
    keys = (tag, f"{parts[0]}-{parts[-1]}", parts[0])
    lang = next((key for key in keys if key in _MONTHS), "en")
    pattern = next(
        (_PATTERNS[key] for key in keys if key in _PATTERNS),
        _PATTERNS[lang],
    )
    month = _MONTHS[lang].split(" ")[day.month - 1]
    return pattern.format(d=day.day, m=month, y=day.year)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DATE_LONG_LANGUAGES",
    "format_date_long",
]
