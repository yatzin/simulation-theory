# opn-4 notes: Do games cut corners to save computing, and does physics show the same shortcuts?

## Editorial change summary
- Original problems: verdict came before any background; "for and against" panels mixed eight unrelated topics; terms (level of detail, chaos, shadowing, lattice, spectral gap, Turing complete) used before being explained; first-person working remarks throughout; table full of jargon.
- New order: how games save work, ticks and floating point, why look in physics, looking for the clues (grid, center, quantum), chaos, shadowing and low precision, simple rules, spectral gap, energy cost, what would count, conclusion.
- Explanations added: floating-point spacing (Godot table values), Lorenz's own account, cosmic-ray cutoff and its ordinary explanation (from Beane's paper), unit conversion for the lattice bound, how the spectral-gap proof uses the halting problem, a concrete "defender's" version of lazy quantum computing and why it isn't evidence.
- "What people get wrong" and "People and story" woven into the sections they belong to.
- New pictures: opn-4-hero, -lod (animated), -float (animated), -grid, -lorenz (animated, computed with the Lorenz 1963 equations, T=36, y=z=1), -shadow (animated, drawn), -rule110 (animated, computed), -life (animated, computed), -gap. The old docs/opn-4.svg is no longer used by the draft.

## Research and accuracy flags
- Original said the direct test of a grid "came back empty". The sources show no search for the anisotropy signature; Beane et al. derive a bound from the existing cutoff and propose the signature. Hook, rating reason and text now say limit, not null result. Whether anyone has since run the anisotropy test is unchecked (Pierre Auger arrival-direction papers would settle it).
- Original attributed the shadowing lemma to Hammel, Yorke and Grebogi (1988), and said they "argued" numerical orbits represent true ones. The cited Wikipedia page states the lemma from Katok and Hasselblatt and cites the 1988 paper only for the informal statement. The draft gives just the paper's title. The paper didn't open (403). Topic entry AGN-9 has the same attribution.
- Original presented the three-body divergence as an effect of finite digits. The paper attributes it to discretization (time step) and round-off together. Corrected.
- Original quoted the spectral-gap sentence as "the UCL release puts it as". It's a direct quote from Toby Cubitt inside the release. Corrected.
- Original said Lorenz typed a rounded number "to save time". The source's shortcut was restarting from the middle of a run. Corrected.
- Lorenz's quote is Lorenz's text as reproduced on Wikipedia; the original publication wasn't opened or identified.
- "Physics has no known center, and no one has reported measurements getting coarser with distance" is uncited, as in the original. It's a claim of absence.
- The quantum paragraphs (lossy level of detail vs interference) are uncited reasoning, as in the original; they rest on phy-1.
- Beane's bound assumes unimproved Wilson fermions on a cubic lattice; the paper says other discretizations weaken the g-2 and alpha bounds. The arXiv version read is v2 (2012).
- Paxton et al. results are "in our applications"; three models, one group.
- Vazza read in part; the estimate relies on the holographic principle and information-energy arguments the draft doesn't detail.
- Ratings: kept. "Established" rates the engine and maths facts, not any physics shortcut; a reader may misread the ratings box, though the reason text says so.

## Dropped or changed claims
Changed:
- Link rating reason rewritten: "physics can host computers" softened to "some physical models can act as computers"; "the one direct test of a grid came back empty" replaced with "Cosmic-ray data limit how coarse a grid could be, and no grid has been found". This softens a conclusion about the simulation hypothesis; the rating itself is unchanged.
- "Nearby starting points move apart exponentially" [6]: now "typically exponential ... until as large as the system allows" (SEP's own qualification).
- "Finite digits really do change individual outcomes" [9]: now both step size and rounding.
- "A rounded-off weather model can also give good long-run statistics" [10]: now the three models actually tested.
- Shadowing [8]: now states the "small enough errors" condition.
- Rule 110 [14, 15]: added the infinite row and repeating background conditions.
- Far Lands [5]: unchanged in substance.
- "Quantum mechanics is exact" / "undetailed until measured language": restated without "exact".
- "Physics, as far as anyone has measured, doesn't reduce anything": replaced by the narrower interference argument.
Dropped from the article (moved here):
- Short quote list; the inline LOD quote "is often unnoticed because of the small effect..." [3] and Fiedler's "the simulation will appear to slow down under heavy load" [2] and Godot's "Precision is the greatest..." [1] are paraphrased in the draft with the same citations.
- Godot docs version 4.8, "no 2025-26 search found", Paxton follow-up (search summary only), "Replicated?" and "Size" columns, "standard reference" remark about Fiedler, the hypothesis-A idea.
- "Muon g-2" and "other numbers" from the Beane table row (weaker bounds, not needed).
- "One-line cellular automaton" wording and Cubitt's Nature publication [12] (venue only).

## Cold-reader assessment
- The GeV units paragraph is the hardest; the conversion helps but a reader may skim it.
- "Hyperbolic" is named but not really explained; doing so would need a source not opened.
- "Uncomputably large" may puzzle some readers.
- Picture animations start blank or partial and build; with motion off they show the final state.

## Moved from the article
### Content kit
Note: the script and quotes below predate the accuracy changes above ("cheat has turned up", grid wording) and should be revised before use.

### 60-second script

Video games cheat to save computing. Faraway mountains are flat cardboard. Things behind you aren't drawn. The physics runs on a fixed tick. And far from the map's centre the numbers get sloppy and objects start to shake.

Does physics cheat the same way? We looked for the fingerprints. A grid in space would show up in the highest-energy cosmic rays. It hasn't. Chaos does make rounding errors blow up, but a rounded run can still follow a true one. And yes, tiny rule sets like Rule 110 are real computers. That proves computing is cheap, not that we're being computed.

The honest score: the game tricks are real, the maths is real, and no cheat has turned up in the universe. If you were building a world, which corner would you cut first?

### Slide outline

1. Title over the camera cone and the drifting lines
2. What games cut: detail, hidden objects, ticks
3. What goes wrong far from the origin
4. Chaos: Lorenz and the rounded number
5. Shadowing: a rounded run can still be real
6. Accidental computers: Rule 110 and Life
7. Undecidable physics
8. What a cheat in physics would look like
9. Popular errors
10. Close: which corner would you cut?

### Short quotes

> "is often unnoticed because of the small effect on object appearance when distant or moving fast." [3]

> "Precision is the greatest when the value is close to 0.0" [1]

> "the simulation will appear to slow down under heavy load" [2]

> "on average at least half of the conventional simulations diverge from the converged solution" [9]

> "a general method to determine whether matter described by quantum mechanics has a spectral gap, or not, cannot exist" [12]

### Visual ideas

- The two-panel picture at the top, redrawn from the sketch.
- A game scene with three zones: full detail, coarse, not drawn. Needs drawing.
- Two lines starting 0.506 and 0.506127 apart and then splitting. Needs drawing; the Lorenz system is standard maths.
- Rule 110 and Life patterns are easy to render yourself. Check Wikipedia image licences before reusing theirs.

### Existing media
I haven't watched or listened to any video for this page.

- Fiedler's article is a good plain-language read on why games use fixed ticks. [2]
- The UCL press release on the spectral-gap result is the easiest way into it. [12]
- Godot's documentation page is a clear explanation of float precision for non-programmers. [1]

Overdone: "we're in a simulation because games work this way". Not covered in anything I found: what the game comparison would predict that physics could contradict, and how little chaos has to do with whether anything is simulated.

### Rabbit holes
- Does "unobserved means undetailed" survive quantum interference: [Could we see light behave as if it were rendered on observation?](phy-1-double-slit.md)
- The top speed as a tick rate: [Is the speed of light a computer's speed limit?](phy-4-speed-of-light.md)
- The wider "universe as computation" family: [Is the universe made of information or computation?](phy-10-digital-physics.md)
- A general guide to testing for a simulator: [Could we test whether we're in a simulation?](phy-12-tests.md)
- Learned world models that stay consistent for only a few minutes behave a bit like a level-of-detail world: [Can AI learn a world?](opn-5-learned-worlds.md)
- The original entries: [OPN-4](../topics/new-themes.md#opn-4), [OPN-14](../topics/new-themes.md#opn-14) and [AGN-9](../topics/case-against.md#agn-9).
- For hypothesis A: a world that only needs detail near its organisms would be cheap to run. That's my idea, and nobody I read has argued it.

### Source access notes
What I couldn't find, open or settle:

- I didn't open Lorenz's 1963 paper (the journal page returned nothing readable), the Hammel, Yorke and Grebogi paper (403), or Feynman's "Simulating Physics with Computers" (the publisher blocked the request).
- The Chandramoorthy and Wang paper on non-physical shadowing and a 2022 follow-up on stochastic rounding did not open, so claims about them aren't made.
- I read Cook's paper and Cubitt's papers only in part, and didn't check the proofs.
- I didn't read Vazza's full energy calculations or any response to them.
- Wikipedia is the source for Lorenz's 1961 story, the shadowing lemma's wording, culling, level of detail, Life and Rule 110 history. Treat those as secondary.
- Beane's paper was read in part, and I haven't checked whether anyone has run the proposed cosmic-ray test.
- I haven't watched any video.

### Other
Original study table:

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Lorenz, as told in [7] | 1961 | Weather model restarted from a rounded printout | One model run | Rounding 0.506127 to 0.506 gave a completely different forecast | Became the founding example of chaos |
| Boekholt and Portegies Zwart [9] | 2014 | Three-body star systems, double precision against arbitrary precision | An ensemble of runs (count not recorded) | At least half of the ordinary runs diverge from the converged solution, though the ensemble statistics held up | Single group |
| Paxton and others [10] | 2021 | Lorenz system, shallow water and a simplified climate model at low precision | Three models | Single precision more than enough, half often enough, long-run statistics kept | Same group continued the work (search summary only) |
| Cook [14] | 2004 | Proof that Rule 110 is universal | Mathematical proof | Rule 110 can run any program | Described as proven in [15] |
| Cubitt, Perez-Garcia and Wolf [11, 12] | 2015 | Proof for 2D lattice Hamiltonians | Mathematical proof | No algorithm decides whether the gap exists | Extended to 1D by Bausch and others [13] |
| Beane, Davoudi and Savage [17] | 2012 | Compare a cubic-lattice universe with data | Cosmic-ray spectrum, muon g-2, other numbers | Inverse lattice spacing above about 10<sup>11</sup> GeV | Not repeated that I found |
| Vazza [18] | 2025 | Energy cost of simulating the universe or Earth | Three scenarios | Costs are impossible for a host with our physics | One paper, no reply seen |

The shadowing lemma itself is from Hammel, Yorke and Grebogi in 1988. I know it from Wikipedia's summary and didn't open the paper. [8]

Newer than the topic entry:

- Vazza's 2025 paper is the most direct recent attempt to put numbers on the cost of simulating a universe. [18]
- Godot's current docs (4.8) still say double-precision builds or origin shifting are the fixes for large worlds. [1]
- I found no 2025-26 paper in the sources I opened that searched real physics data for a game-style signature such as distance-dependent precision loss.

The original article's topic links: [OPN-4](../topics/new-themes.md#opn-4), [OPN-14](../topics/new-themes.md#opn-14), [AGN-9](../topics/case-against.md#agn-9).

## Sources moved here
None

## QC pass

- Removed 'the studies behind this page' and five pointer sentences ('has its own page', 'another page follows'); links kept inside sentences about the subject.
- No vanished cited claims, citation errors or picture-label scope problems found.

## Final pass
- US spelling fixes: 1. No consistency changes.
