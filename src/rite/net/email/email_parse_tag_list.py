# =============================================================================
# Docstring
# =============================================================================

"""
Email Parse Tag List
====================

Read a DKIM or DMARC ``tag=value;`` list into a dict.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def email_parse_tag_list(
    value: Any,
    *,
    remove_whitespace: bool = False,
) -> dict[str, str]:
    """
    Return the tags of a DKIM or DMARC record as ``{name: value}``.

    The record is a ``tag=value`` list separated by ``;`` (RFC 6376
    section 3.2, RFC 7489 section 6.4), as published in DNS TXT
    records (``v=DKIM1; k=rsa; p=MIGf…``, ``v=DMARC1; p=reject``).
    Names are stripped and lower-cased, values stripped; a part
    without ``=`` or with an empty name is skipped, and when a name
    repeats the first value wins.

    Args:
        value: The record text (non-text gives ``{}``).
        remove_whitespace: Also remove white space inside values, as
            DKIM requires for base64 values (``p=``, ``b=``, ``bh=``)
            folded over several lines or strings.

    Returns:
        The tags.

    Examples:
        >>> email_parse_tag_list("v=DMARC1; p=reject; rua=mailto:a@b.example")
        {'v': 'DMARC1', 'p': 'reject', 'rua': 'mailto:a@b.example'}
        >>> email_parse_tag_list("k=rsa; p=MIGf MA0G", remove_whitespace=True)
        {'k': 'rsa', 'p': 'MIGfMA0G'}
    """
    if not isinstance(value, str):
        return {}
    tags: dict[str, str] = {}
    for part in value.split(";"):
        name, sep, text = part.partition("=")
        name = name.strip().lower()
        if not sep or not name:
            continue
        text = "".join(text.split()) if remove_whitespace else text.strip()
        tags.setdefault(name, text)
    return tags


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["email_parse_tag_list"]
