import re
from pathlib import Path

import index

TEMPLATE = Path(__file__).with_name("template.html")
# Pages built before the motion template are stale until rebuilt; check the template, the index and the pilot page.
PAGES = [TEMPLATE, index.DIVES / "index.html", index.DIVES / "phy-1-double-slit.html"]


def test_pages_and_index_respect_reduced_motion_and_have_no_scripts():
    assert PAGES
    for page in PAGES:
        text = page.read_text(encoding="utf-8")
        assert "prefers-reduced-motion" in text, page.name
        assert "<script" not in text.lower(), page.name
        assert not re.search(r'<(?:script|link|img|iframe)\b[^>]*(?:src|href)="https?:', text), page.name  # citations may link out
        assert "url(http" not in text and "@import" not in text, page.name


def test_hidden_start_states_are_only_set_by_keyframes():
    # Elements start visible; opacity 0 may only appear inside @keyframes.
    for page in PAGES:
        css = re.search(r"<style>(.*?)</style>", page.read_text(encoding="utf-8"), re.S)[1]
        css = re.sub(r"@keyframes[^{]+\{(?:[^{}]|\{[^{}]*\})*\}", "", css)
        assert "opacity:0" not in css.replace(" ", ""), page.name


def test_index_motion_is_gated_and_ids_stay_unique():
    page = (index.DIVES / "index.html").read_text(encoding="utf-8")
    ids = re.findall(r'\bid="([^"]+)"', page)
    assert len(ids) == len(set(ids))
    assert "no-preference" in page
