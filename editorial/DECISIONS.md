# Editor decisions to apply before publishing

The user delegated these calls to the editor on 2026-12-24. Apply only the items for the pages in your group. Edit only `drafts/` (rebuild the .html) and `editorial/ID-notes.md`. No git, no `docs/`, `sources/`, `topics/` or `tools/` edits. Keep ids and file names.

## Titles (front-matter `title:` line)

Replace with exactly this text:

- gli-1: Why do so many people remember things that never happened?
- gli-9: Are rising placebo responses and the Versailles "time slip" glitches, or ordinary psychology?
- mnd-8: What do near-death experiences show about the mind, and could they hint at a simulation?
- mnd-9: What happens to the mind when the brain's two halves are separated?
- phl-6: Could you be a brain that formed by chance, and how does that compare with being simulated?
- phl-8: Did early thinkers already ask "is the world real?", and how close did they get?
- phy-3: Do Bell tests rule out local realism, and does that point to a simulation?
- phy-8: Are the constants of nature fine-tuned for life, and would that point to a simulation?
- phy-18: Could a silent sky mean only our part of the universe is filled in?
- tst-4: Can AI models game the tests they're given, and what would that say about anyone testing us?
- rel-3: Did Jewish mystics describe a world made by withdrawal, and built from letters and numbers?
- rel-12: Did the Yogacara school of Buddhism describe a simulated world 1,600 years ago?
- rel-24: Do Baha'i and Latter-day Saint teachings about souls match a simulated world?
- agn-11: If the simulators' physics could be anything, can the idea be tested, and does Occam's razor favor it?
- agn-5: Do math results show physics can't be fully computed or put on a grid?
- opn-1: Why does math describe the universe so well, and is that a sign it's code?

If the hook or body repeats the old title's wording (for example "player unplugs", "locally real" as the article's own claim, "Mormon" in the editor's own voice), bring it in line. Quotes and source titles keep their wording.

## Ratings (front-matter rating values and their reason text)

- mnd-2: link rating Strong becomes Moderate; the text says the findings are not evidence of a simulation. Reword the reason to match.
- rel-17: phenomenon rating becomes Established; reason says the traditions exist as described and only the Sirius story about Dogon astronomy is disputed.
- Every rel- page with phenomenon rating Established: make the reason text say plainly that the rating means the teaching exists as described, not that it is true.
- All other ratings stay as they are. Where a writer or checker argued for a different value (gli-12, who-5 and tst-1 link Weak vs None; phl-5 link None vs Chalmers's 25%+ credence; hyb-6 Contested), keep the value and add one sentence to the reason giving the other view and why the rating stands. Use what the page's notes file already records.

## Rating reasons and wording where views conflict

Present both views in plain words, cited from sources the page already lists; don't pick a winner the sources don't pick.

- phl-1: Bostrom's footnote factors multiply out to about 10^34 to 10^37, not his stated 10^33 to 10^36. Keep his figures and add one sentence giving the arithmetic, framed as our arithmetic from his own factors.
- rel-31: the reason says prayer studies "mostly came back empty"; a 2000 review counted 13 of 23 distant-healing trials positive while the largest trials (STEP and others) found no benefit. Give both.
- phy-1: the link reason says the idea "has data against it". It now rests mainly on CUSAC's 45-degree wall run; say that and note the unplugged run's filter-angle problem.
- agn-4: the link reason should say the paper's premise is unproven rather than "its argument fails", unless the cited sources say it fails; give both readings if they differ.
- hya-8: restore the Pioneer Fund grant mention only if the notes record a source that states it with context; if so, state it neutrally with that context and the response, else leave it out and say why in the notes.
- phy-3: wherever the page uses "locally real", say once that source [1] calls the phrase misleading and explain what is actually ruled out.

## AI authorship

A site-wide footer now says every page was researched and written with help from Claude. On pages that discuss Anthropic or its Claude models as evidence (phl-13, tst-1, tst-4, who-8, hyb-6, and any other page in your group that cites Anthropic research), add one plain sentence where that material appears: this page was drafted by a Claude model, so readers should weigh the Anthropic material with that in mind. phl-13's notes record an original disclosure that was dropped; restore its substance.

## Crisis line

phy-17 (quantum immortality, about death) and gli-16 (the "Truman Show" delusion, a psychiatric topic) carry one short line near the end, in the article's voice: "If you're struggling or thinking about ending your life, help is available. In the US, call or text 988. Elsewhere, findahelpline.com lists free services by country." Keep phy-17's existing line if it says the same; make the two match. No other pages.

## Finish

Build and check every changed draft until `clean` (rerun up to 3 times on "source did not open"). Log changes under `## Decisions applied` in each notes file. Report in under 200 words: pages changed, anything you couldn't apply and why.
