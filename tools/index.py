"""Usage: python tools/index.py  ->  docs/index.html (one card per finished deep dive)"""
import base64, html, re
from pathlib import Path

from build import IDEA, LINK, split

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DIVES = ROOT / "docs"
LEVEL = {"none": 0, "weak": 1, "moderate": 2, "strong": 3}
ABBR = re.compile(r"(?:\b[A-Z]|Mr|Mrs|Dr|Jr|St|vs|etc|e\.g|i\.e)\.$")


def themes():
    """{'PHY-1': 'Physics', ...} and the theme names in TOPICS.md order."""
    text = (ROOT / "TOPICS.md").read_text(encoding="utf-8")
    text = text.split("## All topics by theme", 1)[1].split("\n## ", 1)[0]
    of, order, name = {}, [], None
    for line in text.splitlines():
        head = re.match(r"### +\[?([^\]]+?)\]?(?:\(.*\))? *$", line)
        if head:
            name = head[1]
            order.append(name)
        row = re.match(r"\| *([A-Z]{3}-\d+) *\|", line)
        if row and name:
            of[row[1]] = name
    return of, order


def plain(text):
    text = re.sub(r" ?\[\d{1,2}(?:, ?\d{1,2})*\]", "", text)      # citations
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)          # links
    text = re.sub(r"[*_`]+", "", text)
    return " ".join(text.split())


def teaser(hook, short=140, cap=300):
    """Whole sentences from the start of the Hook's first paragraph, never rewritten."""
    para = plain(hook.split("\n\n")[0])
    sentences, cur = [], ""
    for word in para.split(" "):
        cur = f"{cur} {word}".strip()
        if re.search(r"[.!?][\"”’)]?$", cur) and not ABBR.search(cur):
            sentences.append(cur)
            cur = ""
    if cur:
        sentences.append(cur)
    out = sentences[0]
    for s in sentences[1:]:
        if len(out) >= short or len(out) + len(s) + 1 > cap:
            break
        out += " " + s
    return out


def unique_ids(svg, prefix):
    ids = re.findall(r'\bid="([^"]+)"', svg)
    for i in ids:
        svg = svg.replace(f'id="{i}"', f'id="{prefix}-{i}"').replace(f"#{i})", f"#{prefix}-{i})") \
                 .replace(f'href="#{i}"', f'href="#{prefix}-{i}"')
    return svg


def art(meta, prefix):
    a = meta.get("art")
    if not a:
        return ""
    svg = unique_ids((DIVES / a["file"]).read_text(encoding="utf-8").strip(), prefix)
    svg = re.sub(r"<\?xml.*?\?>|<!--.*?-->", "", svg, flags=re.S)
    if "aria-label" not in svg.split(">", 1)[0]:
        svg = svg.replace("<svg", f'<svg role="img" aria-label="{html.escape(a["alt"])}"', 1)
    return svg


def rating(meta, key, allowed):
    r = (meta.get(key) or {}).get("rating")
    return allowed.get("None" if r is None else str(r), "unrated")


def pages():
    of, order = themes()
    cards = []
    for md in sorted(DIVES.glob("*.md")):
        page = md.with_suffix(".html")
        if not page.exists():
            continue
        meta, sections = split(md.read_text(encoding="utf-8"))
        tid = meta["id"].upper()
        prefix, num = tid.split("-")
        cards.append({
            "id": meta["id"], "href": page.name, "title": meta["title"],
            "theme": of.get(tid, "Other"), "key": (prefix, int(num)),
            "covers": [c.upper() for c in meta.get("covers", [meta["id"]])],
            "idea": rating(meta, "phenomenon", IDEA), "link": rating(meta, "link", LINK),
            "teaser": teaser(dict(sections).get("Hook", "")), "art": art(meta, meta["id"]),
        })
    return cards, order + ["Other"]


STRONG_NOTE = ('<p class="covers">Strong here means the question is a premise of the simulation '
               'argument, not evidence that we are simulated.</p>\n')


def card(c):
    level = LEVEL.get(c["link"], 0)
    meter = "".join(f'<i{" class=on" if n < level else ""}></i>' for n in range(3))
    link_word = "no simulation link" if c["link"] == "none" else f'{c["link"]} simulation link'
    return f'''<article class="card">
<div class="art" aria-hidden="true">{c["art"]}</div>
<div class="body">
<h3><a href="{c["href"]}">{html.escape(c["title"])}</a></h3>
<p class="tease">{html.escape(c["teaser"])}</p>
<dl class="rate">
<div><dt>The idea</dt><dd class="idea {c["idea"]}">{c["idea"].capitalize()}</dd></div>
<div><dt>Simulation link</dt><dd><span class="meter l{level}" aria-hidden="true">{meter}</span><span class="word">{c["link"].capitalize()}</span><span class="sr"> ({link_word})</span></dd></div>
</dl>
{STRONG_NOTE if c["link"] == "strong" else ""}<p class="covers">Covers {", ".join(c["covers"])}</p>
</div>
</article>'''


def chart(cards):
    cols, n = [], 0
    for word, level in LEVEL.items():
        group = [c for c in cards if c["link"] == word]
        dots = ""
        for c in group:
            dots += f'<a href="{c["href"]}" tabindex="-1" title="{html.escape(c["title"])}" style="--i:{n}"></a>'
            n += 1
        cols.append(f'<div class="col l{level}"><div class="dots">{dots}</div>'
                    f'<b>{len(group)}</b><span>{word.capitalize()}</span></div>')
    return '<div class="chart" aria-hidden="true">' + "".join(cols) + "</div>"


def summary(cards):
    n = {w: sum(c["link"] == w for c in cards) for w in LEVEL}
    return (f'Each page rates how strong the simulation link is. Across all {len(cards)}: '
            f'none {n["none"]}, weak {n["weak"]}, moderate {n["moderate"]}, strong {n["strong"]}.')


CSS = """
@font-face{font-family:'Schibsted Grotesk';font-weight:400 800;src:url(data:font/woff2;base64,FONT) format('woff2')}
:root{color-scheme:light dark;--bg:light-dark(#f3f2fa,#17143a);--card:light-dark(#fff,#211d4d);--ink:light-dark(#201c48,#eceafb);--soft:light-dark(#575184,#b9b3e6);--link:light-dark(#4a37b8,#c3b8ff);--accent:#ffc62e;--rule:light-dark(#cfcbe6,#3b366b);--night:#231d5c}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:'Schibsted Grotesk',system-ui,sans-serif;font-size:1.0625rem;line-height:1.55;overflow-wrap:break-word}
h1,h2,h3,p{margin:0}h1,h2,h3{text-wrap:balance}
a:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
header{background:var(--night);color:#fff}
header .in{max-width:76rem;margin:auto;padding:4rem 1.5rem 3rem;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:3rem;align-items:end}
h1{font-size:clamp(2.6rem,7.4vw,5.8rem);font-weight:750;letter-spacing:-.045em;line-height:.95}
.lede{font-size:clamp(1.15rem,2.2vw,1.45rem);line-height:1.4;color:#dcd8fb;max-width:34rem;margin-top:1.6rem}
.chart{display:grid;grid-template-columns:repeat(4,1fr);gap:.9rem;align-items:end}
.col{display:flex;flex-direction:column;gap:.35rem}
.dots{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;align-content:end;min-height:3rem}
.dots a{aspect-ratio:1;border-radius:50%;background:#6f63cf}
.l1 .dots a{background:#b8a24a}.l2 .dots a{background:#e6b93a}.l3 .dots a{background:var(--accent)}
.dots a:hover{outline:2px solid #fff;outline-offset:1px}
.col b{font-size:clamp(2rem,4vw,3rem);font-weight:750;letter-spacing:-.04em;line-height:1;margin-top:.5rem;border-top:2px solid #6f63cf;padding-top:.5rem}
.col.l3 b,.col.l2 b{border-color:var(--accent)}
.col span{color:#c4bdf3;font-size:.95rem}
.jump{background:var(--accent);color:var(--night)}
.jump .in{max-width:76rem;margin:auto;padding:1rem 1.5rem;display:flex;flex-wrap:wrap;gap:.3rem 1.6rem}
.jump a{color:var(--night);font-weight:650;text-underline-offset:.2em}
.jump a:focus-visible{outline-color:var(--night)}
main{max-width:76rem;margin:auto;padding:0 1.5rem 5rem}
.theme{padding-top:4rem;scroll-margin-top:1rem}
.theme>h2{font-size:clamp(1.9rem,4vw,2.6rem);font-weight:750;letter-spacing:-.035em;line-height:1.02;display:flex;align-items:baseline;gap:.6rem;flex-wrap:wrap;padding-bottom:.8rem;border-bottom:2px solid var(--ink);margin-bottom:1.6rem}
.theme>h2 small{font-size:1rem;font-weight:500;letter-spacing:0;color:var(--soft)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,21rem),1fr));gap:1.6rem}
.card{position:relative;display:flex;flex-direction:column;background:var(--card);border-radius:4px 4px 18px 4px;overflow:hidden}
.art{background:light-dark(var(--night),#2e2772);color:#fff;padding:1.1rem 1.1rem .9rem;aspect-ratio:800/360;display:grid;place-items:center}
.art svg{display:block;width:100%;height:100%;fill:#6f63cf}.art svg .one{fill:var(--accent)}
.card:hover .art{background:light-dark(#2c2570,#372f85)}
.body{display:flex;flex-direction:column;gap:.8rem;padding:1.2rem 1.3rem 1.3rem;flex:1}
h3{font-size:1.4rem;font-weight:720;letter-spacing:-.02em;line-height:1.15}
h3 a{color:inherit;text-decoration:none}h3 a::after{content:'';position:absolute;inset:0}
h3 a:focus-visible{outline:none}.card:has(a:focus-visible){outline:3px solid var(--accent);outline-offset:3px}
.card:hover h3 a{text-decoration:underline;text-decoration-color:var(--accent);text-decoration-thickness:3px;text-underline-offset:.15em}
.tease{color:var(--soft);font-size:1rem;line-height:1.5;flex:1}
.rate{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin:0;padding-top:.8rem;border-top:1px solid var(--rule)}
.rate dt{font-size:.82rem;color:var(--soft)}.rate dd{margin:0;font-weight:700;display:flex;align-items:center;gap:.5rem}
.meter{display:inline-flex;gap:3px}.meter i{width:1.1rem;height:.5rem;border-radius:2px;background:var(--rule)}.meter i.on{background:var(--accent)}
.covers{font-size:.82rem;color:var(--soft)}
footer{max-width:76rem;margin:auto;padding:0 1.5rem 3rem;color:var(--soft);font-size:.95rem}
@media(max-width:900px){header .in{grid-template-columns:minmax(0,1fr);gap:2.4rem;padding-top:2.8rem}.chart{max-width:30rem}}
@media(max-width:480px){.art{padding:.8rem}.body{padding:1rem 1.05rem 1.1rem}h3{font-size:1.28rem}main,header .in,.jump .in,footer{padding-inline:1.1rem}}
/* Motion: see tools/ANIMATION.md. All of it sits inside no-preference, so reduced motion and print show the final state. */
@keyframes pop{from{opacity:0;transform:scale(.3)}}
@keyframes pulse{50%{opacity:.5}}
@keyframes drift{50%{transform:translateY(3px)}}
@media(prefers-reduced-motion:no-preference){
.dots a{animation:pop .5s calc(var(--i)*35ms + .15s) backwards}
.art .a-pulse{animation:pulse 7s ease-in-out infinite}
.art .a-drift{transform-box:fill-box;animation:drift 9s ease-in-out infinite}
.card:nth-child(3n+2) .art :is(.a-pulse,.a-drift){animation-delay:-2.5s}
.card:nth-child(3n) .art :is(.a-pulse,.a-drift){animation-delay:-5s}
.card{transition:transform .25s ease,box-shadow .25s ease}
.card:hover,.card:has(a:focus-visible){transform:translateY(-3px);box-shadow:0 10px 24px -12px rgba(35,29,92,.45)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media print{.card,.art *,.dots a{animation:none!important;transition:none!important;transform:none!important}}
@media print{:root{color-scheme:light}.jump{display:none}.card{break-inside:avoid}header,.art{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""


def render(cards, order):
    by = {t: sorted((c for c in cards if c["theme"] == t), key=lambda c: c["key"]) for t in order}
    by = {t: cs for t, cs in by.items() if cs}
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    jump = "".join(f'<a href="#{slug(t)}">{html.escape(t)}</a>' for t in by)
    groups = "".join(
        f'<section class="theme" id="{slug(t)}"><h2>{html.escape(t)} <small>{len(cs)} '
        f'{"question" if len(cs) == 1 else "questions"}</small></h2><div class="grid">'
        + "".join(card(c) for c in cs) + "</div></section>" for t, cs in by.items())
    font = base64.b64encode((HERE / "fonts" / "schibsted.woff2").read_bytes()).decode()
    return f'''<!doctype html>
<!-- Generated by tools/index.py from docs/*.md. Edit those, not this. -->
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Simulation theory: the deep dives</title>
<style>{CSS.replace("FONT", font)}</style>
<header><div class="in"><div>
<h1>Is the world simulated? {len(cards)} questions, checked.</h1>
<p class="lede">Each page takes one claim people make about a simulated world, reads the sources behind it, and gives a plain answer you can check line by line.</p>
<p class="sr">{summary(cards)}</p>
</div>{chart(cards)}</div></header>
<nav class="jump" aria-label="Themes"><div class="in">{jump}</div></nav>
<main>{groups}</main>
<footer><p>Grouped by the themes in the topic list. Researched and written with help from Claude, an AI model made by Anthropic; every page cites its sources.</p></footer>
</html>
'''


def main():
    cards, order = pages()
    out = DIVES / "index.html"
    out.write_text(render(cards, order), encoding="utf-8")
    print(f"wrote {out} ({len(cards)} cards)")


if __name__ == "__main__":
    main()
