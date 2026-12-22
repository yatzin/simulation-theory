# Brief for a research agent

One agent writes one deep-dive page. The prompt gives the page id, file name and covered topics.

## Read first

- `DEEP_DIVE_DESIGN.md`: the sections, ratings and research rules.
- "Content file format" in `DEEP_DIVE_PLAN.md`.
- The covered entries in `topics/`.
- `deep-dives/phl-1-bostrom-multiverse.md`: the standard to match. Read it in parts.

## Sources

- Open every source with `python -I tools/fetch.py THEME URL [max_chars] [find_text]`. It logs to `sources/THEME.tsv`.
- Cite only URLs logged with status 200 in `sources/{id}.tsv`. That includes links you add to `topics/`: cite the exact URL you opened (`/abs/` and `/pdf/` count as different).
- To fetch in parallel (up to 6), give each call its own THEME (`tmp-{id}-1`), then append the `tmp-{id}-*` logs to `sources/{id}.tsv` and remove them.
- Mark each source `read: full`, `part` or `abstract`, truthfully.
- Don't send anyone's name or email to outside services.

## Writing

- Plain English for a curious adult, short and scannable.
- Mark your own reasoning as yours.
- Media goes in section 10 only and is never evidence. Say if it was read about and not watched.
- No pronouns for people whose pronouns you haven't seen stated.
- No "Bold term: explanation" lists, at most one em dash per section, no filler such as "it's worth noting".
- Include `art:` with a new SVG picture next to the content file.

## Finish

1. `python tools/build.py deep-dives/NAME.md`
2. `python tools/check.py deep-dives/NAME.md` until it prints clean.
3. `python -m pytest tools -q`
4. Screenshot the page with headless Chrome at desktop and phone width and fix what looks broken. Scratch files go in the scratchpad.
5. Correct errors found in the covered `topics/` entries.

Don't run git. Don't edit `TOPICS.md` or the tools; report problems with them instead.

## Report back

Under 200 words, no page text: the two ratings with reasons, number of sources, check and test output, what you corrected in `topics/`, what wouldn't open, and anything you're unsure of.

## Notes

- `check.py` can report "source did not open" for a quote when a fetch is slow, and the quote it names changes between runs. Rerun up to 3 times before treating it as real.
- Other agents may be writing other pages at the same time. In `topics/` change only your covered entries, with small Edit replacements, and read the file right before each edit. Never rewrite a whole file. Use your own scratch folder and your own page id for logs.
