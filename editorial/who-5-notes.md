# who-5 notes: Could simulations sit inside simulations, and what happens if someone pulls the plug?

## Editorial change summary
The original opened with its answer, used the stack, the bottom level, priors and "leaf nodes" before explaining them, and split one argument across "for" and "against" panels, a table, misconceptions and a history section. New order: what nesting is, why each level has less computing power (three matching pictures), where most worlds would be (animated tree), Carroll's puzzle, Kipping's odds (new worked picture), why a plug might be pulled (animated picture), whether testing is dangerous, how to behave, table, conclusion. Misconceptions and people were woven into those sections. Films, content kit and rabbit holes moved here. The ten-and-a-hundred example (10 sims each running 10; 111 worlds; 1 in 111; 50.45%) is my own illustration of Kipping's formulas and is labelled as an example on the page.

## Research and accuracy flags
- Kipping, abstract against body. The abstract says the chance we're sims is under 50%. One body sentence reads as if base reality has under 50%. Equation 22 gives Pr(base) = 1/2 + 1/(2(Nsim+1)), which is above 1/2, so the body sentence looks like a slip. The page follows the abstract, equation 22 and Scientific American [4, 5]. The original said it couldn't settle this.
- Kipping's "much the same result" when conditioning on our not having built simulations rests on the abstract ("broadly indifferent"). The section 2.8 algebra was not checked.
- "If every world above the bottom runs several of its own, the last generation is bigger than all the others" is arithmetic for the toy tree. In Kipping's model only a fraction of worlds simulate, and "most" needs p times lambda above 2 (equation 4).
- "We look like a dead end, but that isn't much of a clue" is editorial reasoning, not a source's. Kipping does condition on it; see the change below.
- Barrow's paper carries no date in the copy opened. The year 2007 in the source list is inherited. The page no longer states it in prose.
- Steinhart uses "deeper" for worlds nearer the computer, the opposite of the "further down" used here. The page says "outer" for his levels to avoid a clash. His endless series is shown as conditional, matching rel-26.
- The link rating stays Weak. A case for None exists (the page's own conclusion is that nesting supplies no evidence); the rating was not changed.
- The phenomenon reason says papers "disagree on how deep nesting could go". Steinhart (now cited) is the clearest instance.
- The title's "pulls the plug" and the covers are unchanged.

## Dropped or changed claims
Changed conclusions about the simulation hypothesis:
- Original: matching a bottom-level world is "a mild point in favour of being simulated". Now: it isn't much of a clue, because a real world that never builds such simulations looks the same.
- Link rating reason rewritten. Removed "the result ... shrinks if simulators can cap their sims", which no source shows and which the FAQ cuts against (capping produces more dead-end worlds).

Other changes:
- FAQ "most civilizations would be leaf nodes" now carries the source's "may be" and its condition (simulators cutting off expensive sims). The original stated it flatly.
- Turchin: overload "appears to be the most probable"; page says "judged ... most probable". Kept as a judgment.
- Barrow: the original linked expected glitches and drifting constants to nested simulation. In the paper they come from simulators patching and error-correcting. Fixed. The "higher-order realities" line [11] dropped, since Bostrom already covers nesting.
- Greene's "hanging problem" now says the program never halts only if the nesting goes on without end.
- "Philosophers take the stack seriously": Chalmers "next universe up" [12] dropped. It is about one level above us, not nesting. Source 12 moved below.
- Carroll "doubts it's original" kept. "The last premise" (typicality) is now named, not numbered.
- "A virtual machine" analogy from "In plain words": replaced by Bostrom's own virtual-machine point [1].
- "I found no experiment that tests nesting or shutdown": replaced by "None of these is an experiment" over the table.
- Films [14, 15] moved below with their sources.
- Also dropped: "no independent rerun found" and the replication column (no experiments to rerun); Turchin's "not philosophical speculations" line (repeats Bostrom and Greene); Hanson's fuller list of advice (WHO-8's subject); Carroll's "fake kind of humility" phrase; Bostrom's "increasing over time".
- "Not yet run" test ideas (physical limits on computing; a drop in resolution) were the author's suggestions; moved below. The page states only what a finding of no glitches would and wouldn't show, using Barrow and Harris.
- Greene's dates (received 2017, published 2020), and the list of earlier writers he cites (Bostrom 2002, Cirkovic, Torres): dropped as history not needed; kept below.
- New source 16: Steinhart 2010, fetched with tools/fetch.py (status 200), read in part (the opening sections).

## Cold-reader assessment
"What nesting does to the odds" is the hardest section: it asks the reader to average two cases. The picture does most of the work. "Is it dangerous to test" has Greene's decision argument in one paragraph, which a beginner may find compressed. Steinhart's paragraph introduces a second direction (outward) just after the reader has learned "down".

## Moved from the article
### Content kit
#### 60-second script
Could a simulation run its own simulations? Yes, in theory. Nick Bostrom said so in 2003. [1] But every layer runs on the computer of the layer above, so each has less power to spend. [3, 5]

In 2016 a young audience member put that to David Chalmers at a conference table, and Sean Carroll wrote it up. [3] If every simulated world runs more simulations until it runs out of room, most worlds sit at the bottom. [5] Carroll's twist: the argument would then say we're the bottom level, the one that can't run a simulation. [3]

In 2020 David Kipping turned that into numbers and got about even odds. [4] But the even odds come from assuming even odds. Bostrom called that "rather shaky". [4]

And the plug? Preston Greene argued in 2020 that running such experiments could get us shut down. [6] Two other philosophers replied: "then let's do it". [7]

My read: the stack is a real puzzle, the plug is a guess.

#### Slide outline
1. Title over three nested boxes
2. Bostrom 2003: many levels, and a cost catch [1]
3. The audience question at Banff, August 2016 [3]
4. Compute shrinks with each level [5, 6]
5. Kipping's even odds and the equal-prior objection [4, 5]
6. Bostrom: most worlds are leaf nodes [2]
7. Hanson: how to behave if you might be simulated [9]
8. Greene: termination risk, and the reply [6, 7]
9. What nobody can test
10. Verdict and where it connects

#### Short quotes
> "We probably live in the lowest-level simulation" [3]

> "most civilizations would be leaf nodes of the simulation tree" [2]

> "The invocation of the principle of indifference here is rather shaky" [4]

> "if we do develop a simulation probe, then let's do it" [7]

#### Visual ideas
- The top picture: three nested boxes and shrinking bars. Drawn for this project, so free to use.
- A tree with the base at the top and sims below, leaf nodes greyed. [2, 5]
- A flow chart of Greene's argument and the four replies in [7].
- Still images from the films belong to their studios. Ask before reusing. [14, 15]

### Existing media
I opened no video, podcast or finished documentary for this page. What I read about: the 1999 film The Thirteenth Floor, summarised on Wikipedia. It has three layers, a 1937 simulation inside a 1999 simulation inside a 2024 base world, and a character who realises his own world isn't real and asks whether someone will unplug him. [14] It's a remake of the 1973 West German miniseries World on a Wire, where a character is told that his "real world" is a simulation of the real world, "one level above", and the news unhinges him. [14, 15] I read plot summaries only. I haven't watched either. Media is not evidence.

For articles, Carroll's blog post and the Scientific American piece are the two plain-language accounts I opened; Hanson's essay is the only one on practical advice. [3, 4, 9]

The gap I can see: I didn't find a plain-language piece that puts the nesting limit, the lowest-level argument and the shutdown debate in one place. My search was short, so this may exist.

### Rabbit holes
- Greene's decision-theory result is to believe you're at the bottom and not build sims. Kipping's is that building conscious sims would make you almost certainly simulated. [4, 6] (Editor's note: the paper says "basement level", not bottom, and the two agree that running sims is a sign of being simulated, so the original's "pull against each other" looks mistaken.)
- Our own training worlds run under compute caps and their owners can end them at will, which is a small model of the cap-and-terminate idea. See [WHO-2](who-2-training-worlds.md) and [TST-1](tst-1-ai-noticing.md).
- Kipping's "parous" and "nulliparous" worlds raise a count of observers. See [PHL-1](phl-1-bostrom-multiverse.md) for the counting dispute.
- See WHO-6 in topics/who-runs-it.md on whether simulators are bad people, since Schwitzgebel says cost might favour "small or brief" simulations. [13]
- See AGN-1 in topics/case-against.md for the energy cost of simulating a universe.

### Source access notes
- Bostrom paper, FAQ, Greene, Turchin, Kipping and Braddon-Mitchell read in the cited sections, not end to end. [1, 2, 5, 6, 7, 8]
- Scientific American opened in full; the part on Kipping read, not the later part on physics experiments. [4]
- Chalmers: the excerpt of Reality+ and the 2003 Matrix paper don't discuss stacked layers directly, beyond the "next universe up" line. The book wasn't opened. [12]
- Several philosophy papers on nesting sit behind a 403 on PhilArchive and weren't read.
- Torres on simulation shutdown is known only through Greene and Turchin. [6, 8]
- Schwitzgebel's page came with garbled quote marks, so it isn't quoted. [13]
- Barrow's paper has no date in the copy opened. [11]
- No source puts a number on how deep a stack could go.
- Newest work read: Harris (2024) and the 2025 FAQ. No new experiment and no paper that bounds the depth was found.

### Other
- History: Greene's paper was received in November 2017 and published in Erkenntnis in 2020. [6] It cites earlier remarks on shutdown by Bostrom (2002, existential risk), Cirkovic and Torres. [6]
- Hanson's essay says it was inspired by reading Bostrom's paper. [9]
- Untried test ideas (the original author's, not any source's): check whether physical limits on computing, if ever known, rule out a stack of any depth; look for a drop in resolution of the kind Carroll's argument implies for lower levels [3]; a plug-pull test could only look for what comes before it, such as Turchin's slow fading [8].

## Sources moved here
  12: {title: "The Matrix as Metaphysics", who: David J. Chalmers, year: 2003, url: "https://consc.net/papers/matrix.html", read: part}
  14: {title: "The Thirteenth Floor (Wikipedia)", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/The_Thirteenth_Floor", read: part}
  15: {title: "World on a Wire (Wikipedia)", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/World_on_a_Wire", read: part}

## QC pass
- Kipping's "most realities end up in the last generation" [5]: added the source's condition (simulating worlds run many simulations).
- Schwitzgebel [13]: cost is now one reason for doubting a tomorrow, not the sole premise, as in the source.
- Restored Greene's own "provisional" [6], which had vanished untraced.
- Logged: Turchin's line that glitches are "much more probable" in a terminating simulation [8] is not in the draft; the fading-world sentence carries the point.

## Final pass

- Made the closing Steinhart line conditional, to match rel-26.
- Checked the Carroll paraphrases against the blog post: all come from the post body, not a comment.

## Decisions applied

- Link rating kept at Weak; added one sentence to the reason giving the case for None and why Weak stands.
