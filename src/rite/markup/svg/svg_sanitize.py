# =============================================================================
# Docstring
# =============================================================================

"""
SVG Sanitization
================

Make an SVG from outside safe to inline in HTML or to rasterise: an
allowlist of SVG elements and attributes, no scripts, handlers, foreign
content or external references, and ``<style>`` rules folded into
``style`` attributes. Standard library only (``xml.etree``).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from html import escape
import re
import xml.etree.ElementTree as ET  # nosec B405  # DTDs refused

# =============================================================================
# Constants
# =============================================================================

#: The SVG namespace.
SVG_NS: str = "http://www.w3.org/2000/svg"

#: The XLink namespace.
XLINK_NS: str = "http://www.w3.org/1999/xlink"

_XML_NS = "http://www.w3.org/XML/1998/namespace"

_DECL = re.compile(r"<!\s*(doctype|entity|element|attlist|notation)", re.I)

_PRESENTATION_NAMES = """
    alignment-baseline baseline-shift clip clip-path clip-rule color
    color-interpolation color-interpolation-filters color-rendering
    direction display dominant-baseline enable-background fill
    fill-opacity fill-rule filter flood-color flood-opacity font
    font-family font-size font-size-adjust font-stretch font-style
    font-variant font-weight glyph-orientation-horizontal
    glyph-orientation-vertical image-rendering isolation kerning
    letter-spacing lighting-color marker marker-end marker-mid
    marker-start mask mask-type mix-blend-mode opacity overflow
    paint-order pointer-events shape-rendering stop-color stop-opacity
    stroke stroke-dasharray stroke-dashoffset stroke-linecap
    stroke-linejoin stroke-miterlimit stroke-opacity stroke-width
    text-anchor text-decoration text-rendering transform
    transform-origin transform-box unicode-bidi vector-effect visibility
    word-spacing writing-mode
    """
_PRESENTATION: frozenset[str] = frozenset(_PRESENTATION_NAMES.split())

_COMMENT = re.compile(r"/\*.*?(\*/|$)", re.DOTALL)

_FE = (
    "feblend fecolormatrix fecomponenttransfer fecomposite "
    "feconvolvematrix fediffuselighting fedisplacementmap fedistantlight "
    "fedropshadow feflood fefunca fefuncb fefuncg fefuncr fegaussianblur "
    "feimage femerge femergenode femorphology feoffset fepointlight "
    "fespecularlighting fespotlight fetile feturbulence"
)

_ELEMENTS: frozenset[str] = frozenset(
    (
        "svg g defs symbol use switch a path rect circle ellipse line "
        "polyline polygon text tspan textpath title desc lineargradient "
        "radialgradient stop pattern clippath mask marker filter image "
        "metadata " + _FE
    ).split()
)

_TEXT_ONLY: frozenset[str] = frozenset({"title", "desc"})

_ATTRIBUTE_NAMES = """
    id class style lang tabindex role aria-label aria-labelledby
    aria-describedby aria-hidden focusable version baseprofile viewbox
    preserveaspectratio zoomandpan x y x1 y1 x2 y2 cx cy r rx ry fx fy fr
    width height d points pathlength gradientunits gradienttransform
    spreadmethod offset patternunits patterncontentunits patterntransform
    clippathunits maskunits maskcontentunits markerunits markerwidth
    markerheight refx refy orient filterunits primitiveunits in in2
    result stddeviation dx dy rotate lengthadjust textlength startoffset
    method spacing side mode operator k1 k2 k3 k4 values type tablevalues
    slope intercept amplitude exponent kernelmatrix kernelunitlength
    order divisor bias targetx targety edgemode preservealpha
    surfacescale diffuseconstant specularconstant specularexponent
    azimuth elevation z pointsatx pointsaty pointsatz limitingconeangle
    scale xchannelselector ychannelselector radius basefrequency
    numoctaves seed stitchtiles requiredfeatures requiredextensions
    systemlanguage href
    """
_ATTRIBUTES: frozenset[str] = _PRESENTATION | frozenset(
    _ATTRIBUTE_NAMES.split()
)

_XLINK_ATTRIBUTES: frozenset[str] = frozenset({"href", "title"})

_XML_ATTRIBUTES: frozenset[str] = frozenset({"space", "lang"})

_RASTER = (
    "data:image/png",
    "data:image/jpeg",
    "data:image/jpg",
    "data:image/gif",
    "data:image/webp",
)

_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE | re.DOTALL)

_BAD_CSS = (
    "image-set(",
    "image(",
    "cross-fade(",
    "element(",
    "@import",
    "javascript:",
    "expression(",
)

_RULE = re.compile(r"([^{}]*)\{([^{}]*)\}")

_SIMPLE = re.compile(r"([A-Za-z][\w-]*)?(?:([.#])([A-Za-z_][\w-]*))?")

# =============================================================================
# Functions
# =============================================================================


def _split(name: str) -> tuple[str, str]:
    """Namespace and local name of an ElementTree tag or attribute name."""
    if name.startswith("{"):
        namespace, _, local = name[1:].partition("}")
        return namespace, local
    return "", name


def _squash(value: str) -> str:
    """
    Lower-case and drop white space and control characters, as browsers
    do in URL schemes.
    """
    return "".join(c for c in value if c > " ").lower()


def _fragment(value: str) -> bool:
    """Whether a reference points to a local ``#fragment``."""
    return _squash(value).startswith("#")


def _raster(value: str) -> bool:
    """
    Whether an image reference is a local fragment or a ``data:`` URI
    holding a PNG, JPEG, GIF or WebP.
    """
    squashed = _squash(value)
    return _fragment(value) or any(
        squashed.startswith(p) and squashed[len(p) : len(p) + 1] in (";", ",")
        for p in _RASTER
    )


def _safe_value(value: str) -> bool:
    """
    Whether a CSS value (style declaration or presentation attribute) can
    neither load nor run anything.
    """
    squashed = _squash(_COMMENT.sub("", value))
    if (
        "\\" in value
        or any(bad in squashed for bad in _BAD_CSS)
        or "<" in squashed
        or ">" in squashed
    ):
        return False
    if "url(" in squashed:
        found = _URL.findall(value)
        return all(_fragment(target) for _, target in found) and (
            squashed.count("url(") == len(found)
        )
    return True


def _declarations(css: str) -> list[tuple[str, str]]:
    """The safe ``property: value`` pairs of a declaration block, in order."""
    out = []
    for part in _COMMENT.sub("", css).split(";"):
        prop, sep, value = part.partition(":")
        prop, value = prop.strip().lower(), value.strip()
        if sep and prop in _PRESENTATION and value and _safe_value(value):
            out.append((prop, value))
    return out


def _rules(
    css: str,
) -> list[
    tuple[
        tuple[int, int, int], int, tuple[str, str, str], list[tuple[str, str]]
    ]
]:
    """
    Simple rules of a stylesheet as (specificity, order, (tag, kind,
    name), declarations).
    """
    out = []
    for order, match in enumerate(_RULE.finditer(_COMMENT.sub("", css))):
        # After a statement such as ``@import …;``.
        selectors = match.group(1).rsplit(";", 1)[-1]
        decls = _declarations(match.group(2))
        if not decls or "@" in selectors or "\\" in selectors:
            continue
        for selector in selectors.split(","):
            simple = _SIMPLE.fullmatch(selector.strip())
            if simple is None or not (simple.group(1) or simple.group(2)):
                continue
            tag = (simple.group(1) or "").lower()
            kind, name = simple.group(2) or "", simple.group(3) or ""
            spec = (int(kind == "#"), int(kind == "."), int(bool(tag)))
            out.append((spec, order, (tag, kind, name), decls))
    return out


def _matches(element: ET.Element, tag: str, kind: str, name: str) -> bool:
    """
    Whether ``element`` matches a simple selector: an optional element
    name, then an optional ``#id`` or ``.class``.
    """
    if tag and _split(element.tag)[1].lower() != tag:
        return False
    if kind == "#":
        return element.get("id") == name
    if kind == ".":
        return name in element.get("class", "").split()
    return True


def _clean_attributes(element: ET.Element) -> None:
    """Drop every attribute of ``element`` that is not allowed or not safe."""
    tag = _split(element.tag)[1].lower()
    for key, value in list(element.attrib.items()):
        namespace, local = _split(key)
        name = local.lower()
        allowed = (
            (namespace == "" and name in _ATTRIBUTES)
            or (namespace == XLINK_NS and name in _XLINK_ATTRIBUTES)
            or (namespace == _XML_NS and name in _XML_ATTRIBUTES)
        )
        if not allowed:
            del element.attrib[key]
        elif name == "href":
            if tag == "a":
                ok = _squash(value).startswith(
                    ("#", "http:", "https:", "mailto:")
                )
            elif tag in ("image", "feimage"):
                ok = _raster(value)
            else:
                ok = _fragment(value)
            if not ok:
                del element.attrib[key]
        elif name == "style":
            decls = _declarations(value)
            if not decls:
                del element.attrib[key]
            elif len(decls) != len(
                [p for p in _COMMENT.sub("", value).split(";") if p.strip()]
            ):
                element.set(key, ";".join(f"{p}:{v}" for p, v in decls))
        elif (name in _PRESENTATION or "url(" in _squash(value)) and (
            not _safe_value(value)
        ):
            del element.attrib[key]


def _clean(element: ET.Element, sheets: list[str]) -> None:
    """
    Sanitise ``element``'s children (recursively) and attributes; collect
    ``<style>`` text in ``sheets``.
    """
    # The parser drops comments and processing instructions, so every
    # child is an element.
    for child in list(element):
        namespace, local = _split(child.tag)
        name = local.lower()
        if namespace not in ("", SVG_NS):
            element.remove(child)
            continue
        if name == "style":
            sheets.append("".join(child.itertext()))
            element.remove(child)
            continue
        href = child.get("href", child.get(f"{{{XLINK_NS}}}href"))
        if (
            name not in _ELEMENTS
            or (name == "use" and not (href is not None and _fragment(href)))
            or (
                name in ("image", "feimage")
                and href is not None
                and not _raster(href)
            )
        ):
            element.remove(child)
            continue
        if name in _TEXT_ONLY or name == "metadata":
            text = "".join(child.itertext()) if name in _TEXT_ONLY else None
            child.clear()
            child.text = text
            child.tag = f"{{{SVG_NS}}}{local}"
            continue
        _clean(child, sheets)
    if not element.tag.startswith("{"):
        element.tag = f"{{{SVG_NS}}}{element.tag}"
    _clean_attributes(element)


def _qname(name: str) -> str:
    """An attribute name with its conventional prefix (``xlink:href``)."""
    namespace, local = _split(name)
    return {XLINK_NS: f"xlink:{local}", _XML_NS: f"xml:{local}"}.get(
        namespace, local
    )


def _inline(element: ET.Element) -> str:
    """
    Serialise a sanitised tree for inline HTML: local names, no namespace
    declarations and ``<tag/>`` for empty elements.
    """
    attrs = "".join(
        f' {_qname(k)}="{escape(v, quote=True)}"'
        for k, v in element.attrib.items()
    )
    tag = _split(element.tag)[1]
    inner = escape(element.text or "", quote=False) + "".join(
        _inline(child) + escape(child.tail or "", quote=False)
        for child in element
    )
    return f"<{tag}{attrs}>{inner}</{tag}>" if inner else f"<{tag}{attrs}/>"


def _fold_rules(root: ET.Element, sheets: list[str]) -> None:
    """
    Fold the safe simple rules of ``sheets`` into ``style`` attributes,
    in specificity and source order, before each element's own style.
    """
    rules = []
    offset = 0
    for css in sheets:
        found = _rules(css)
        # Later sheets come later in source order.
        for spec, order, selector, declarations in found:
            rules.append((spec, offset + order, selector, declarations))
        offset += 1 + max((rule[1] for rule in found), default=-1)
    rules.sort(key=lambda rule: (rule[0], rule[1]))
    if not rules:
        return
    for element in root.iter():
        decls: dict[str, str] = {}
        for _, _, selector, declarations in rules:
            if _matches(element, *selector):
                for prop, value in declarations:
                    decls.pop(prop, None)
                    decls[prop] = value
        if decls:
            own = element.get("style")
            folded = ";".join(f"{p}:{v}" for p, v in decls.items())
            element.set("style", f"{folded};{own}" if own else folded)


def svg_sanitize(text: str, *, inline: bool = False) -> str | None:
    """
    Make an SVG safe to inline in HTML (or rasterise), or ``None``.

    ``None`` is returned for anything that is not a string, holds a DTD or
    entity declaration, does not parse, has a root other than ``<svg>``,
    or nests too deeply to walk. Kept: SVG elements and attributes on an
    allowlist (shapes, text, gradients, filters, …). Dropped: scripts,
    event handlers, ``<foreignObject>``, animation, elements of other
    namespaces, comments and processing instructions, ``<use>`` and
    ``href`` pointing outside the document (only ``#fragment``; images
    also raster ``data:`` URLs; links also http, https and mailto), and
    CSS that can load or run anything (``url()`` other than ``#id``,
    ``@import``, ``image-set()``, escapes). Simple ``<style>`` rules
    (element, ``.class``, ``#id``) are folded into ``style`` attributes.

    With ``inline`` the result is written for inline HTML instead of as
    an XML document: no namespace declarations, ``<tag/>`` for empty
    elements and HTML escaping.

    Args:
        text: The SVG document.
        inline: Write it for inline HTML.

    Returns:
        The sanitised SVG, or ``None`` when it cannot be made safe.

    Example:
        >>> svg_sanitize('<svg onload="x()"><script>x()</script></svg>')
        '<svg xmlns="http://www.w3.org/2000/svg" />'
        >>> svg_sanitize("<html/>") is None
        True
    """
    if not isinstance(text, str) or _DECL.search(text):
        return None
    try:
        # DTD/entity declarations were refused above.
        root = ET.fromstring(text.lstrip("\ufeff \t\r\n"))  # nosec B314
    except (ET.ParseError, ValueError):
        return None
    if root.tag not in ("svg", f"{{{SVG_NS}}}svg"):
        return None
    try:
        sheets: list[str] = []
        _clean(root, sheets)
        _fold_rules(root, sheets)
        if inline:
            return _inline(root)
        # Register the prefixes again: other libraries (WeasyPrint) map the
        # "" prefix at import time, which would give ``<ns0:svg>``.
        ET.register_namespace("", SVG_NS)
        ET.register_namespace("xlink", XLINK_NS)
        return ET.tostring(root, encoding="unicode")
    except RecursionError:
        return None


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "SVG_NS",
    "XLINK_NS",
    "svg_sanitize",
]
