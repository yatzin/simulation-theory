# Accuracy check brief

You check drafts written under `EDITORIAL_BRIEF.md`. Each original research page `docs/NAME.md` was rewritten into `drafts/NAME.md` (a teaching article for readers with no background), with a notes file `editorial/ID-notes.md`. Read the brief's "Article format", "What stays and what moves", "Accuracy rules" and "Voice" sections first.

For each page you are given:

1. Every sentence in the original that carries a citation or a number: find it in the draft (same citation number, same meaning), or in the notes file (moved, or dropped with a reason). List any that vanished with no trace.
2. Any claim the draft makes stronger, more certain or broader than the original or its cited source. Any new factual claim with no citation that isn't plain general knowledge. Any citation number that points at the wrong entry in Sources, a source the body never cites, or a cited number missing from Sources.
3. Has the draft's overall verdict drifted from the front-matter ratings?
4. Front matter: rating reasons with first-person working remarks ("I found", "my read") or that overstate the sources. Writers often flag these in their notes file; read their flags.
5. Scaffolding or working remarks in the body ("this article", "the next section", "the important point here is", "I flag", "my gloss", notes-to-self).

Fix in place, in `drafts/NAME.md` and the notes file, anything clear-cut: a vanished cited claim (restore it where it teaches best, or log it in the notes), an overstated sentence (match the source), a wrong citation number, scaffolding, and rating reasons (rewrite the reason text only, accurately, in plain third person; never change a rating value, id, title or covers). Record every fix in the notes file under a heading `## QC pass`, one line each. Judgement calls, rating changes and title changes: don't make them; list them in your report.

You may open source URLs from `sources/ID.tsv` to settle a dispute; rely only on a page that actually opened. Edit nothing outside `drafts/` and `editorial/`. No git. After editing a draft, run `python tools/build.py drafts/NAME.md` and `python tools/check.py drafts/NAME.md` until it prints `clean` (rerun up to 3 times if it says "source did not open").

Report back in under 300 words: per page, the count of fixes and the most important one; then a list of judgement calls for the editor.
