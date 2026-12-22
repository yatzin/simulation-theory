import re
from pathlib import Path

import index

PAGE = index.DIVES / "index.html"


def built():
    cards, order = index.pages()
    return cards, index.render(cards, order)


def test_every_finished_page_has_a_card():
    cards, _ = built()
    finished = {p.stem for p in index.DIVES.glob("*.md") if p.with_suffix(".html").exists()}
    assert {Path(c["href"]).stem for c in cards} == finished


def test_card_links_point_to_existing_pages():
    _, page = built()
    links = re.findall(r'<h3><a href="([^"]+)"', page)
    assert links
    for href in links:
        assert (index.DIVES / href).exists(), href


def test_no_external_references():
    _, page = built()
    for attr, value in re.findall(r'\b(src|href)="([^"]*)"', page):
        assert value.startswith("#") or re.fullmatch(r"[\w.-]+\.html", value), (attr, value)
    assert "url(http" not in page and "@import" not in page


def test_teaser_is_taken_from_the_hook():
    hook = "No. It doesn't [1, 2]. A [linked page](x.md) says more. S. James Gates Jr. agrees. Extra sentence here."
    out = index.teaser(hook, short=10)
    assert out == "No. It doesn't."
    assert index.teaser(hook, short=60).endswith("S. James Gates Jr. agrees.")


def test_svg_ids_are_prefixed():
    svg = '<svg><defs><linearGradient id="g"/></defs><rect fill="url(#g)"/><use href="#g"/></svg>'
    out = index.unique_ids(svg, "phy-1")
    assert 'id="phy-1-g"' in out and "url(#phy-1-g)" in out and 'href="#phy-1-g"' in out
