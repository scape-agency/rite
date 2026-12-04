# =============================================================================
# Docstring
# =============================================================================

"""
HTML Sanitization
=================

Keep only allowlisted tags and attributes of HTML from outside, with the
standard library's HTML parser (no regular expressions on markup).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Collection, Mapping
from html import escape
from html.parser import HTMLParser
from typing import Any

# Import | Local Modules
from .sanitize_data_image import sanitize_data_image
from .sanitize_url import SAFE_URL_SCHEMES, sanitize_url

# =============================================================================
# Constants
# =============================================================================

#: The tags kept by default.
ALLOWED_TAGS: frozenset[str] = frozenset(
    {
        "p",
        "br",
        "hr",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "strong",
        "em",
        "b",
        "i",
        "code",
        "pre",
        "blockquote",
        "ul",
        "ol",
        "li",
        "a",
        "table",
        "thead",
        "tbody",
        "tr",
        "th",
        "td",
    }
)

#: The attributes each tag keeps; ``"*"`` holds for every tag.
ALLOWED_ATTRIBUTES: Mapping[str, frozenset[str]] = {"a": frozenset({"href"})}

#: Tags whose content is dropped along with the tag.
DROPPED_TAGS: frozenset[str] = frozenset(
    {
        "script",
        "style",
        "iframe",
        "frame",
        "frameset",
        "object",
        "embed",
        "applet",
        "template",
        "noscript",
        "noembed",
        "noframes",
        "xmp",
        "svg",
        "math",
    }
)

#: Tags without an end tag.
VOID_TAGS: frozenset[str] = frozenset(
    {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "source",
        "track",
        "wbr",
    }
)

#: Attributes holding a URL: kept only when ``sanitize_url`` keeps it.
URL_ATTRIBUTES: frozenset[str] = frozenset(
    {
        "action",
        "background",
        "cite",
        "data",
        "formaction",
        "href",
        "longdesc",
        "manifest",
        "ping",
        "poster",
        "src",
        "xlink:href",
    }
)

#: Attributes never kept, whatever the allowlist says (CSS can load URLs).
NEVER_ATTRIBUTES: frozenset[str] = frozenset({"srcset", "style"})

#: The ``rel`` every kept link gets.
LINK_REL: str = "nofollow noopener noreferrer"

#: What an image becomes: ``[image: alt]`` or only its alt text.
IMAGE_MODES: frozenset[str] = frozenset({"label", "alt"})

# =============================================================================
# Classes
# =============================================================================


class _Sanitiser(HTMLParser):
    """Collect the allowed parts of the HTML a parser reads."""

    def __init__(
        self,
        *,
        tags: Collection[str],
        attributes: Mapping[str, Collection[str]],
        schemes: Collection[str],
        allow_relative: bool,
        images: str,
        data_images: bool,
        link_target: str | None,
    ) -> None:
        """
        Set the allowlists.

        Args:
            tags: The tags that stay.
            attributes: The attributes that stay, per tag.
            schemes: The URL schemes a link may have.
            allow_relative: Whether a link may be relative.
            images: What an image becomes (``IMAGE_MODES``).
            data_images: Keep an image whose ``src`` is a raster
                ``data:`` URL.
            link_target: The ``target`` set on every kept link.
        """
        super().__init__(convert_charrefs=True)
        self.tags = frozenset(t.lower() for t in tags)
        self.attributes = {
            tag.lower(): frozenset(a.lower() for a in names)
            for tag, names in attributes.items()
        }
        self.schemes = schemes
        self.allow_relative = allow_relative
        self.images = images
        self.data_images = data_images
        self.link_target = link_target
        self.out: list[str] = []
        # Open tags: (name, whether a tag was written for it).
        self.stack: list[tuple[str, bool]] = []
        self.dropping: str | None = None
        self.drop_depth = 0

    def _url(self, value: str | None) -> str:
        """
        Return a URL attribute's value when it is safe, else ``""``.

        Args:
            value: The attribute value.

        Returns:
            The URL, or ``""``.
        """
        return sanitize_url(
            value,
            self.schemes,
            allow_relative=self.allow_relative,
        )

    def _kept(self, tag: str, attrs: list[tuple[str, str | None]]) -> str:
        """
        Return the attributes of an allowed tag, ready to write.

        Args:
            tag: The tag name.
            attrs: The attributes the parser read.

        Returns:
            The attributes, each with a leading space.
        """
        allowed = self.attributes.get("*", frozenset()) | self.attributes.get(
            tag, frozenset()
        )
        written = []
        seen = set()
        for name, value in attrs:
            if (
                name not in allowed
                or name in seen
                or name.startswith("on")
                or name in NEVER_ATTRIBUTES
                or (tag == "a" and name in ("href", "rel"))
                or (
                    tag == "a"
                    and name == "target"
                    and self.link_target is not None
                )
            ):
                continue
            if name in URL_ATTRIBUTES:
                value = self._url(value)
                if not value:
                    continue
            seen.add(name)
            written.append(f' {name}="{escape(value or "", quote=True)}"')
        return "".join(written)

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        """
        Write an allowed start tag; drop or unwrap the others.

        Args:
            tag: The tag name (lower case).
            attrs: The attributes.
        """
        if self.dropping is not None:
            if tag == self.dropping:
                self.drop_depth += 1
            return
        if tag in DROPPED_TAGS:
            if tag not in VOID_TAGS:
                self.dropping, self.drop_depth = tag, 1
            return
        if tag == "img":
            self._image(dict(attrs))
            return
        if tag not in self.tags:
            return
        if tag in VOID_TAGS:
            self.out.append(f"<{tag}{self._kept(tag, attrs)}>")
            return
        if tag == "a":
            href = self._url(dict(attrs).get("href"))
            if not href:
                self.stack.append((tag, False))
                return
            target = (
                f' target="{escape(self.link_target, quote=True)}"'
                if self.link_target is not None
                else ""
            )
            self.out.append(
                f'<a href="{escape(href, quote=True)}"'
                f'{self._kept(tag, attrs)}{target} rel="{LINK_REL}">'
            )
        else:
            self.out.append(f"<{tag}{self._kept(tag, attrs)}>")
        self.stack.append((tag, True))

    def handle_startendtag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        """
        Treat ``<tag/>`` as a start tag directly followed by its end tag.

        Args:
            tag: The tag name (lower case).
            attrs: The attributes.
        """
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def _image(self, attrs: Mapping[str, str | None]) -> None:
        """
        Write an image: kept when it is an allowed ``data:`` image, else
        its alt text (``images="alt"``) or a label.

        Args:
            attrs: The image's attributes.
        """
        alt = attrs.get("alt") or ""
        src = sanitize_data_image(attrs.get("src")) if self.data_images else ""
        if src:
            self.out.append(
                f'<img src="{escape(src, quote=True)}"'
                f' alt="{escape(alt, quote=True)}">'
            )
        elif self.images == "alt":
            self.out.append(escape(alt))
        else:
            self.out.append(escape(f"[image: {alt}]" if alt else "[image]"))

    def handle_endtag(self, tag: str) -> None:
        """
        Close the nearest open tag of that name, and any inside it.

        Args:
            tag: The tag name (lower case).
        """
        if self.dropping is not None:
            if tag == self.dropping:
                self.drop_depth -= 1
                if self.drop_depth == 0:
                    self.dropping = None
            return
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                self._close_to(index)
                return

    def _close_to(self, index: int) -> None:
        """
        Close every open tag from the top down to ``stack[index]``.

        Args:
            index: The stack position to close down to.
        """
        while len(self.stack) > index:
            name, written = self.stack.pop()
            if written:
                self.out.append(f"</{name}>")

    def handle_data(self, data: str) -> None:
        """
        Write text, escaped (dropped inside a dropped tag).

        Args:
            data: The text.
        """
        if self.dropping is None:
            self.out.append(escape(data, quote=False))

    def finish(self) -> str:
        """
        Close what is open and return the result.

        Returns:
            The sanitised HTML.
        """
        self.close()
        self._close_to(0)
        return "".join(self.out)


# =============================================================================
# Functions
# =============================================================================


def sanitize_html(
    html: Any,
    tags: Collection[str] | None = None,
    *,
    attributes: Mapping[str, Collection[str]] | None = None,
    schemes: Collection[str] = SAFE_URL_SCHEMES,
    allow_relative: bool = False,
    images: str = "label",
    data_images: bool = False,
    link_target: str | None = None,
) -> str:
    """
    Keep only allowlisted tags and attributes of HTML from outside.

    The HTML is parsed with ``html.parser``, never matched with regular
    expressions. Script-like tags (``DROPPED_TAGS``) are dropped with
    their content (an unclosed one drops the rest), images become a label
    with their alt text, other tags are unwrapped (their text stays,
    escaped), comments and declarations go, and so does every attribute
    but the allowed ones. Event handlers (``on*``), ``style`` and
    ``srcset`` are never kept; URL attributes are kept only when
    ``sanitize_url`` keeps them. A link without a safe ``href`` is
    unwrapped; one with it gets ``rel="nofollow noopener noreferrer"``.
    Every tag left open is closed at the end.

    Args:
        html: HTML from outside (``None`` gives ``""``).
        tags: The tags that stay (default ``ALLOWED_TAGS``).
        attributes: The attributes that stay, per tag (``"*"`` for all;
            default ``ALLOWED_ATTRIBUTES``: only a link's ``href``).
        schemes: The URL schemes a link may have.
        allow_relative: Whether a link may be relative.
        images: ``"label"`` (``[image: alt]``) or ``"alt"`` (the alt text
            only).
        data_images: Keep ``<img src alt>`` when ``src`` is a raster
            ``data:`` URL (``sanitize_data_image``).
        link_target: Set ``target`` on every kept link (``"_blank"``).

    Returns:
        The sanitised HTML.

    Raises:
        ValueError: When ``images`` is not one of ``IMAGE_MODES``.

    Examples:
        >>> sanitize_html("<p onclick='x()'>Safe</p><script>Bad</script>")
        '<p>Safe</p>'
        >>> sanitize_html('<a href="javascript:alert(1)">x</a>')
        'x'
        >>> sanitize_html("<div>Text</div>", ["div"])
        '<div>Text</div>'
    """
    if images not in IMAGE_MODES:
        raise ValueError(
            f"images must be one of {sorted(IMAGE_MODES)}, not {images!r}"
        )
    sanitiser = _Sanitiser(
        tags=ALLOWED_TAGS if tags is None else tags,
        attributes=ALLOWED_ATTRIBUTES if attributes is None else attributes,
        schemes=schemes,
        allow_relative=allow_relative,
        images=images,
        data_images=data_images,
        link_target=link_target,
    )
    sanitiser.feed("" if html is None else str(html))
    return sanitiser.finish()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "ALLOWED_ATTRIBUTES",
    "ALLOWED_TAGS",
    "DROPPED_TAGS",
    "IMAGE_MODES",
    "LINK_REL",
    "NEVER_ATTRIBUTES",
    "URL_ATTRIBUTES",
    "VOID_TAGS",
    "sanitize_html",
]
