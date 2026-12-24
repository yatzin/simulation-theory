# phy-12 notes: Could we test whether we're in a simulation?

## Editorial change summary
The original was 14 form sections that repeated the same two tests several times and used the double slit, entanglement and Lorentz invariance before explaining them. New order: why a test needs a guess, the grid and cosmic rays, light timing, the render-on-demand test (waves and interference, Campbell's proposal, why the screen alone shows no stripes), CUSAC's runs and older experiments, desk arguments, whether a test could say yes, conclusion with table. Added plain explanations of interference, polarization tags and the two complementary stripe groups. Ten new pictures; `phy-12.svg` is no longer used. Link reason reworded to remove "I found". Title and ratings unchanged; both look right.

## Research and accuracy flags
- **Most serious: CUSAC's unplugged data file contradicts its diagram.** `6.2_unplugged---Feuille-1-1.csv` records "Polarisation P1" as 89.88 on every row; the diagram on experiment 7 shows P1 at 45 degrees. At 90 degrees the filter would pass only one slit's light, so no theory would predict stripes and the run would test nothing. The wall file records 44.88. It may be swapped or mislabeled columns (the graph titles say "P2 = 90deg"). Only CUSAC can settle it. The article says this.
- **Other pages rely on that run.** `drafts/phy-1-double-slit.md` (body, conclusion and link reason: "data against it"), `docs/phy-1-double-slit.md` and `topics/physics.md` (PHY-12) cite the unplugged run with no caveat. The wall run and Yu and Nikolić still support the conclusion, but phy-1 should be checked.
- Wall file: the D2 column reads about 175 counts per second although the idler is said to be blocked. It is consistent with background light or dark counts (D1 is only about 200 per second), but the page doesn't say.
- Experiment 6 data files: the header lists D1, D2, coincidences, but the numbers are in a different order (the middle column is the coincidences). The left graph in `phy-12-result.svg` uses that column of the 45-degree file; it matches the site's plotted rate and shape.
- CUSAC's experiment 7 runs have low screen rates with a large flat background. No formal fit for fringes was done; "no stripes" rests on the smooth averaged curves and the site's own statement.
- The match between CUSAC's runs and Campbell's prediction is this page's inference. CUSAC's pages don't mention it. The wall case is not in the 2017 paper; the article says so and presents it as reasoning.
- Reading Yu and Nikolić's cases as bearing on Campbell is also this page's inference (their paper predates his). Their examples were read only in their summary, not in the original experiments.
- "No search for the cube pattern" (original) rests on a short search. The article now says only that the cube pattern would need its own search.
- The cube-versus-dipole and quadrupole argument is geometry plus the Auger abstract; no source states it.
- "Lopsided odds" and "a message would be harder to explain away" are judgment, not sourced.
- "Published in the International Journal of Quantum Foundations" (My Big TOE page) is available for the Campbell paper but not used in the article.
- Bostrom's FAQ was cited for Greene's argument; Greene's paper was not opened.

## Dropped or changed claims
- **Conclusion changed materially:** "one of them now has lab data against it" is now "counts against it" with four limits (website only, not aimed at the prediction, different apparatus, filter mismatch). Older experiments are presented as the other support. The link rating (None) is unchanged.
- "Factor of about 100 million" between the cosmic ray limit and the Planck length: 10^-27 / 1.6x10^-35 is about 6x10^7. Now "tens of millions of times".
- Rough comparison of LHAASO's quadratic limit with Beane's cosmic ray limit (6x10^-8 x 1.22x10^19 GeV = about 7x10^11 GeV against 10^11 GeV): dropped. The two measure different effects and no source converts one into the other.
- "I downloaded its raw file ... the unplugged channel reads zero throughout": kept as the smooth rise and fall; the zero channel is true (D2 and coincidences are 0 on every row).
- Bostrom "expects" simulators to fill in detail: now "might do something similar", following the FAQ's "could".
- "Bostrom calls a uniform grid ... wildly wasteful" [18]: replaced by the shorter "simulators could use cleverer methods". Exact wording: "it would seem wildly computationally profligate to base a simulation on a uniformly spaced lattice grid covering the entire observable universe!"
- Beane quote "in principle there always remains the possibility for the simulated to discover the simulators." [1], and the assumption behind it (a finite simulator needs a grid spacing above zero): removed from the article to keep the grid section short.
- Vopson's "law of infodynamics" framing: moved to notes; the article links to phy-14.
- EeV definition: dropped with the unit.
- Auger "Replicated: dipole reported earlier" and other replication column entries: table now says what kind of work each row is. None of the rows is an independent replication of another.
- "CUSAC's own pages now teach why the unplugged detector changes nothing; CUSAC has moved on to AI and video games and says new tools are available" [3, 4]: moved below.
- The pointer to "hypothesis A" (the reader's own project notes): moved below.

## Cold-reader assessment
The hardest stretch is "Why ordinary physics expects no stripes": tags, erasing and sorting arrive close together. The sum picture carries most of it. "Grows with the square of the energy" may stop a reader without math; the point (harder to catch) still comes through. Lorentz invariance is named once and not needed again beyond the sentence after it.

## Moved from the article
### Content kit
### 60-second script

Can you prove you're in a simulation? People have tried to work out how.

Idea one: look for the pixels. If space is a grid, the fastest particles from space should arrive in a cube-shaped pattern. Nobody has seen one, and I found nobody who has properly looked. [1]

Idea two: catch the game not rendering. Fire light at two slits, put a detector on it, then unplug the detector. If the universe only bothers when someone can know, stripes should come back. [2]

A group funded by the idea's own backers has posted the data. No stripes. [3]

Does that mean we're not simulated? No. It means that if we are, it doesn't cut that corner.

What corner would you cut?

### Slide outline

1. Title over the two graphs
2. A test needs a guess about the simulator
3. Guess one: it uses a grid
4. What a grid would do to cosmic rays
5. Guess two: it only draws what's seen
6. The unplugged detector, predicted
7. The unplugged detector, measured
8. Light from exploding stars: still on time
9. Why "no" never closes the question
10. Close: what corner would you cut?

### Short quotes

> "D0 should display the wave pattern if the experiment is successful." [2]

> "Blocking the idler or unplugging the detector doesn't change the physics" [3]

> "Contrary to what is often stated, a fundamental spacetime discreteness need not contradict Lorentz invariance." [13]

> "gives rise to Lorentz violation at the percent level" [12]

Note: the script and slides predate the filter mismatch found in the unplugged data file. Revise before use.

### Visual ideas

- The two graphs at the top. The lower one is plotted from CUSAC's published counts; the pages carry a Creative Commons non-commercial mark, so check the licence before using anything from them in paid work. [3] (The same applies to `phy-12-result.svg`.)
- A sky map with an imaginary cube pattern, clearly labelled as imaginary. (Drawn as `phy-12-cube.svg`.)
- A game camera showing a half-drawn room behind the player. Needs drawing.
- Photos of the CUSAC bench belong to CUSAC. [5]

### Existing media
I haven't watched or listened to any of the video.

- Campbell's videos explaining each of the five experiments, linked from the *My Big TOE* site. They're the case from its author. [6]
- CUSAC's *Testing Reality* has photos of the bench, raw data and animations. It's a good primer on the double slit whatever you think of the theory. [3, 5]
- Vopson's article, first published in The Conversation, pitches a new "law of infodynamics" as support for a simulation. [20]
- Vazza's paper points to the 2016 Isaac Asimov Memorial Debate, a panel of physicists on this question. [16]

Overdone: the double slit told as "looking changes reality". Not covered in anything I came across: the unplugged detector result, which would make a short, concrete video.

### Rabbit holes
- Should anyone run these? Bostrom's FAQ points to Preston Greene's argument that a decisive test risks getting a simulation switched off. See [WHO-9](../topics/who-runs-it.md#who-9). [18]
- The quantum eraser on its own terms. See [PHY-1](../topics/physics.md#phy-1) and [PHY-2](../topics/physics.md#phy-2).
- A cap on information per region of space. See [PHY-13](../topics/physics.md#phy-13).
- Vopson's information mass. See [PHY-14](../topics/physics.md#phy-14).
- The argument that doesn't need any experiment: [Are we living in a simulation?](phl-1-bostrom-multiverse.md)
- For your two hypotheses: a grid test says nothing about who is doing the thinking. Campbell's version does give observers a special job, which is close in spirit to [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md), and it's the version with data against it. That comparison is mine.

### Source access notes
What I couldn't find, open or settle:

- No journal paper reporting the Campbell experiments. The results are a website, plus one second-hand report of a personal message.
- I don't know how the Cal Poly Pomona work relates to the Montréal tests, or which lab produced the files on Testing Reality.
- I couldn't tell when Testing Reality went online. The Psi Encyclopedia entry, updated September 2026, already cites it.
- I found no search of cosmic ray directions for a cubic grid. A short search can't show none exists.
- Vopson's AIP Advances papers and the University of Portsmouth research records wouldn't open (error 403). I used Vopson's own article and a news report.
- The Science Advances version of Ringel and Kovrizhin wouldn't open (403). I read the authors' arXiv abstract.
- The Oxford news story on that paper and a 2024 report on Campbell's experiments also returned 403.
- I didn't check Vazza's energy figures.

### Other
- The funder's own site teaches readers, step by step with lab data, why the unplugged detector changes nothing. [3] CUSAC has moved on to other projects, including AI and video games, and says new tools are available to expand the testing. [4]
- The paper admits the odd position: a simulator might well use something cleverer, but this is the method physicists know how to analyse. [1]

## Sources moved here
None

## QC pass
- Collins spill-over changed from "a few percent" to "about a percent" (the paper says percent level).
- Filter discrepancy re-checked against the live site: diagram P1 = 45 and P2 = 90; unplugged file P1 = 89.88, P2 = -0.4; wall file P1 = 44.88, P2 = -0.4. The article's wording stands. The P2 column also disagrees with the diagram in both files, which points to labeling or column trouble; P2 does not affect the screen counts in these two runs.

## Final pass
- Spelling: 2 fixes to US forms.
