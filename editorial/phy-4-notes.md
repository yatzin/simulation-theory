# phy-4 notes: Is the speed of light a computer's speed limit?

## Editorial change summary
The original split one argument across "for" and "against" panels, used relativity, frames and the Planck scale before explaining them, and carried first-person working remarks. New order: the limit, why a grid has one, why relativity's "same for everyone" is the hard part, time dilation, direction tests, shared limit, gamma-ray bursts, discrete non-grid models, misreadings, block universe, conclusion. Verdict, In plain words and Evidence panels were merged into prose. Ten new pictures (phy-4-hero, -moving, -directions, -clock, -orbit, -cavity, -race, -photons, -sprinkle, -now), eight animated (sprinkle and now are stills). The old art docs/phy-4.svg is no longer used by the draft.

Added explanations that are textbook physics or plain reasoning and carry no citation: speed of light in miles and the Sun travel time (93,000,000 / 186,000 = 500 s); the ball-from-a-train thought experiment (60 + 20 = 80 mph); the light clock (3-4-5 triangle, factor 1.25); the toy four-neighbor grid (sqrt(3^2+3^2) = 4.24, /6 = 0.71); the lithium factor 1/sqrt(1-0.338^2) = 1.063; 100 million years = about 3e15 s.

Added from already-cited sources, checked on 2026-12-24 by fetching them again: the accidental oval orbits and launch year of the Galileo satellites [3]; sapphire cylinders, microwaves and 100 s turntable [7]; up to 10 s emission lag assumption [1]; Swiss village setup and the "Earth slower than 0.001 c in that frame" condition [9]; CERN to Gran Sasso, 730 km [10]; Song and Ma's emission-time assumption [16]; the Andromeda example, Penrose's as presented by the Stanford Encyclopedia [4]; Collins and colleagues on many fields giving different speeds [21].

## Research and accuracy flags
- Original body said the 2015 test was an "optical-cavity experiment" and the script said "lasers in spinning cavities". The paper used microwave sapphire oscillators. Corrected in the draft; the moved script below is still wrong.
- Moved script says direction dependence is pinned "to under one part in a quintillion". The result is 9.2 +/- 10.7 parts in 10^19 (95%), so the interval reaches about 2 parts in 10^18. Do not reuse as written.
- Original: Beane's bound "allows a grid spacing as small as about 10^-27 m". The bound is a maximum spacing (b^-1 >= 10^11 GeV). Corrected to "no wider than".
- "A cube-shaped grid would show up first in the quadratic pattern" rests on the O(b^2) terms in Beane's boson dispersion relation; the paper does not discuss gamma-ray timing. Their fermion action also has O(b) terms. A physicist could confirm.
- Original argued neutrinos sharing the limit count against a simulation. A grid ceiling would cap everything too; the draft instead says a grid would not automatically give identical ceilings [21].
- Original: "a run slowing in busy places would look like gravity" sat beside "lag is unnoticeable to those inside". Reconciled: only differences between places could be noticed. The comparison itself has no source.
- "A grid simulator would need a separate rule for expansion" was unsupported; removed.
- The GW170817 comparison is described as a single event; no later event was checked.
- Block universe: "reading it as a recording is an analogy" and "a complete block wouldn't show your choices played no part" are reasoning, not from the source.
- Rating reason said limit and time dilation are measured to parts per billion; gravitational dilation is at parts in 10^5. Reason reworded.

## Dropped or changed claims
- Figures dropped as detail, all from still-cited sources: Fermi's 31 GeV photon, GRB 090510 [15]; OPERA's 90% confidence level [11]; Delva's (0.19 +/- 2.48) x 10^-5, now "a few parts in 100,000" [3]; Bothwell's 7.6 x 10^-21 precision [19]; GRB names.
- Lloyd's estimate [12] moved to these notes with rabbit holes; source 12 left the front matter.
- "Other Gran Sasso experiments reported agreement (search summary only)" dropped from the table.
- "LHAASO's paper has a third version dated 13 February 2026" moved here (the fetched PDF header confirms v3).
- "A top speed... exponentially small leakage" softened to "a tiny, fast-fading trace".
- "Cost argument weakens if the simulator is a quantum computer" reduced to Bostrom's two points [23] and the Jordan result [6].
- "A fine enough grid could hide" and "no 2025-26 paper tests a simulation's handling of relativity" (search claim) moved or folded into the conclusion.
- Rietdijk and Putnam dates kept; "Prior held the other side" kept as the quoted view.
- No rating or overall conclusion changed. The simulation link stays Weak.

## Cold-reader assessment
The grain-energy paragraph (Planck energy, linear and squared patterns, 3.1 sigma) is the densest part. "Lorentz invariance" and the block-universe argument may need a second pass for some readers.

## Moved from the article
### Content kit
### 60-second script

Why can't anything go faster than light? One answer: the universe is a computer, and the speed of light is its clock speed.

It's a neat idea, and it's half right. A game on a grid has a top speed, one cell per tick.

But relativity says the limit is the same for everyone, however fast you move. A grid has a favoured direction. So we looked: lasers in spinning cavities, ions at a third of light speed, gamma rays from exploding stars. Nothing. The best test pins light's direction dependence to under one part in a quintillion. [7]

Does that rule out a simulation? No. A clever one could hide the grid. It means the speed of light isn't evidence for one.

If you were building the world, how would you hide the grid?

#### Slide outline

1. Title over the two cones
2. A grid has a top speed
3. Light and gravity share it
4. Time runs slow near mass and at speed
5. The catch: everyone measures the same c
6. The grid's favoured direction
7. Tests: cavities, ions, satellites, bursts
8. Ways round it: causal sets, update-order rules
9. Popular errors
10. Close: how would you hide the grid?

#### Short quotes

> "gives rise to Lorentz violation at the percent level" [21]

> "We explain why this does not violate special relativity" [8]

> "a formal refutation of the Rietdijk-Putnam-Penrose argument" [4]

> "This new measurement confirms with higher accuracy the revised OPERA result." [11]

> "The numerical values of the seven defining constants have no uncertainty." [25]

#### Visual ideas

- The two cones at the top, redrawn from the sketch.
- A game map with ripples that stop at the same distance every tick. Needs drawing.
- A light clock diagram for time dilation. Needs drawing, and it's standard physics.
- Photos of LHAASO or the OPERA tunnel: check the owners' licences before use.

### Existing media
I haven't watched or listened to any video.

- Bostrom's FAQ on the simulation argument has a short answer on experiments and on why critics who assume a fully detailed simulation miss the point. [23]
- News coverage of OPERA ran in 2011-12. I saw it only in search summaries and used the collaboration's own papers.

Overdone: "the speed limit proves a simulation". Not covered in anything I found: why a relativistic simulation is hard, or what update-order independence gives you.

### Rabbit holes
- The same simulator would have to handle quantum mechanics. See [PHY-1](../topics/physics.md#phy-1) for the measurement problem.
- What a test for a simulator would look like in general: [Could we test whether we're in a simulation?](phy-12-tests.md)
- A finite information budget for a region: see [PHY-13](../topics/physics.md#phy-13) and Lloyd's estimate of at most 10<sup>120</sup> operations on 10<sup>90</sup> bits in the universe so far. [12]
- Planck-scale grain and its tests: [PHY-7](../topics/physics.md#phy-7).
- Cost of a relativistic simulation: Jordan, Lee and Preskill showed a quantum computer can compute scattering in a simple relativistic quantum field theory in polynomial time, where the best known classical method is exponential in the strong-coupling regime. [6] If the simulator were a quantum computer, the cost argument weakens. That's my inference, and Bostrom makes a similar point about a simulator's computers. [23]
- For hypothesis A: a simulation with organisms that change the world needs a running process, not a stored block, so the block universe reading fits a stored run better. That link is my guess, not anyone's finding.

### Source access notes
What I couldn't find, open or settle:

- I didn't open Einstein's 1905 paper, Putnam's or Rietdijk's essays, or Lieb and Robinson's 1972 paper.
- I didn't check the Gran Sasso cross-checks in May 2012 beyond a search summary, nor later improvements on the Salart test.
- The February 2026 Physical Review D paper on high-redshift bursts appeared in a search, but I didn't open it.
- The OPERA 2012 paper v4 shows the fibre problem, but I didn't read it end to end, and I didn't quote the original size of the early arrival.
- I read the Song and Ma papers as preprints (the second's header cites Phys. Lett. B 870, 2025). I haven't seen any independent response.
- I found no paper that sets out an exact-Lorentz simulation of the whole Standard Model. Andersen's graph method and Gorard's model address pieces.
- I didn't check Lloyd's numbers. His own text gives the speed of light a slightly different value from the usual one, which looks like a typo.
- I haven't watched any video.

### Other
- LHAASO's burst paper has a third version dated 13 February 2026 on arXiv, per a search listing. I quote the version the PDF link served. [14]
- Song and Ma also claim a 300 TeV photon seen 4536 seconds after GRB 221009A as evidence for Lorentz violation. [17] Their first paper puts the scale near 3 × 10<sup>17</sup> GeV, far below LHAASO's linear limit of more than 10 Planck energies (about 10<sup>20</sup> GeV). [14, 16] I'd call it unconfirmed.
- I found no 2025-26 paper that tests a simulation's handling of relativity directly. A search turned up only self-published preprints, which I didn't use.

## Sources moved here
  12: {title: "Computational capacity of the universe", who: Seth Lloyd, year: 2001, url: "https://arxiv.org/pdf/quant-ph/0110141", read: part}

## QC pass

- Song and Ma [16]: earlier emission of high-energy photons was described as their assumption; the paper presents it as a result of the fit. Sentence corrected (supersedes "Song and Ma's emission-time assumption" above).
