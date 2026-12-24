"""Usage: python tools/build.py docs/NAME.md  ->  docs/NAME.html"""
import base64, html, re, sys
from pathlib import Path

import markdown
import yaml

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template.html"
CITE = re.compile(r" ?\[(\d{1,2}(?:, ?\d{1,2})*)\]")
IDEA = {"Established": "established", "Contested": "contested", "Anecdotal": "anecdotal", "Speculation": "speculative"}
LINK = {"None": "none", "Weak": "weak", "Moderate": "moderate", "Strong": "strong"}
READ = {"full": "read in full", "part": "read in part", "abstract": "abstract only"}


def slug(heading):
    return re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")


def split(text):
    """(front matter dict, [(heading, body)])."""
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not front:
        raise ValueError("no front matter")
    parts = re.split(r"(?m)^## +(.+?) *$", text[front.end():])
    return yaml.safe_load(front[1]), [(h, b.strip()) for h, b in zip(parts[1::2], parts[2::2])]


def base_dir(path):
    """Folder that relative links and art resolve against: docs/ for drafts in drafts/."""
    path = Path(path)
    return path.parent.parent / "docs" if path.parent.name == "drafts" else path.parent


FIG = re.compile(r'(?m)^!\[([^\]]*)\]\(([\w.-]+\.svg) "([^"]*)"\)[ \t]*$')


def load(path):
    path = Path(path)
    meta, sections = split(path.read_text(encoding="utf-8"))
    if meta.get("art"):
        meta["art"]["svg"] = (base_dir(path) / meta["art"]["file"]).read_text(encoding="utf-8")
    figures = meta.setdefault("figures", [])

    def inline(m):
        figures.append({"alt": m[1], "caption": m[3], "svg": (base_dir(path) / m[2]).read_text(encoding="utf-8")})
        return f"FIGURE-{len(figures) - 1}"
    return meta, [(h, FIG.sub(inline, b)) for h, b in sections]


def md(text):
    out = markdown.markdown(text, extensions=["tables", "smarty"])
    out = CITE.sub(lambda m: '<span class="cs">' + '<span class="c">, </span>'.join(
        f'<a class="c" href="#s{int(n)}" aria-label="Source {int(n)}">{int(n)}</a>' for n in m[1].split(",")) + '</span>', out)
    return out.replace("<table>", '<div class="tw" tabindex="0" role="region" aria-label="Table"><table>') \
              .replace("</table>", "</table></div>")


def rating(meta, key, allowed):
    value = (meta.get(key) or {}).get("rating")
    value = "None" if value is None and "rating" in (meta.get(key) or {}) else value
    if value not in allowed:
        raise ValueError(f"{key}.rating is missing or not one of {', '.join(allowed)}: {value!r}")
    return allowed[value], html.escape(meta[key].get("reason", ""))


def source_list(sources):
    items = []
    for n, s in sorted(sources.items()):
        year = f", {s['year']}" if s.get("year") else ""
        items.append(f'<li id="s{n}" value="{n}">{html.escape(str(s["who"]))}, <a href="{html.escape(s["url"])}">'
                     f'{html.escape(s["title"])}</a>{year} <em>({READ[s["read"]]})</em></li>')
    return '<ol class="src">' + "".join(items) + "</ol>"


def figure(art, cls="hero-art"):
    if not art:
        return ""
    svg = art["svg"]
    if "aria-label" not in svg:
        svg = svg.replace("<svg", f'<svg role="img" aria-label="{html.escape(art["alt"])}"', 1)
    return f'<figure class="{cls}">{svg}<figcaption>{html.escape(art.get("caption", ""))}</figcaption></figure>'


def render(meta, sections, template):
    idea, idea_why = rating(meta, "phenomenon", IDEA)
    link, link_why = rating(meta, "link", LINK)
    body_of = dict(sections)
    link_line = "There is <b>no</b> simulation link" if link == "none" else f"The simulation link is <b>{link}</b>"
    main = {}
    for heading, body in sections:
        if heading in ("Hook", "Verdict"):
            continue
        inner = re.sub(r"<p>FIGURE-(\d+)</p>", lambda m: figure(meta["figures"][int(m[1])], "fig"), md(body))
        if heading in ("Sources and gaps", "Sources"):
            inner = source_list(meta.get("sources") or {}) + inner
        main[heading] = f'<section id="{slug(heading)}"><h2>{html.escape(heading)}</h2><div class="b">{inner}</div></section>'
    if "Evidence for" in main and "Evidence against" in main:
        main["Evidence for"] = '<div class="sides">' + main["Evidence for"]
        main["Evidence against"] += "</div>"
    font = base64.b64encode((HERE / "fonts" / "schibsted.woff2").read_bytes()).decode()
    fill = {
        "title": html.escape(meta["title"]),
        "font": font,
        "hook": md(body_of.get("Hook", "")),
        "art": figure(meta.get("art")),
        "idea": idea, "idea_why": idea_why, "link_line": link_line, "link_why": link_why,
        "verdict": md(body_of.get("Verdict", "")),
        "nav": "".join(f'<a href="#{slug(h)}">{html.escape(h)}</a>' for h, _ in sections if h not in ("Hook", "Verdict")),
        "main": "".join(main.values()),
    }
    return re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m[1]], template)


def main():
    path = Path(sys.argv[1])
    try:
        meta, sections = load(path)
        page = render(meta, sections, TEMPLATE.read_text(encoding="utf-8"))
    except (ValueError, KeyError, OSError) as e:
        sys.exit(f"{path}: {e}")
    out = path.with_suffix(".html")
    out.write_text(page, encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
