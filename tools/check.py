"""Usage: python tools/check.py docs/NAME.md  — prints problems, exits 1 if any."""
import re, sys, unicodedata
from pathlib import Path

import build
from fetch import fetch

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["Hook", "Verdict", "The theory", "In plain words", "Evidence for", "Evidence against",
         "Existing studies", "What people get wrong", "People and story", "Existing media",
         "What would prove it wrong", "Rabbit holes", "Content kit", "Sources and gaps"]
REQUIRED = ["Verdict", "Evidence for", "Evidence against", "Sources and gaps"]
# Article layout (see EDITORIAL_BRIEF.md): free headings between Hook and Sources.
EDITORIAL_ONLY = ["Verdict", "In plain words", "Existing media", "Rabbit holes", "Content kit", "Sources and gaps"]
ALLOWED = {"phenomenon": build.IDEA, "link": build.LINK}


def source_text(url):
    for _ in range(2):  # one retry: fetches fail at random
        status, _, text = fetch(url)
        if status == 200:
            return text
    return None


def squash(s):
    """Compare form: ignores curly quotes, ligatures, case, spacing and hyphenation."""
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.translate(str.maketrans("\u2018\u2019\u201c\u201d", "''\"\""))
    return re.sub(r"[\s\-\u00ad\u2010\u2011]+", "", s)


def found(quote, text):
    pos = 0
    haystack = squash(text)
    for part in re.split(r"\u2026|\.\.\.", quote):
        part = squash(part).strip(".,;:")
        pos = haystack.find(part, pos)
        if pos < 0:
            return False
        pos += len(part)
    return True


def anchors(path):
    s = path.read_text(encoding="utf-8")
    found_ids = set(re.findall(r'<a id="([^"]+)"', s))
    for h in re.findall(r"(?m)^#+ (.*)$", s):
        h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h).lower()
        found_ids.add(re.sub(r"[^\w\- ]", "", h).replace(" ", "-"))
    return found_ids


def check(path, log_path, get_text=source_text):
    path, log_path = Path(path), Path(log_path)
    meta, sections = build.split(path.read_text(encoding="utf-8"))
    problems = []
    names = [h for h, _ in sections]
    body = "\n".join(b for _, b in sections)

    if names and names[-1] == "Sources":
        if names[0] != "Hook":
            problems.append("article must start with Hook")
        if len(set(names)) != len(names):
            problems.append("repeated section")
        problems += [f"section belongs in the notes file: {n}" for n in names if n in EDITORIAL_ONLY]
    else:
        problems += [f"missing section: {r}" for r in REQUIRED if r not in names]
        problems += [f"unknown section: {n}" for n in names if n not in ORDER]
        known = [ORDER.index(n) for n in names if n in ORDER]
        if known != sorted(set(known)):
            problems.append("sections out of order or repeated")

    for key, allowed in ALLOWED.items():
        value = (meta.get(key) or {}).get("rating", "")
        value = "None" if value is None else value
        if value not in allowed:
            problems.append(f"{key}.rating not one of {', '.join(allowed)}: {value!r}")

    sources = meta.get("sources") or {}
    cited = {int(n) for m in build.CITE.finditer(body) for n in m[1].split(",")}
    problems += [f"citation [{n}] has no source" for n in sorted(cited - set(sources))]
    problems += [f"source {n} is never cited" for n in sorted(set(sources) - cited)]
    opened = set()
    if log_path.exists():
        for line in log_path.read_text(encoding="utf-8").splitlines():
            p = line.split("\t")
            if len(p) >= 2 and p[0] == "200":
                opened.add(p[1])
    problems += [f"source {n} not logged as opened: {s['url']}" for n, s in sources.items() if s["url"] not in opened]

    texts = {}
    for block in re.findall(r"(?m)(?:^>.*(?:\n|$))+", body):
        quote = " ".join(line.lstrip("> ") for line in block.splitlines())
        numbers = [int(n) for m in build.CITE.finditer(quote) for n in m[1].split(",")]
        quote = build.CITE.sub("", quote).strip().strip('"\u201c\u201d')
        label = quote[:60]
        if not numbers:
            problems.append(f"quote without a citation: {label}")
            continue
        for n in numbers:
            if n in sources and n not in texts:
                texts[n] = get_text(sources[n]["url"])
        have = [texts[n] for n in numbers if texts.get(n)]
        if not have:
            problems.append(f"check by hand, source did not open: {label}")
        elif not any(found(quote, t) for t in have):
            problems.append(f"quote not found in its source: {label}")

    base = build.base_dir(path)
    slugs = {build.slug(n) for n in names} | {f"s{n}" for n in sources}
    for link in re.findall(r"\]\((?!https?:|mailto:)([^)\s]+)\)", body):
        target, _, anchor = link.partition("#")
        if not target:
            ok = anchor in slugs
        else:
            file = base / target
            ok = file.exists() and (not anchor or file.suffix != ".md" or anchor in anchors(file))
        if not ok:
            problems.append(f"broken link: {link}")
    if meta.get("art") and not (base / meta["art"]["file"]).exists():
        problems.append(f"broken link: {meta['art']['file']}")
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    path = Path(sys.argv[1])
    meta, _ = build.split(path.read_text(encoding="utf-8"))
    problems = check(path, ROOT / "sources" / f"{meta['id']}.tsv")
    print("\n".join(problems) or "clean")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
