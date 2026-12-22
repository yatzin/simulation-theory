# Deep-dive format: design

Status: approved by Mike on 2026-12-21. Build progress is in [DEEP_DIVE_PLAN.md](DEEP_DIVE_PLAN.md).

## What this is for

Each topic picked from [TOPICS.md](TOPICS.md) gets one deep dive. The same research has to serve three uses:

- a possible book
- possible social media videos or slides
- Mike's own curiosity

## Goals

- Write each deep dive once, then reuse it.
- A page that looks professionally designed and reads well for someone with no physics or philosophy background.
- Every factual claim can be traced to a source that was opened.
- Speculative ideas get a fair, full hearing, with a plain statement of how strong they are.

## Not doing yet

- Slide decks, finished videos or book chapters. The content file is written so they can be made from it later.
- A website, hosting, search, or an index page beyond links from TOPICS.md.
- Converting the 180 existing topic entries to HTML.

## What would make this a failure

- The page looks good and the claims don't hold up.
- It reads like an encyclopedia entry, with nothing you'd want to say on camera.
- Fixing one fact means editing it in several places.

## Approaches considered

1. HTML only. Quickest to a first page, but the text gets trapped in the layout and every reuse means copying it out.
2. **Picked by Mike:** one content file per topic, with the HTML generated from it. It costs a small build script. Template changes update every page.
3. Separate files per use. Each fits its use best, but it's triple the writing and the facts drift apart.

## Files

```
sim/
  TOPICS.md                     links to each finished deep dive
  topics/                       unchanged
  deep-dives/
    phl-1-bostrom-multiverse.md   the content, the only place text is edited
    phl-1-bostrom-multiverse.html generated, never edited by hand
  tools/
    build.py                    content + template -> HTML
    check.py                    the checks listed below
    fetch.py                    opens a source and logs the result
    template.html               layout and styling
  sources/
    phl-1.tsv                   log of every source opened, with status and date
```

## Sections, in page order

Every page uses these headings in this order. A section with nothing worth saying is left out, and the page doesn't show an empty heading. Verdict, evidence for, evidence against, and sources are always required.

| # | Section | What goes in it |
|---|---|---|
| 1 | Hook | One question and a 30-second answer |
| 2 | Verdict | Two separate ratings: how solid the phenomenon is, and how solid the simulation link is, each with a one-line reason |
| 3 | The theory | The idea stated fairly, as its supporters would |
| 4 | In plain words | One everyday analogy, and where the analogy breaks |
| 5 | Evidence for | Strongest first |
| 6 | Evidence against | Strongest first, including the plain explanation |
| 7 | Existing studies | Table: who, year, method, size, result, whether it was replicated |
| 8 | What people get wrong | The popular version against what the source says |
| 9 | People and story | Who thought of it, feuds, turning points |
| 10 | Existing media | Books, films, talks and videos: what each covers, what's overdone, what nobody has covered |
| 11 | What would prove it wrong | Tests already run, and tests someone could run |
| 12 | Rabbit holes | Open questions, odd tangents, links to other topics and to hypotheses A and B |
| 13 | Content kit | 60-second script, slide outline, short quotes checked against the source, visual ideas with image rights noted |
| 14 | Sources and gaps | Numbered sources, then what couldn't be found or verified |

Media is never used as evidence. It lives in section 10 only.

## Ratings

- Phenomenon: Established, Contested, Anecdotal or Speculation, the same labels as TOPICS.md.
- Simulation link: None, Weak, Moderate or Strong. "None" means the topic is interesting but gives no reason to think we're simulated.

## Research rules

- Primary sources first, read in full where they open. If only the abstract or a secondary account was read, the source entry says so.
- Each claim carries a numbered citation. A source is only cited if it was opened successfully and logged.
- Quotes are copied from the opened page and kept short.
- My own reasoning is marked as mine, apart from sourced claims.
- The claims in the matching topics/ entry are rechecked. Errors found there get corrected.

## Page behaviour

- One self-contained HTML file per topic. It works offline by double-clicking.
- Readable on a phone and printable. Light and dark modes.
- A short table of contents, and citation numbers that jump to the source.
- No collapsed sections. Everything is visible.

## The look

Picked by Mike on 2026-12-21 from three samples: style C (violet and yellow, a big picture at the top) with style B's side-by-side panels for evidence for and against. Each topic needs its own top picture.

## Checks before a page counts as done

- Required sections are present and in order, and both ratings use allowed values.
- Every citation number matches a source, every source is cited, and every source link is in the log as opened.
- Every quote is found in the text of its source, or is flagged for a manual check.
- Links inside and between files work.
- The page has been looked at in a browser at phone and desktop width.

## First page

PHL-1 (Bostrom's argument) with its critics PHL-2 to PHL-4 and OPN-17 (multiverse). It's the trial run: the format gets adjusted on this page before a second topic starts.

## Calls I made, open to correction

- Python for the build script, since it's already installed. It needs one added package, `markdown`.
- HTML files are generated into the same folder as the content, so a topic's two files sit together.
- The source log moves into the project, because the current one sits in a temp folder that can be cleared.
- The verdict sits near the top, so a reader who stops early still gets the honest answer.
- Writing is for a curious adult with no background: short sentences, terms explained on first use.
- No git commits unless asked.
