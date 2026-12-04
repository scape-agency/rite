# =============================================================================
# Docstring
# =============================================================================

"""
Unique Slug
===========

Make a slug unique among existing ones by numbering it.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable

# =============================================================================
# Functions
# =============================================================================


def unique_slug(
    slug: str,
    existing_slugs: Iterable[str],
    delimiter: str = "-",
    *,
    start: int = 2,
    max_length: int | None = None,
) -> str:
    """
    Return ``slug``, numbered when it is taken.

    A free slug is returned as it is; a taken one gets ``delimiter`` and
    the first free number from ``start`` on (``hello-2``, ``hello-3``, …:
    the second ``hello`` is ``hello-2``). With ``max_length`` the base is
    cut (and its trailing delimiters dropped) so that the numbered slug
    fits.

    Args:
        slug: The slug wanted.
        existing_slugs: The slugs already taken (any iterable).
        delimiter: What joins the slug and its number.
        start: The first number tried.
        max_length: The longest slug, or ``None`` for no limit.

    Returns:
        A slug not in ``existing_slugs``.

    Raises:
        ValueError: When ``max_length`` leaves no room for a number.

    Example:
        >>> unique_slug("hello-world", {"hello-world"})
        'hello-world-2'
        >>> unique_slug("hello-world", {"hello-world", "hello-world-2"})
        'hello-world-3'
        >>> unique_slug("hello", [], max_length=3)
        'hel'
        >>> unique_slug("hello", {"hel"}, max_length=3, start=1)
        'h-1'
    """
    taken = (
        existing_slugs
        if isinstance(existing_slugs, (set, frozenset))
        else set(existing_slugs)
    )
    if max_length is not None:
        slug = slug[:max_length]
    if slug not in taken:
        return slug
    number = start
    while True:
        tail = f"{delimiter}{number}"
        base = slug
        if max_length is not None:
            room = max_length - len(tail)
            if room <= 0:
                raise ValueError(
                    f"max_length {max_length} leaves no room for {tail!r}"
                )
            base = slug[:room]
            if delimiter:
                base = base.rstrip(delimiter) or base
        candidate = f"{base}{tail}"
        if candidate not in taken:
            return candidate
        number += 1


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "unique_slug",
]
