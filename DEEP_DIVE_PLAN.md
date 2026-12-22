# Deep-dive build plan

**Goal:** a script that turns one Markdown file per topic into a finished HTML page, plus the first page (Bostrom and the multiverse).

**Spec:** [DEEP_DIVE_DESIGN.md](DEEP_DIVE_DESIGN.md). Read both before starting a task.

**Tools:** Python 3.14, PyYAML (installed), `markdown` (to add), pytest (installed). Chrome for screenshots.

**Rules for every task**

- No git commands.
- Cite only sources logged with status 200.
- Pages are one file, work offline, no collapsed sections, readable on a phone, printable, light and dark.
- CLAUDE.md voice rules apply to page text.

## Tasks

- [x] **1. Tools and logs moved into the project.** `tools/fetch.py` (logs status, url, title, date to `sources/THEME.tsv`), `tools/check_topics.py`, `tools/links.py`, old logs in `sources/discovery/`.
- [x] **2. Pick a style.** Mike picked C (the crowd) with B's side-by-side evidence panels. *Switch to Sonnet now.*
- [x] **3. `tools/build.py` and `tools/template.html`.**
- [x] **4. `tools/check.py`.**
- [x] **5. Research and write `deep-dives/phl-1-bostrom-multiverse.md`.** *Switch back to Opus first.*
- [x] **6. Review the page with Mike, adjust the format, link it from TOPICS.md.** Linked. Later pages: one subagent each, following DEEP_DIVE_BRIEF.md.

## Content file format (tasks 3, 4 and 5 share this)

```markdown
---
id: phl-1
title: Are we living in a simulation?
covers: [phl-1, phl-2, phl-3, phl-4, opn-17]
updated: 2026-12-21
phenomenon: {rating: Contested, reason: One sentence.}
link: {rating: Moderate, reason: One sentence.}
sources:
  1: {title: "Are You Living in a Computer Simulation?", who: Nick Bostrom, year: 2003, url: "https://...", read: full}
---
## Hook
Text with a citation [1], or two [1, 4].
```

- `read` is `full`, `part` or `abstract`. The page shows it beside each source.
- Section headings are the 14 names in the spec, spelled the same way.
- A quote that needs checking is a blockquote ending in its citation: `> "Exact words." [1]`

## Task 3: build

`python tools/build.py deep-dives/NAME.md` writes `deep-dives/NAME.html`.

- `load(path) -> (meta: dict, sections: list[tuple[str, str]])` splits front matter and `##` sections, in file order.
- `render(meta, sections, template: str) -> str` returns the whole page.

Style: start from the `C` and `BASE` CSS in `style-samples/src/styles.py`. Take the `.sides`, `#for` and `#against` rules and their colours from `B`, keeping C's font (Schibsted Grotesk) and C's page background.

- Evidence for and Evidence against sit side by side across the full page width, and stack on a phone.
- The font is embedded in the page from `tools/fonts/schibsted.woff2` (copy it from `style-samples/src/fonts/`).
- The top picture is an SVG file next to the content file, named in front matter: `art: {file: phl-1.svg, alt: "...", caption: "..."}`. Without `art`, the header shows the title and answer only.
- The hook fills the header: `title` is the headline, the Hook section is the text under it. The verdict band comes from the two ratings, plus the Verdict section's text if it has any.
- Leave out the grey sample bar. Light and dark follow the device setting.
- `style-samples/` was deleted after the style was picked. It's still in git history.

Tests in `tools/test_build.py`, written first:

- [ ] `[1, 4]` becomes two links, to `#s1` and `#s4`; `[text](url)` stays a normal link; `[2003]` stays plain text.
- [ ] The contents list has the sections in the file except Hook and Verdict (they are already at the top), and each link has a matching id.
- [ ] A left-out section leaves no heading behind.
- [ ] Output has no `http` stylesheet, script, font or image, and no `<details>`.
- [ ] With `art`, the SVG is inlined with its alt text and caption; without it, no empty figure.
- [ ] A missing rating stops the build with a message naming the field.

Done when: `python -m pytest tools -q` passes and the sample content builds to the picked style.

## Task 4: check

`python tools/check.py deep-dives/NAME.md` prints each problem and exits 1 if there are any.

- `check(path, log_path) -> list[str]` returns the problems, empty when clean.

Tests in `tools/test_check.py`, each with a small bad file:

- [ ] Required section missing (Verdict, Evidence for, Evidence against, Sources and gaps), wrong order, or a heading not in the spec.
- [ ] Rating outside the allowed values.
- [ ] Citation with no source; source never cited; source URL not logged as 200.
- [ ] Quote not found in its source text. Curly quotes, line breaks and PDF hyphenation are ignored when comparing. If the source can't be reopened, report "check by hand", not "missing".
- [ ] Broken link inside the page or to another project file.

Done when: tests pass, and breaking a good file by hand in two ways gets both reported.

## Task 5: the Bostrom page

- [x] Read in full: Bostrom 2003 and FAQ, Weatherson, Birch, Kipping, the patch, Davies section 6, Page (section 4 only, the part on fake universes).
- [x] Try again for the unopened ones: Bostrom's 2005 reply to Weatherson, Wehr on the patch, Schwitzgebel's "1% Skepticism", Barrow. List what still won't open under gaps.
- [x] Find what philosophers actually believe (surveys), and the main books, films, talks and videos.
- [x] Write the 14 sections. Recheck the five matching `topics/` entries and correct errors there.
- [x] `check.py` clean, then look at the page at phone and desktop width, light, dark and print.

## Most likely to go wrong

- A quote that differs from the source only by PDF line breaks gets flagged as false (tested in task 4).
- A number in square brackets that isn't a citation, such as a year. Only 1 or 2 digits count (tested in task 3).
- Wide studies table on a phone. It scrolls inside its own box (looked at in task 5).
- Hand edits to the HTML get lost on the next build. The page carries a comment saying so.
- Two fetches running at once can drop a log line. Run them one at a time per topic.
