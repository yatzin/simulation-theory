# opn-5 notes: Could a universe be cheap enough to simulate?

## Editorial change summary

The original was a 14-section form. Its argument depended on terms it never explained (bits, operations, world model), put the verdict before the evidence, and buried the main disagreement (what exactly is being priced).

New order: what a simulation costs; Vazza's three cases; Bostrom's render-on-demand answer; whether a machine can learn a world (Othello, DreamerV3); playable worlds (GameNGen, Genie); where they fail; what a cheap fake still pays for; tests; table; conclusion.

Explanations added: bits, operations, powers of ten, why finer detail costs more, the neutrino resolution limit, the Othello rules, how a frame-by-frame world runs, and why viewers must agree. Five body pictures are new (two animated). The hero picture is unchanged; only its caption was reworded. The ratings are unchanged; both reason texts were rewritten.

All 23 sources were re-fetched into scratch on 2026-12-24 to check claims (nothing added to the source log). Quoted phrases were matched against the fetched text.

## Research and accuracy flags

- Genie consistency figures don't line up. Google's Genie 3 post says "a few minutes" (and "several minutes"), with visual memory of about one minute [12]. TechCrunch says Genie 4 manages up to two minutes, "double its predecessor's limit" [13]. The article states both and calls them rough. DeepMind's own Genie 4 page would settle it (it returned 404).
- Vazza gives 3.0 x 10^59 erg for full-resolution Earth in Table 1 and 2.55 x 10^59 in equation 13. The article uses neither number. The conclusion is unaffected.
- Vazza section 4.2 (coarser time steps): the extracted text gives the computing time as "40 −104s", probably 40 to 10^4 s. The article says only "far slower than real time". Check the typeset PDF.
- Bostrom's 10^33 to 10^36 operations for human history: the multiplication shown under it in the paper (100 billion people x 50 years x 30 million seconds x 10^14 to 10^17) comes out about ten times higher than the stated range. The article quotes the stated range. The gap to Vazza's figure is unaffected.
- Comparing Bostrom's operations with Vazza's bit-operations is rough: different units of work and different targets. The article says only "dozens of orders of magnitude" (10^82 against 10^36 at most is about 46).
- "Trillions of times smaller than an atom" is arithmetic from Vazza's 1.2 x 10^-21 cm and the textbook atom size of about 10^-8 cm (about 8 trillion). No source in the list gives the atom size.
- "Halve the size... several times more things to store" is general reasoning. Under Vazza's holographic count the factor is four (area), in ordinary three-dimensional storage eight.
- Front matter source 19 lists "who: arXiv authors". The abstract page shows Yutao Li, Chen Wang, Wangmeng Zuo and Hui Li. Left unchanged in front matter; the table says "Yutao Li and others".
- The Substack post [4] dates the commentary 2025; the journal page says April 2026. The article uses 2026.
- The phenomenon rating "Established" covers AI world models; the title question itself is open. Consider whether the rating label reads that way to a newcomer.
- The claim that none of the cited work has run the three proposed tests covers only the sources listed here, not the wider literature. Physicists already compare some constants measured in the lab and in distant spectra.

## Dropped or changed claims

Accuracy ledger result. Conclusions that changed materially, including about the simulation hypothesis:

- "Either way, Vazza's full-detail bill still gets paid, once, by someone" is removed. A world to copy costs no computation, and DOOM's source was a program, not a full-detail world [14]. The article now says only that a learned simulator needs a source and that the AI results don't say what it is or what it costs.
- "The gap is about 10^63" (pixel output against Vazza's operations) is moved below. It compares operations with uncompressed screen data, so it isn't a floor on anything, and it leaves out the brains Bostrom calls the main cost. Replaced in the article by Bostrom's 10^33 to 10^36 estimate [6].
- "Hosts with different physics are 'outside of what is scientifically testable'" was wrong. Vazza applies that phrase to entirely different laws or dimensions; for different constants he ran a Monte Carlo and found workable combinations [1]. Corrected.
- "Vazza's own paper leaves the door open" overstated footnote 4. The fake-data concession sits inside the already impossible planet-sized case. The footnote is no longer presented as a concession on cost.

Other changes:

- "Genie 4's team says 'details and objects can drift...'": the words are TechCrunch's summary of what the team acknowledged, not a direct team quote [13]. Attribution corrected.
- "Edge and Brown call that an assertion" cited [3, 4]; only the blog post says it, so it now cites [4].
- "Genie 3 can't pass a physics lab [15, 18]": neither source tests Genie 3. Dropped.
- "Fakes most people can't tell from the real thing for a few seconds": the evidence is 10 raters on DOOM clips [14]. Now stated that way, with the 58 to 60 percent figures.
- "Those need far less than that" [12, 14]: neither source compares cost with Vazza. Dropped from the opening.
- "Genie-style models learn from existing footage" was uncited and the Genie 3 post doesn't say. Dropped.
- "Genie 4 adds mid-run edits to weather and camera" as new: Genie 3 already had promptable events including weather [12]. Now "freer changes".
- Example "lab constants against distant spectra" as measurements never compared: such comparisons are made. Example dropped, idea kept.
- Table "Replicated?" entries made plainer. "Human raters near chance" now "hard to tell from the game".
- Vazza's side details (Jupiter computer, accretion temperature, Hawking radiation) are not used.
- Phenomenon reason: "from sequences or video ... for a minute or two" is now "game moves or recorded play ... a few minutes at most"; "solid physics" is now "peer-reviewed physics".
- Link reason: "take the sting out of the 'too expensive' objection" is now "would avoid the biggest cost estimates".
- "Lloyd's ceiling ... 10^90 bits" now says the bits are those in matter [7].
- Commentary publication fees crowdfunded and reviewer Christian Wüthrich [3]: moved below.

Added from already-listed sources (new to the article): Bostrom's brain-cost estimate, computers needing continuous tracking, and editing or rewinding [6]; patching inconsistencies [5]; Vazza's three cases in detail, neutrino limit, parallel and coarse-time-step checks, different constants [1]; Edge and Brown "likely correct" and local coherence [4]; Othello 5.17% [9]; GameNGen rater figures and three-second memory [14]; Genie 3 multi-character limit and release group [12]; blue-ball example [15].

## Cold-reader assessment

- "The price of computing everything" is the densest section: three cases, powers of ten and a black hole computer.
- The neutrino paragraph asks the reader to accept that higher energy means finer detail without explaining why.
- "By examining the network's internal signals" skips how probes work.
- The relation between Bostrom's three-part argument and the cost question is only linked, not explained.

## Moved from the article

### Content kit

#### 60-second script

Could a universe be cheap enough to simulate?

In 2025 an astrophysicist priced it. Even a low-resolution Earth, he found, needs about ten to the thirty-one operations on every bit for each simulated second. [1]

But that assumes you compute everything. The philosopher who started this debate says you don't. [6] You only need what the people inside can check.

AI now does exactly that. A model trained on DOOM replays the game at 20 frames per second, and raters can barely tell short clips from the real thing. [14] Google's Genie 3 builds worlds you can walk through. [12]

Then the catch. They drift after a minute or two. [13] They break physics outside what they've seen. [15] And they were trained on a real world to begin with. [14]

So cheap fakes exist. Whether a fake could survive every physicist in the world, at once, for thirteen billion years, is the part nobody has priced.

(Editor's note: "trained on a real world" is wrong for DOOM; fix before use.)

#### Slide outline

1. Title over a field of dots with one lit frame
2. Vazza's three cases and Table 1 [1]
3. The cost of the cheapest case: 10^31 operations per bit [1]
4. Bostrom's reply: render what is observed [5, 6]
5. Othello-GPT: a board nobody told it about [9]
6. The board is linear [10]
7. Dreamer and imagination [11]
8. GameNGen: DOOM from a diffusion model [14]
9. Genie 3, then Genie 4 [12, 13]
10. Where they fail: drift, physics, detours [13, 15, 16]
11. My 63-orders-of-magnitude comparison, and why it's only a floor [My reasoning]
12. What the cost objection looks like now

#### Short quotes

> "Simulating the entire universe down to the quantum level is obviously infeasible, unless radically new physics is discovered." [6]

> "Critiques based on the assumption that a simulation would have to be fully comprehensive (e.g. Vazza (2025)) thus miss the point." [5]

> "Only universes with very different physical properties can produce some version of this Universe as a simulation." [1]

> "retaining consistency for a few minutes at a resolution of 720p" [12]

> "Details and objects can drift the longer a simulation runs" [13]

> "far less coherent than they appear" [16]

> "A falling ball can look convincing even when it accelerates at the wrong rate." [18]

### Existing media

I opened no books, films or videos for this page. Genie 3 has demo videos on its post, which I didn't watch. [12] I haven't looked for popular coverage of Vazza's paper beyond finding that it exists. The gap I'd expect is a plain-language piece that puts a world model's observer-only budget next to Vazza's numbers, and I didn't find one.

### Rabbit holes

- Vazza notes the cosmic web's statistical history may compress to about 10^16 bits, against 10^124 for the holographic count. [1] How far that kind of compression goes for finer scales is the key unknown.
- Lloyd's ceiling counts what the real universe has done in total. Vazza's argument is about the rate a host would need. They are different limits. [1, 7]
- The cost looks different from the other direction. Genie 4 runs a language model alongside the world model to plan and check frames, which hints at hybrids. [13] See [OPN-6](../topics/new-themes.md#opn-6) for the idea that the base layer is itself a network.
- A model that renders only what's seen resembles the game-engine tricks in [OPN-4](../topics/new-themes.md#opn-4), where quantum mechanics is the awkward case.
- See [AGN-2](../topics/case-against.md#agn-2) for Lloyd's capacity, [AGN-13](../topics/case-against.md#agn-13) for the consciousness objection that Bostrom's observer-only budget leans on, and [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md) for models behind agents.

### Source access notes

- The Frontiers page for Vazza's paper is a PDF where several words run together, so I read it carefully but copied no quotes from the run-together passages. The table gives 3.0 × 10^59 erg for full-resolution Earth, and the text (equation 13) gives 2.55 × 10^59. I can't tell which the author intended. The conclusion is unaffected. [1]
- I read only the abstract of Vazza's arXiv version. [2]
- A TechSpot report on Project Genie's consistency and DeepMind's own Genie 4 page didn't open (a network error and a 404). The Genie 4 figures come from one TechCrunch article, which quotes the team. I couldn't compare them with DeepMind's own wording. [13]
- I read the Edge and Brown Substack post up to its closing sections and didn't reach the end. [4]
- I read the abstract of the Beane paper and not its body. The bound is as the abstract states it. [8]
- Bostrom's FAQ and 2003 paper I read in the sections on computation, not in full. [5, 6]
- The DreamerV3, Othello and GameNGen papers were read in part, mainly the abstracts, introductions and the sections quoted. [9, 10, 11, 14]
- Every 2026 preprint (items 17 to 23) is an abstract only, and none has been checked against the full paper.
- I found no published compute or energy figure for Genie 3 or Genie 4. The 63 orders of magnitude are my arithmetic on output rate, not on cost.
- I found no source that tests whether a lazy, shared-world simulation stays consistent for a large number of independent observers. That test is my suggestion.
- I didn't check GWM Worlds 2 from Runway or other newer world models, which TechCrunch mentions. [13]

(Editor's note: the abstract pages for [20] and [21] show acceptance at a NeurIPS workshop and ICLR 2026, so "preprint" no longer fits them.)

### Other

#### Visual ideas

- The top picture: hollow dots everywhere, solid dots only in a lit frame. Drawn for this project, so free to use.
- Two bars on a log scale, 10^82 against 10^19, labelled as my arithmetic. Needs drawing.
- A Manhattan map with impossible flyovers beside the real one, from Vafa's figure [16]. Needs drawing; the paper's figures belong to the authors.
- Genie and GameNGen frames belong to the companies and authors. Ask before reusing.

#### The pixel comparison (from "What the numbers look like when only observers are served (my arithmetic)")

Vazza's cheapest case, a low-resolution Earth, holds 1.65 × 10^51 bits and needs about 10^31 operations on every bit to cover one second. [1] That's roughly 1.65 × 10^82 bit-operations for one simulated second (my multiplication of his two figures).

A viewer's display at Genie 3's settings is 1280 × 720 pixels at 24 frames per second. Assuming 24 bits per pixel uncompressed, that's about 5.3 × 10^8 bits per second. [12; my arithmetic and assumption] For eight billion viewers at once (my round figure) that's about 4 × 10^18 bits per second. The gap is about 10^63.

That comparison is a floor on what has to be produced, not a compute cost. I found no published compute figure for Genie 3 in the post I read, and the real cost of a world consistent among billions of viewers is the unknown. [12; My reasoning.] Still, 63 orders of magnitude is a large margin for the argument to spend.

#### Commentary publication details

They paid the publication fees from a public crowdfunding campaign, and a reviewer was Christian Wüthrich. [3]

## Sources moved here

None.

## QC pass

- 'The inside of the Earth can be left out' narrowed to the fine structure deep inside: Bostrom says the microscopic structure of the inside of the Earth [6].
- Phenomenon reason: no longer implies the few-minute worlds (Genie) are known to be trained on recorded play; Google's post doesn't say.
- Source 19 'who' changed from 'arXiv authors' to the names given in the research flags above.
- DreamerV3 detail 'over 150 tasks with one configuration' [11] (old table) dropped as detail; not previously logged.
