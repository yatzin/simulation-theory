# agn-5 notes: Do maths results show physics can't be fully computed or put on a grid?

## Editorial change summary
The original sorted three results into the 14-section form, used terms (Turing machine, spectral gap, chiral, lattice) before or without explaining them, and argued each result three or four times. New order: what computing physics means, the halting problem, the energy gap, the gap theorem, why finite simulations mislead, could nature outrun a computer, why a grid doubles particles, ways round, simulation link, tests, what is settled. Added plain explanations of the halting proof, gapped and gapless, handedness, why grid momentum loops, and why the curve must cross zero twice. Seven new pictures (the old agn-5.svg is no longer used). The "What people get wrong" rows are woven into the text; the studies table is rebuilt at the end, oldest first.

## Research and accuracy flags
- "So the undecidability isn't hiding in a contrived or fragile corner of the family" (original). The UCL release [19] calls the models artificial and the SEP [6] quotes the Nature paper saying extension to natural models is undetermined. The article now says the models are artificial; robustness under small perturbations is kept, stated narrowly.
- The original's test "whether an undecidable model's finite-size behaviour appears in a real material ... quantum Hall systems" merges two things. The paper [1] suggests quantum Hall systems for its uncomputable phase diagrams, not the size-driven jump. Reworded to match [1].
- Pour-El and Richards 1981 was not opened. Wikipedia [7] calls it an "undecidable problem"; the paper's title (listed there) and the review [4] say non-computable (weak) solutions. The article follows the latter.
- Wikipedia [16] says domain-wall fermions "explicitly violate chiral symmetry", which doesn't match Kaplan's abstract [12]. Wikipedia is used only for Wilson and staggered.
- The descriptions of Wilson and staggered fermions rest on Wikipedia [16] alone. A lattice field theory textbook would settle them.
- Uncited textbook background, added so a beginner can follow: the Turing machine description, the halting-problem proof sketch, handedness as spin along the direction of travel, the weak force acting on left-handed particles, the Greek root of "chiral", two waves matching on grid points, grid momentum as a loop, and the one-dimensional energy-momentum picture. A physicist should check the grid section; the one-dimensional picture is a simplification of the four-dimensional theorem.
- Kaplan 1992, 1998 Luscher, 2016, 2023 and 2024 papers were read as abstracts only. Whether anyone has built a four-dimensional chiral lattice gauge theory since 2024 hasn't been checked.
- Source 15's front-matter year is 2024; the arXiv posting is October 2023. The article says "posted in 2023".
- The Beane bound and cube-symmetry prediction are from 2012. Later cosmic-ray anisotropy data was not checked against it.
- The phenomenon rating "Contested" sits oddly with theorems that are proved; the rating reason explains it (the open part is whether nature is computable). Left unchanged.

## Dropped or changed claims
No conclusion about the simulation hypothesis changed: link stays None. One point was added to the reasoning (a simulator that tried to shortcut to large-scale behaviour would face the limit for some rules), marked by argument, not citation.
- "Not a contrived corner" [1]: reversed to "the models are still artificial" (see flags).
- Quantum computers "simulated in polynomial space, adds speed, not new computable functions" [8]: simplified to "however slowly, no new answerable questions"; the speed claim is dropped.
- Davis "has campaigned against the idea" [8]: softened to "has called it a myth".
- "Infinite-precision real numbers don't count as usable computing" [5]: dropped from the article; randomness kept and explained.
- Wolfram's 1984 conjecture about statistical physics [1]: dropped, not needed.
- Fredkin and Toffoli 1982, Omohundro 1984 [4]: kept as "billiard balls and equations of continuous change"; names and years dropped.
- Friedan's differential-geometry proof and the Poincare-Hopf / torus / Euler characteristic zero argument [9]: the jargon is dropped; Friedan kept, the one-dimensional curve picture replaces the topology.
- Domain-wall, overlap, Ginsparg-Wilson list [16]: not listed as names; Ginsparg-Wilson and the extra-dimension route are explained.
- Affiliations of the three authors [19]; Pour-El at Minnesota, move into computable analysis, the book Computability in Analysis and Physics [7]: moved here.
- "Penrose and Dyson both used the result" [7]: kept.
- Studies table: "Size" and "Replicated?" columns dropped (all entries are theory). "Not tested" and "I found no refutation; I didn't search for independent checks" moved here. Berkowitz year 2023 kept.
- Added from already-cited sources: the review's "not a feature of the physical system" quote [4]; axiom independence [1, 3]; "yet to be determined" [6]; gap theorem's difficulty arising with computable inputs [6]; randomness argument [5]; hypercomputer conditions [5]; cube-symmetry prediction [18]; reverse-direction size jump [1].
- No new sources.

## Cold-reader assessment
The grid section is the hardest: momentum as a loop and energy below zero are asked on trust. The extra-dimension route stays impressionistic because only abstracts were read. "Axioms" and "universal Turing machine" get one-line glosses and may still be fuzzy.

## Moved from the article
### Content kit
### 60-second script

Can maths prove physics can't be computed? Three famous results say yes, sort of.

First, in 2015 three physicists showed that for a family of quantum models on a grid, no program can always tell whether the system has an energy gap. [3] It's the halting problem in physics clothes. But for any one model you can still look, and the proof lives in an infinitely large lattice. [1, 4]

Second, Pour-El and Richards found a wave-equation setup with a non-computable answer. Nobody knows if nature can make that setup. [6]

Third, since 1981 we know you can't put a chiral fermion on a lattice naively. [9] Researchers found ways round it, and the full Standard Model on a lattice is the unfinished part. [14, 15]

None of this says we're not simulated. It says some ways of computing physics have walls.

### Slide outline

1. Title over the grid-and-gap picture
2. What "undecidable" means: the halting problem [4]
3. The spectral gap problem in one sentence [1, 3]
4. The size-driven surprise: a gap that opens at an uncomputable size [1]
5. What the theorem doesn't say [1, 4, 19]
6. The physical Church-Turing thesis [6]
7. Pour-El and Richards [6, 7]
8. Hypercomputers, and why none is usable [5, 8]
9. Fermion doubling in one picture [9]
10. The workarounds and the open case [11, 12, 14, 15]
11. Beane and colleagues: testing a grid [18]
12. Rating: Contested, simulation link None

### Short quotes

Each is matched against its source by the page checker.

> "must necessarily conceal an infinite somewhere" [4]

> "there exists no algorithm to determine whether an arbitrary model is gapped or gapless" [3]

> "the threshold size itself is an uncomputable number" [1]

> "it is an open question whether these initial conditions are physically possible" [6]

> "if non-computable inputs are permitted, then non-computable outputs are attainable" [8]

> "A contradiction with the Nielsen-Ninomiya theorem is avoided" [11]

> "chiral gauge theories have not yet been successfully latticized" [18]

> "a new paradigm for the lattice regularization of chiral gauge theories" [14]

### Visual ideas

- The grid-and-gap picture at the top. Drawn for this project, so it's free to use.
- A "recipe" panel: a pot, and the line "will it ever go quiet?". Needs drawing; uses [1].
- A left-and-right counter on a lattice: every left-handed fermion has a right-handed twin. Needs drawing; uses [9].
- A line showing the gap shrinking with lattice size, then jumping at the threshold. Needs drawing; uses [1].
- Journal figures belong to their publishers. Ask before reusing.

### Existing media
I haven't watched or listened to anything for this page, and I opened no film, video or podcast. What I know about the one piece below comes from the page I read, which is not evidence.

UCL's 2016 news release, "Mind the gap – it's been proved unsolvable", is the plain-language account of the spectral gap paper, with quotes from all three authors. [19] It states the Yang-Mills link and the Clay prize, and it has Cubitt's caution that particular cases may still be solvable. [19]

What I searched for and didn't find: a popular article or talk on the Nielsen-Ninomiya theorem and the Standard Model. The search returned lecture notes, papers and encyclopedia entries. I also found no piece that puts the gap theorem, Pour-El and Richards and fermion doubling side by side, which is what this page tries to do. I haven't searched video sites.

Overdone, in my view: headlines that turn the gap theorem into "the universe can't be a simulation". The paper doesn't say that. For a 2025 case where a press release did go that far, see [AGN-4](agn-4-godel-proof.md).

### Rabbit holes
- The undecidability result needs an infinite lattice, and a finite lattice always has an answer. The distance between those is where the interesting physics sits. The authors show finite models whose gap looks closed, then opens at an uncomputable size. [1]
- Pour-El and Richards ask whether the continuum is essential. A host that uses continuous real numbers would be a different machine from a digital one. [6] See [PHY-10](phy-10-digital-physics.md) on digital physics, where the grid is part of the claim.
- Beane, Davoudi and Savage chose Wilson fermions because lattice QCD researchers began with them, then worked out what bounds that would put on a grid universe. [18] Their bound on the inverse spacing, about 10^11 GeV, comes from the highest-energy cosmic rays. [18] They also noted that chiral symmetry-preserving lattices would make some tests weaker. [18] My thought: the chirality obstacle may be the reason a grid host has to be clever, and cleverness leaves fewer fingerprints.
- Symmetric mass generation is a route to chiral fermions with no doublers by giving the mirror partners a large mass through interactions. I read about it only in Wikipedia's list. [16]
- [AGN-4](agn-4-godel-proof.md) covers a different Gödel-style argument made in 2025, and [AGN-2](agn-2-can-a-computer-simulate-physics.md) covers the cost of simulating physics. The undecidability results here are older, and narrower.
- Hypothesis A, a language model driving organisms: no link that I could see.

### Source access notes
What I couldn't open or settle:

- The Nature paper (doi 10.1038/nature16059) and a Nature news item didn't open, so I used the arXiv short and long versions. Only the 2022 long version's PDF text was read, and only the introduction and the main theorem. I didn't read the proof.
- The Pour-El and Richards 1981 paper wasn't opened. Everything about it comes from the Stanford Encyclopedia, the 2025 review and Wikipedia. I don't know the exact conditions on the initial data.
- The Nielsen-Ninomiya papers of 1981 weren't opened. I used Wikipedia for the statement of the theorem, and an abstract for Shamir.
- Luscher, Kaplan 1992, Grabowska and Kaplan, Kaplan 2024 and Berkowitz and others were read as arXiv abstracts only. I haven't checked how the 2024 claim has been received, or whether a 4D chiral lattice gauge theory has been built since. That could be a gap in my search.
- Wikipedia's fermion-doubling list says domain-wall fermions "explicitly violate chiral symmetry", which doesn't match Kaplan's abstract. I used Wikipedia only for the list of workarounds.
- The 1995 Shamir review is 30 years old. I used it only for what was missing then.
- Hypercomputation and Martin Davis come from Wikipedia and the Stanford Encyclopedia, not from Davis's papers.
- I found no popular article on fermion doubling, and I opened no film, video or podcast.
- Status for 2026: I found nothing newer than the 2025 review for undecidability and the 2024 Kaplan paper for chiral lattice theories.

### Other
From the old Verdict:

The three results are real mathematics, and they sort into two kinds. The spectral gap theorem (AGN-5) and the Nielsen-Ninomiya theorem (AGN-7) are proved. [1, 9] The claim that nature uses non-computable processes (AGN-6) is open, and the best-known example needs initial data that may not be physically possible. [6]

My read: each result closes one door and leaves the house standing. The gap result limits what anyone can predict from a rule, not what a rule can do when it runs. The lattice result limits one familiar way of putting fermions on a grid, and workarounds exist. [11, 12] The 2025 review's own warning fits: an undecidable problem "must necessarily conceal an infinite somewhere". [4]

The simulation link is None. A host that runs the rules doesn't have to decide anything about them, and a host needn't use a cubic grid. For the grid, see also [PHY-10](phy-10-digital-physics.md); for a Gödel-style argument that went further than its proof, see [AGN-4](agn-4-godel-proof.md).

Old "In plain words" analogy:

Think of a recipe that says "keep stirring, and add one pinch of salt each time the pot goes quiet". You can follow it. You can't always say, before you start, whether the pot ever goes quiet. For some recipes the only way to find out is to cook forever.

The spectral gap theorem says there are physics "recipes" like this. You can write down the full rule for every site, and no general method tells you the large-scale outcome. [1]

The picture breaks at one point. Cooking forever isn't something a kitchen does. A real pot has a finite number of atoms, and for a finite problem some answer always exists and can be found by brute force. [4] The unsolvable part lives in the limit of an infinitely large lattice, which no experiment reaches.

Old "People and story":

Toby Cubitt (then at UCL), David Perez-Garcia (Universidad Complutense de Madrid) and Michael Wolf (Technical University of Munich) published the gap result. [19] Wolf said it challenges the reductionist view, because the insurmountable difficulty "lies precisely in the derivation of macroscopic properties from a microscopic description". [19] Perez-Garcia stressed the upside: the same bizarre behaviour predicts new physics, such as one added particle changing a lump of matter's properties. [19]

Marian Pour-El was a logician at the University of Minnesota who moved into computable analysis in the late 1970s. [7] Her "most famous and surprising result", with J. Ian Richards, is the wave-equation case, and she and Richards wrote a book, *Computability in Analysis and Physics*. [7] Penrose and Dyson both used the result for their own arguments. [7]

Holger Bech Nielsen and Masao Ninomiya proved their theorem in 1981, and Daniel Friedan gave another proof in 1982. [9] Yigal Shamir extended it in 1993 to interacting theories. [10] David Kaplan and Martin Luscher then supplied the best-known routes around it, in 1992 and 1998, and Kaplan was still working on the problem in 2024. [11, 12, 14]

Martin Davis, a logician, has campaigned against the idea that hypercomputation is a real field. [8]

Old "Existing studies" table (with size and replication columns):

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Nielsen and Ninomiya [9] | 1981 | Two proofs (homotopy theory, differential topology) | Not applicable | Equal numbers of left- and right-handed lattice fermions under the stated assumptions | Re-proved by Friedan in 1982 [9] |
| Pour-El and Richards [4, 6] | 1981 | Maths, 3D wave equation | Not applicable | Computable initial data with a non-computable solution | Not opened; I read secondary accounts only |
| Gandy [6] | 1980 | Argument from axioms for discrete deterministic machines | Not applicable | Such machines are Turing-computable, given a size floor and a speed limit | Discussed in [6]; not tested |
| Kaplan [12] | 1992 | Proposal: zero modes on a defect | Not applicable | Doublers decoupled in a gauge-invariant way | Followed up in [13, 14] |
| Shamir [10] | 1993 | Proof of a vector-like spectrum under three conditions | Not applicable | Chiral gauge theory blocked on a regular lattice under those conditions | Not tested |
| Luscher [11] | 1998 | Proof for the Ginsparg-Wilson relation | Not applicable | Exact chiral symmetry on the lattice for Yukawa models, no doubling | Not tested |
| Beane, Davoudi and Savage [18] | 2012 | Bounds on a cubic-lattice universe with unimproved Wilson fermions | Not applicable | Inverse lattice spacing above about 10^11 GeV; QED only because chiral gauge theories "have not yet been successfully latticized" | Not tested; my reading is the bound is for a very specific grid |
| Cubitt, Perez-Garcia and Wolf [2, 3] | 2015, 2022 | Proof by reduction from the halting problem | Not applicable | Gap problem undecidable for a 2D lattice family | I found no refutation; I didn't search for independent checks |
| Grabowska and Kaplan [13] | 2016 | Proposal: domain walls plus gradient flow | Not applicable | Non-perturbative chiral regulator, with mirror fermions that must be anomaly-free | Not tested in full |
| Berkowitz, Cherman and Jacobson [15] | 2023 | Lattice construction in 2D | Not applicable | Chiral gauge theory with exact symmetry on a lattice, in two dimensions | Not tested in four |
| Perales-Eceiza and others [4] | 2025 | Review of the field | Not applicable | Surveys many-body and quantum undecidability | Not applicable |

All rows are mathematics or proposals. No row is an experiment.

## Sources moved here
None.

## QC pass
- No text changes. Checked against [1], [5], [6], [14] and [19]: halting gives gapped, computable inputs still give uncomputability, the size-driven jump and Kaplan's 2024 wording hold up.
- Logged drop: the name "3450" for the two-dimensional chiral theory [15].

## Final pass

- 16 US spelling fixes. No consistency changes.

## Decisions applied

- Title: "maths" became "math".
