import check

GOOD = """---
id: t-1
title: T
phenomenon: {rating: Contested, reason: r}
link: {rating: Moderate, reason: r}
sources:
  1: {title: One, who: A, year: 2003, url: "https://example.org/1", read: full}
---
## Hook
H [1].

## Verdict
V.

## Evidence for
F. [jump](#s1) and [here](#evidence-against)

> "It seems sensible to apportion one's credence." [1]

## Evidence against
A.

## Sources and gaps
G.
"""
TEXT = "it seems sensible to appor-\ntion one\u2019s cre\ndence."


def run(tmp_path, md=GOOD, log="200\thttps://example.org/1\tx\t2026-12-21\n", text=TEXT):
    f, lg = tmp_path / "t.md", tmp_path / "t.tsv"
    f.write_text(md, encoding="utf-8")
    lg.write_text(log, encoding="utf-8")
    return "\n".join(check.check(f, lg, get_text=lambda u: text))


def test_good_file_clean(tmp_path):
    assert run(tmp_path) == ""


def test_sections(tmp_path):
    assert "missing section: Verdict" in run(tmp_path, GOOD.replace("## Verdict\nV.\n", ""))
    assert "unknown section: Extra" in run(tmp_path, GOOD + "\n## Extra\n")
    swapped = GOOD.replace("## Hook\nH [1].\n\n## Verdict\nV.\n", "## Verdict\nV [1].\n\n## Hook\nH.\n")
    assert "out of order" in run(tmp_path, swapped)


ARTICLE = GOOD.split("## Hook")[0] + """## Hook
H [1].

## Why the slits matter
F. [jump](#s1) and [here](#what-it-adds-up-to)

> "It seems sensible to apportion one's credence." [1]

## What it adds up to
A.

## Sources
G.
"""


def test_article_layout(tmp_path):
    assert run(tmp_path, ARTICLE) == ""
    assert "start with Hook" in run(tmp_path, ARTICLE.replace("## Hook", "## Opening"))
    assert "repeated section" in run(tmp_path, ARTICLE.replace("## What it adds up to", "## Why the slits matter"))
    assert "notes file: Content kit" in run(tmp_path, ARTICLE.replace("## Sources", "## Content kit\nK.\n\n## Sources"))


def test_draft_links_resolve_against_docs(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "drafts").mkdir()
    (tmp_path / "docs" / "o.md").write_text("## Real Head\n", encoding="utf-8")
    f, lg = tmp_path / "drafts" / "t.md", tmp_path / "t.tsv"
    f.write_text(ARTICLE.replace("(#s1)", "(o.md#real-head)"), encoding="utf-8")
    lg.write_text("200\thttps://example.org/1\tx\t2026-12-21\n", encoding="utf-8")
    assert check.check(f, lg, get_text=lambda u: TEXT) == []


def test_rating(tmp_path):
    assert "link.rating" in run(tmp_path, GOOD.replace("Moderate", "Huge"))


def test_citations(tmp_path):
    assert "[2] has no source" in run(tmp_path, GOOD.replace("H [1].", "H [1, 2]."))
    extra = GOOD.replace("---\n## Hook", '  2: {title: Two, who: B, year: 1, url: "https://example.org/2", read: full}\n---\n## Hook')
    out = run(tmp_path, extra)
    assert "source 2 is never cited" in out and "source 2 not logged as opened" in out
    assert "source 1 not logged as opened" in run(tmp_path, log="403\thttps://example.org/1\t\t2026-12-21\n")


def test_quotes(tmp_path):
    assert "quote not found" in run(tmp_path, GOOD.replace("sensible", "wise"))
    assert "check by hand" in run(tmp_path, text=None)
    assert "quote without a citation" in run(tmp_path, GOOD.replace('credence." [1]', 'credence."'))


def test_links(tmp_path):
    assert "broken link: #nowhere" in run(tmp_path, GOOD.replace("(#s1)", "(#nowhere)"))
    assert "broken link: nope.md" in run(tmp_path, GOOD.replace("(#s1)", "(nope.md)"))
    (tmp_path / "o.md").write_text("## Real Head\n", encoding="utf-8")
    assert run(tmp_path, GOOD.replace("(#s1)", "(o.md#real-head)")) == ""
    assert "broken link: o.md#gone" in run(tmp_path, GOOD.replace("(#s1)", "(o.md#gone)"))
