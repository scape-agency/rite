# =============================================================================
# Test: svg_sanitize
# =============================================================================

"""
Tests for rite.markup.svg.svg_sanitize (hostile input included; ported from
sturnus-image).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.svg.svg_sanitize import svg_sanitize

# =============================================================================
# Test Functions
# =============================================================================


SVG_NS = 'xmlns="http://www.w3.org/2000/svg"'
XLINK_NS = 'xmlns:xlink="http://www.w3.org/1999/xlink"'

EVIL = (
    f'<?xml version="1.0"?><svg {SVG_NS} {XLINK_NS} '
    'viewBox="0 0 10 10" onload="alert(1)"><script>alert(2)</script>'
    '<a xlink:href="javascript:alert(3)"><rect width="10" height="10" onclick="alert(4)"/></a>'
    '<a href=" JaVa&#x09;script:alert(5)"><circle r="1"/></a>'
    '<foreignObject><div xmlns="http://www.w3.org/1999/xhtml">x</div></foreignObject>'
    '<use href="https://evil.example/s.svg#a"/><use href="#ok"/>'
    "<style>@import url(https://evil.example/x.css);</style><style>.a{fill:url(#g)}</style>"
    '<image href="data:text/html;base64,PHNjcmlwdD4="/>'
    '<animate attributeName="href" to="javascript:alert(6)"/>'
    '<rect style="fill:url(https://evil.example/p)" width="1" height="1"/></svg>'
)


@pytest.mark.parametrize("inline", [False, True])
def test_strips_active_content(inline: bool) -> None:
    """
    Scripts, handlers, ``javascript:`` and external references go, in both output modes.
    """
    out = svg_sanitize(EVIL, inline=inline)
    assert out is not None and out.startswith("<svg")
    low = out.lower()
    for bad in (
        "<script",
        "onload",
        "onclick",
        "javascript",
        "foreignobject",
        "evil.example",
        "data:text/html",
        "<animate",
        "<style",
    ):
        assert bad not in low, bad
    assert 'href="#ok"' in out and 'viewBox="0 0 10 10"' in out


def test_rejects_doctype_entities_and_junk() -> None:
    """
    DOCTYPEs, non-XML, non-SVG roots and non-strings give None.
    """
    assert (
        svg_sanitize('<!DOCTYPE svg [<!ENTITY x "boom">]><svg>&x;</svg>')
        is None
    )
    assert svg_sanitize('<?xml version="1.0"?>\n<!doctype svg><svg/>') is None
    assert svg_sanitize("not xml") is None
    assert svg_sanitize("<html><body/></html>") is None
    assert svg_sanitize(None) is None  # type: ignore[arg-type]
    assert SVG_NS in (svg_sanitize("<svg><rect/></svg>") or "")


def test_drops_html_and_foreign_elements() -> None:
    """
    HTML elements, foreign-namespace elements, comments and PIs go; shapes stay.
    """
    out = svg_sanitize(
        f'<svg {SVG_NS}><p/><meta http-equiv="refresh" content="0;url=https://evil.example/"/>'
        '<img src="http://169.254.169.254/latest"/><form action="https://evil.example/"><input name="pw"/>'
        '</form><foreignObject><div>x</div></foreignObject><x:y xmlns:x="urn:x"/>'
        '<!-- c --><?pi x?><rect width="1"/></svg>'
    )
    assert out is not None
    for bad in (
        "<p",
        "<meta",
        "<img",
        "<form",
        "<input",
        "foreignobject",
        "<div",
        "evil.example",
        "urn:x",
    ):
        assert bad not in out.lower(), bad
    assert "<rect" in out


def test_images_and_refs() -> None:
    """
    Remote, ``file:`` and SVG-data references go; raster data and ``#id`` targets stay.
    """
    out = svg_sanitize(
        f"<svg {SVG_NS} {XLINK_NS}>"
        '<image href="https://evil.example/a.png"/><image href="file:///etc/passwd"/>'
        '<image xlink:href="data:image/svg+xml;base64,AA"/><image href="data:image/png;base64,AAAA"/>'
        '<use href="https://evil.example/x.svg#a"/><use href="#ok"/><use/>'
        '<linearGradient id="g" href="https://evil.example/"/><title>t<rect/></title><metadata>m</metadata>'
        '<a href="https://ok.example/">l</a><a href="ftp://x/">f</a>'
        '<rect onclick="x()" foo="1" data-x="1" fill="url(#g)" xlink:title="t" xml:space="preserve"/></svg>'
    )
    assert out is not None
    assert (
        "evil.example" not in out
        and "file:" not in out
        and "svg+xml" not in out
        and "ftp:" not in out
    )
    assert 'href="data:image/png;base64,AAAA"' in out and 'href="#ok"' in out
    assert 'href="https://ok.example/"' in out
    assert "onclick" not in out and "foo=" not in out and "data-x" not in out
    assert (
        'fill="url(#g)"' in out
        and "<title>t</title>" in out
        and "m</" not in out
    )
    assert 'xml:space="preserve"' in out and 'xlink:title="t"' in out


def test_css_escapes_and_style_elements() -> None:
    """
    CSS escapes can't hide ``@import`` or ``url()``; safe rules are inlined by specificity.
    """
    out = svg_sanitize(
        f"<svg {SVG_NS}><style>@\\69mport url(https://evil.example/a.css); .a{{fill:#f00}}"
        ".b{fill:u\\72l(https://evil.example/b)} body{background:red} rect{stroke:#000} #i{fill:#0f0}"
        " a > b{fill:red} @media x{.a{fill:red}} .a{opacity:/* c */.5} .x\\y{fill:red} {fill:red}"
        " , rect.z{stroke-width:2}</style>"
        '<rect class="a"/><rect class="b"/><rect id="i" class="a" style="fill:blue"/>'
        '<rect class="z"/>'
        '<rect style="fill:image-set(&quot;https://evil.example/c&quot;);stroke:red"/>'
        '<rect style="fill:u\\72l(https://evil.example/d)"/><rect style="fill:url(#g) url(x)"/>'
        '<rect fill="u\\72l(https://evil.example/e)"/><rect style="position:fixed;fill:blue"/>'
        '<rect style="fill:url(#g)"/><rect style="position:fixed"/>'
        '<rect id="u" mask="url(https://evil.example/m)"/><circle r="url(#g)" cx="url(x)"/></svg>'
    )
    assert out is not None
    low = out.lower()
    assert (
        "<style" not in low and "evil.example" not in low and "\\" not in out
    )
    assert (
        "image-set" not in low
        and "position" not in low
        and "background" not in low
    )
    # The rule inside ``@media`` is read as a plain rule: harmless, and later in source order.
    assert 'class="a" style="stroke:#000;fill:red;opacity:.5"' in out
    assert (
        'id="i" class="a" style="stroke:#000;opacity:.5;fill:#0f0;fill:blue"'
        in out
    )
    assert 'class="z" style="stroke:#000;stroke-width:2"' in out
    assert 'style="stroke:#000;stroke:red"' in out
    assert 'style="stroke:#000;fill:blue"' in out
    assert 'style="stroke:#000;fill:url(#g)"' in out
    assert 'r="url(#g)"' in out and "cx=" not in out


def test_keeps_normal_svg_unchanged_apart_from_serialisation() -> None:
    """
    A harmless SVG comes back the same, apart from the serialiser's space before ``/>``.
    """
    src = f'<svg {SVG_NS} viewBox="0 0 10 10"><g transform="scale(2)"><path d="M0 0h1" fill="#000"/></g></svg>'
    assert svg_sanitize(src) == src.replace('"/>', '" />')


def test_inline_output_for_html() -> None:
    """
    Inline output has no namespace declarations, compact empty tags and HTML escaping.
    """
    src = (
        f'<svg {SVG_NS} {XLINK_NS} viewBox="0 0 24 24"><title>a &lt;b&gt; &amp; "c"</title>'
        '<defs><linearGradient id="g"><stop offset="0"/></linearGradient></defs>'
        '<text x="1">a<tspan>b</tspan>c</text><use xlink:href="#g"/><use href="#g"/></svg>'
    )
    assert svg_sanitize(src, inline=True) == (
        '<svg viewBox="0 0 24 24"><title>a &lt;b&gt; &amp; "c"</title>'
        '<defs><linearGradient id="g"><stop offset="0"/></linearGradient></defs>'
        '<text x="1">a<tspan>b</tspan>c</text><use xlink:href="#g"/><use href="#g"/></svg>'
    )
    assert svg_sanitize(
        "<svg><title>a &lt;b&gt;</title></svg>", inline=True
    ) == ("<svg><title>a &lt;b&gt;</title></svg>")
    assert svg_sanitize('<svg><rect fill="a&quot;b"/></svg>', inline=True) == (
        '<svg><rect fill="a&quot;b"/></svg>'
    )


def test_folded_style_rules_keep_xml_output() -> None:
    """
    Folding ``<style>`` rules doesn't switch the output to inline HTML.
    """
    out = svg_sanitize(
        f"<svg {SVG_NS}><style>.a{{fill:#f00}}</style>"
        '<rect class="a" style="stroke:#000"/></svg>'
    )
    assert out == (
        f'<svg {SVG_NS}><rect class="a" style="fill:#f00;stroke:#000" />'
        "</svg>"
    )


def test_deep_nesting_gives_none() -> None:
    """A tree too deep to walk is refused, not a crash."""
    depth = 100_000
    text = "<svg>" + "<g>" * depth + "</g>" * depth + "</svg>"
    assert svg_sanitize(text) is None
    assert svg_sanitize(text, inline=True) is None


def test_bom_and_leading_space() -> None:
    """A byte order mark and leading white space are accepted."""
    assert svg_sanitize("\ufeff \n<svg/>") == (
        '<svg xmlns="http://www.w3.org/2000/svg" />'
    )


def test_rules_from_later_sheets_win() -> None:
    """Of two equally specific rules, the later stylesheet wins."""
    out = svg_sanitize(
        "<svg><style>.a{fill:#f00}.b{stroke:#111}</style>"
        '<style>.a{fill:#00f}</style><rect class="a"/></svg>'
    )
    assert out is not None and 'style="fill:#00f"' in out


def test_css_expression_refused() -> None:
    """Old IE ``expression()`` is refused."""
    out = svg_sanitize('<svg><rect style="fill:expression(alert(1))"/></svg>')
    assert out is not None and "expression" not in out


def test_text_only_and_metadata() -> None:
    """Title keeps only its text; metadata is emptied."""
    out = svg_sanitize(
        "<svg><desc>d<b>x</b></desc><metadata><x>m</x></metadata></svg>",
        inline=True,
    )
    assert out == "<svg><desc>dx</desc><metadata/></svg>"
