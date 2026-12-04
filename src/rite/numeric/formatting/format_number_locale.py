# =============================================================================
# Docstring
# =============================================================================

r"""
Number Locale Lookup
====================

Find the number conventions of a locale tag.

Examples
--------
>>> from rite.numeric.formatting import format_number_locale
>>> format_number_locale("de-AT").group
'\xa0'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .number_locale import NumberLocale
from .number_locales import NUMBER_LOCALES

# =============================================================================
# Functions
# =============================================================================


def format_number_locale(locale: str | NumberLocale | None) -> NumberLocale:
    """
    Return a locale's number conventions: full tag, language, then ``en``.

    ``de-Latn-CH`` tries ``de-latn-ch``, ``de-ch`` and ``de``; ``_`` is
    read as ``-``. A :class:`NumberLocale` is returned as it is; an
    unknown or empty tag falls back to English.

    Args:
        locale: A locale tag such as ``"nl"``, ``"fr_CA"``, or a
            :class:`NumberLocale`.

    Returns:
        The conventions.

    Example:
        >>> format_number_locale("nl_NL").decimal
        ','
        >>> format_number_locale("xx").decimal
        '.'
    """
    if isinstance(locale, NumberLocale):
        return locale
    tag = (locale or "").strip().replace("_", "-").lower()
    parts = tag.split("-")
    for key in (tag, f"{parts[0]}-{parts[-1]}", parts[0]):
        found = NUMBER_LOCALES.get(key)
        if found is not None:
            return found
    return NUMBER_LOCALES["en"]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_number_locale"]
