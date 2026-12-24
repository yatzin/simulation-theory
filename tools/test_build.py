import re
import pytest
import build

META = {"id": "t-1", "title": "A title", "covers": ["t-1"], "updated": "2026-12-21",
        "phenomenon": {"rating": "Contested", "reason": "Because."},
        "link": {"rating": "Moderate", "reason": "Because."},
        "sources": {1: {"title": "One", "who": "A", "year": 2003, "url": "https://example.org/1", "read": "full"},
                    4: {"title": "Four", "who": "B", "year": 2004, "url": "https://example.org/4", "read": "abstract"}}}
SECTIONS = [("Hook", "Question and answer."), ("Verdict", "Text."),
            ("Evidence for", "Two [1, 4]. See [a page](https://example.org/p). In [2003] it began."),
            ("Evidence against", "One [1]."), ("Sources and gaps", "Gaps.")]
TEMPLATE = build.TEMPLATE.read_text(encoding="utf-8")


def page(meta=META, sections=SECTIONS):
    return build.render(meta, sections, TEMPLATE)


def test_citations_become_links():
    h = page()
    assert 'href="#s1"' in h and 'href="#s4"' in h
    assert 'id="s1"' in h and 'id="s4"' in h
    assert '<a href="https://example.org/p">a page</a>' in h
    assert "[2003]" in h


def test_quotes_are_curled():
    assert "&ldquo;Q&rdquo;" in build.md('"Q"')


def test_contents_matches_sections():
    nav = re.search(r"<nav[^>]*>(.*?)</nav>", page(), re.S)[1]
    ids = re.findall(r'href="#([^"]+)"', nav)
    assert ids == ["evidence-for", "evidence-against", "sources-and-gaps"]
    h = page()
    assert all(f'id="{i}"' in h for i in ids)


def test_body_figure_is_inlined(tmp_path):
    (tmp_path / "f.svg").write_text('<svg viewBox="0 0 1 1"></svg>', encoding="utf-8")
    f = tmp_path / "p.md"
    f.write_text('---\nid: x\n---\n## Hook\nH.\n\n## Setup\nLook below.\n\n![Two slits](f.svg "The basic setup.")\n\nAfter.\n',
                 encoding="utf-8")
    meta, sections = build.load(f)
    meta.update(META)
    out = build.render(meta, sections, TEMPLATE)
    assert '<figure class="fig"><svg role="img" aria-label="Two slits"' in out
    assert "<figcaption>The basic setup.</figcaption>" in out and "FIGURE-" not in out


def test_left_out_section_leaves_no_heading():
    h = page()
    assert "Existing studies" not in h and "The theory" not in h


def test_self_contained():
    h = page()
    assert "<link" not in h and "<details" not in h and "<script" not in h
    assert not re.search(r'src=["\']?https?:|url\(["\']?https?:|@import', h)


def test_art_present_or_absent():
    assert "<figure" not in page()
    art = {"file": "a.svg", "alt": "Dots", "caption": "Made up.", "svg": '<svg viewBox="0 0 1 1"></svg>'}
    h = page({**META, "art": art})
    assert "<svg" in h and 'aria-label="Dots"' in h and "Made up." in h


def test_missing_rating_names_field():
    with pytest.raises(ValueError, match="link.rating"):
        page({**META, "link": {"reason": "x"}})


def test_load_splits_and_reads_art(tmp_path):
    (tmp_path / "a.svg").write_text("<svg></svg>", encoding="utf-8")
    f = tmp_path / "x.md"
    f.write_text('---\nid: x\nart: {file: a.svg, alt: d, caption: c}\n---\n## Hook\nH.\n\n## Verdict\nV.\n', encoding="utf-8")
    meta, sections = build.load(f)
    assert [s[0] for s in sections] == ["Hook", "Verdict"]
    assert meta["art"]["svg"] == "<svg></svg>"
