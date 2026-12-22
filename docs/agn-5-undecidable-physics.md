---
id: agn-5
title: Do maths results show physics can't be fully computed or put on a grid?
covers: [agn-5, agn-6, agn-7]
updated: 2026-12-22
phenomenon: {rating: Contested, reason: "The theorems are solid (a 2D lattice gap problem no program can always settle, a no-go result for chiral fermions on a lattice). Whether nature itself does anything a computer can't is open."}
link: {rating: None, reason: "The results limit particular ways of computing physics, and the loopholes are known. They give no reason to think we are, or aren't, simulated."}
art: {file: agn-5.svg, alt: "A square grid on the left joined by a thick line to a dot and the words gapped or gapless, with the note that no program always knows.", caption: "The spectral gap problem: a grid of identical quantum sites, and a yes-or-no question about it that no single program can answer for every rule. Drawn for this page."}
sources:
  1: {title: "Undecidability of the Spectral Gap (full version, PDF)", who: "Toby Cubitt, David Perez-Garcia and Michael Wolf", year: 2022, url: "https://arxiv.org/pdf/1502.04573", read: part}
  2: {title: "Undecidability of the Spectral Gap (full version, arXiv listing)", who: "Cubitt, Perez-Garcia and Wolf, Forum of Mathematics, Pi", year: 2022, url: "https://arxiv.org/abs/1502.04573", read: abstract}
  3: {title: "Undecidability of the Spectral Gap (short version, arXiv listing)", who: "Cubitt, Perez-Garcia and Wolf, Nature", year: 2015, url: "https://arxiv.org/abs/1502.04135", read: abstract}
  4: {title: "Undecidability in Physics: a Review", who: "Perales-Eceiza, Cubitt, Gu, Perez-Garcia and Wolf", year: 2025, url: "https://arxiv.org/pdf/2410.16532", read: part}
  5: {title: "Computation in Physical Systems", who: "Gualtiero Piccinini, Stanford Encyclopedia of Philosophy", url: "https://plato.stanford.edu/entries/computation-physicalsystems/", read: part}
  6: {title: "The Church-Turing Thesis", who: "Stanford Encyclopedia of Philosophy", url: "https://plato.stanford.edu/entries/church-turing/", read: part}
  7: {title: "Marian Pour-El", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Marian_Pour-El", read: part}
  8: {title: "Hypercomputation", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Hypercomputation", read: part}
  9: {title: "Nielsen-Ninomiya theorem", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Nielsen%E2%80%93Ninomiya_theorem", read: full}
  10: {title: "On the absence of chiral fermions in interacting lattice theories (arXiv listing)", who: "Yigal Shamir", year: 1993, url: "https://arxiv.org/abs/hep-lat/9307002", read: abstract}
  11: {title: "Exact chiral symmetry on the lattice and the Ginsparg-Wilson relation (arXiv listing)", who: "Martin Luscher", year: 1998, url: "https://arxiv.org/abs/hep-lat/9802011", read: abstract}
  12: {title: "A Method for Simulating Chiral Fermions on the Lattice (arXiv listing)", who: "David B. Kaplan", year: 1992, url: "https://arxiv.org/abs/hep-lat/9206013", read: abstract}
  13: {title: "Nonperturbative Regulator for Chiral Gauge Theories? (arXiv listing)", who: "Dorota Grabowska and David B. Kaplan", year: 2016, url: "https://arxiv.org/abs/1511.03649", read: abstract}
  14: {title: "Chiral gauge theory at the boundary between topological phases (arXiv listing)", who: "David B. Kaplan", year: 2024, url: "https://arxiv.org/abs/2312.01494", read: abstract}
  15: {title: "Exact lattice chiral symmetry in 2d gauge theory (arXiv listing)", who: "Berkowitz, Cherman and Jacobson", year: 2024, url: "https://arxiv.org/abs/2310.17539", read: abstract}
  16: {title: "Fermion doubling", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Fermion_doubling", read: part}
  17: {title: "Lattice Chiral Fermions", who: "Yigal Shamir, review", year: 1995, url: "https://arxiv.org/pdf/hep-lat/9509023", read: part}
  18: {title: "Constraints on the Universe as a Numerical Simulation", who: "Silas Beane, Zohreh Davoudi and Martin Savage", year: 2012, url: "https://arxiv.org/pdf/1210.1847", read: part}
  19: {title: "Mind the gap - it's been proved unsolvable", who: "UCL Faculty of Mathematical and Physical Sciences, news release", year: 2016, url: "https://www.ucl.ac.uk/mathematical-physical-sciences/news/2016/feb/mind-gap-its-been-proved-unsolvable", read: full}
---
## Hook

Can maths prove that some physics can't be computed, or can't sit on a grid? Partly. A 2015 Nature paper showed that no program can decide, for every rule in a family of grid-based quantum models, whether the system has an energy gap. [3] A 1981 theorem says a grid can't hold a chiral fermion without extra tricks, and the Standard Model is chiral. [9] Neither result says nature does something a computer can't. Both say that certain ways of computing it hit a wall.

## Verdict

The three results are real mathematics, and they sort into two kinds. The spectral gap theorem (AGN-5) and the Nielsen-Ninomiya theorem (AGN-7) are proved. [1, 9] The claim that nature uses non-computable processes (AGN-6) is open, and the best-known example needs initial data that may not be physically possible. [6]

My read: each result closes one door and leaves the house standing. The gap result limits what anyone can predict from a rule, not what a rule can do when it runs. The lattice result limits one familiar way of putting fermions on a grid, and workarounds exist. [11, 12] The 2025 review's own warning fits: an undecidable problem "must necessarily conceal an infinite somewhere". [4]

The simulation link is None. A host that runs the rules doesn't have to decide anything about them, and a host needn't use a cubic grid. For the grid, see also [PHY-10](phy-10-digital-physics.md); for a Gödel-style argument that went further than its proof, see [AGN-4](agn-4-godel-proof.md).

## The theory

This page takes the case against: the claim that mathematics itself limits how fully physics can be computed or placed on a grid. Three results carry it.

The first is the spectral gap theorem. The spectral gap is the energy needed to lift a quantum material from its lowest-energy state to the next one. Cubitt, Perez-Garcia and Wolf built families of quantum models on a 2D square lattice, with the same nearest-neighbour rule at every site, for which "gapped or gapless?" depends on whether a given Turing machine halts. [1, 2] Turing proved in the 1930s that no program can answer the halting question for every machine, so no program can answer the gap question for every model in the family. [1, 4]

The second is the physical Church-Turing thesis. The original thesis says anything an effective step-by-step procedure can compute, a Turing machine can compute. [4] The physical version asks whether nature can compute more. The Stanford Encyclopedia states a strong form, the Deutsch-Wolfram thesis: every finite physical system can be simulated to any specified accuracy by a universal Turing machine. [6] Marian Pour-El and J. Ian Richards found a case that might break it: computable starting data for the 3D wave equation whose solution is not computable. [4, 6, 7] Hypercomputation is the study of machines that would compute what Turing machines can't. [5]

The third is fermion doubling. In 1981 Holger Nielsen and Masao Ninomiya proved that under locality, hermiticity, translation invariance and a quantized, exactly conserved charge, a lattice theory of fermions comes with equal numbers of left- and right-handed ones. [9] The Standard Model treats left and right differently (it is chiral), so it can't be put on a lattice in the naive way. [9]

The Evidence for section below is the evidence for this case against. The Evidence against section is the evidence that the case is weaker than it sounds.

## In plain words

Think of a recipe that says "keep stirring, and add one pinch of salt each time the pot goes quiet". You can follow it. You can't always say, before you start, whether the pot ever goes quiet. For some recipes the only way to find out is to cook forever.

The spectral gap theorem says there are physics "recipes" like this. You can write down the full rule for every site, and no general method tells you the large-scale outcome. [1]

The picture breaks at one point. Cooking forever isn't something a kitchen does. A real pot has a finite number of atoms, and for a finite problem some answer always exists and can be found by brute force. [4] The unsolvable part lives in the limit of an infinitely large lattice, which no experiment reaches.

## Evidence for

These are the strongest points for the claim that maths limits how fully physics can be computed or put on a grid, strongest first.

### The spectral gap theorem is a full proof

The long version, 150 pages, was published in Forum of Mathematics, Pi in 2022, seven years after the Nature letter. [2, 3] The models are nearest-neighbour and translation-invariant, the gap is either at least the local interaction strength or the spectrum is continuous, and the result holds for arbitrarily small quantum perturbations of a classical system. [1] So the undecidability isn't hiding in a contrived or fragile corner of the family.

### Finite systems can mislead

The authors point out a practical sting. Solving bigger and bigger lattices numerically can fail for some models: the gap shrinks steadily as the lattice grows, then at some threshold size jumps to a large value. [1] They write that "the threshold size itself is an uncomputable number". [1] A simulation that stops early would report the wrong phase.

### Many earlier results point the same way

The 2025 review lists a trail of earlier cases: Pour-El and Richards on the wave equation (1981), Fredkin and Toffoli's billiard-ball computer (1982), Omohundro's cellular automaton in partial differential equations (1984), and later results on many-body and quantum information problems. [4] Wolfram conjectured in 1984 that many problems in statistical physics would turn out undecidable. [1]

### A computable-looking equation with a non-computable answer

Pour-El and Richards found computable initial conditions for the three-dimensional wave equation whose solution is not computable, which the Stanford Encyclopedia says falsifies the Deutsch-Wolfram thesis if such conditions can occur. [4, 6] Penrose used it as a test case, and Freeman Dyson used it to argue that analog life could beat digital life. [7]

### The Standard Model is hard to put on a grid

The Nielsen-Ninomiya theorem has been proved several ways. Friedan gave a differential-geometry proof, and the Euclidean version follows from the Poincare-Hopf theorem, because the space of momenta on a lattice is a torus whose Euler characteristic is zero. [9] A general version says no regularization scheme can satisfy all of the listed conditions at once. [9] A 1995 review said no one had a lattice definition of the complete Standard Model. [17]

## Evidence against

These are the points that weaken the case, strongest first, including the plain explanation.

### Undecidable in general isn't unsolvable in particular

One of the authors said so in the press release: "It's possible for particular cases of a problem to be solvable even when the general problem is undecidable." [19] The paper adds that the results are "still a long way from proving" that any named open problem, such as the Yang-Mills mass gap, is undecidable. [1] A simulator that runs one given system doesn't need to decide the gap of all systems.

### The infinity is in the model, not in the lab

The review's wording: "an undecidable problem must necessarily conceal an infinite somewhere", whether infinitely many particles or infinite precision. [4] It adds that this doesn't mean physical systems solve problems beyond mathematical reasoning, only that models are often idealisations. [4] The theorem is about the thermodynamic limit. [1]

### Pour-El and Richards depends on data that may not exist

The Stanford Encyclopedia says "it is an open question whether these initial conditions are physically possible". [6] Penrose himself concluded the non-smoothness of the initial data makes it implausible that a device could exploit the effect. [7] I only read secondary descriptions of the 1981 paper.

### No usable hypercomputer is known

The proposals are notional or fail on physics. Infinitely accelerating machines are discussed without evidence they can be built, and the shrinking-machine version is ruled out by the atomic nature of matter. [5] Randomness and infinite-precision real numbers don't count as usable computing. [5] A standard quantum computer can be simulated by a classical one in polynomial space, so it adds speed, not new computable functions. [8] Martin Davis called the field "a myth" and summed it up: "if non-computable inputs are permitted, then non-computable outputs are attainable". [8]

### Fermion doubling has known ways round

Lattice theorists have a list of workarounds: Wilson, staggered, Ginsparg-Wilson, overlap, domain-wall and others, each giving up one assumption of the theorem. [16] Luscher showed in 1998 that the Ginsparg-Wilson relation gives an exact lattice chiral symmetry, and "a contradiction with the Nielsen-Ninomiya theorem is avoided" because the symmetry takes a different form from the one the proof assumed. [11] Kaplan proposed domain-wall fermions in 1992 that decouple the doublers. [12]

### The hard case is shrinking

In 2024 Kaplan wrote that chiral fermions with an exact gauge symmetry can appear on the boundary of a higher-dimensional lattice, "without any light mirror partners", and that this "can likely be achieved on a lattice". [14] The 2D version has been done for a chiral gauge theory called "3450". [15] A full four-dimensional Standard Model on a lattice hasn't been shown, so I'd say this is still unsettled, not refuted. [14, 15]

## Existing studies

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

## What people get wrong

The popular version on the left, and what the sources I opened say.

| The claim | What the source shows | Source |
|---|---|---|
| "Physicists proved the universe can't be computed." | The gap theorem is about whether a program can decide a property for every model in a family. It doesn't say nature does anything no computer can. | Cubitt and others [1, 3] |
| "So the Yang-Mills mass gap prize is unwinnable." | The authors say it's "still a long way" from showing that, and that a particular case can be solvable. | [1, 19] |
| "Undecidability means a simulation would get stuck." | A running simulation evolves one system. The theorem concerns predicting the large-scale outcome for all systems in a family. This is my reasoning. | [1, 4] |
| "Pour-El and Richards proved physics beats Turing machines." | The initial data are non-smooth, whether they are physically possible is open, and Penrose thought it implausible a device could use them. | [6, 7] |
| "Hypercomputers are just a matter of engineering." | Every design I read is notional or runs into known physics. | [5, 8] |
| "A lattice can't hold the Standard Model, full stop." | The theorem blocks a naive lattice, and several constructions avoid it. A full chiral gauge theory in four dimensions on a lattice is the open part. | [9, 11, 14, 15] |
| "The Nielsen-Ninomiya theorem rules out a grid universe." | It only constrains lattice fermion theories with the listed assumptions. Beane and colleagues assumed a Wilson-fermion grid and got bounds, not a ruling-out. | [9, 18] |

## People and story

Toby Cubitt (then at UCL), David Perez-Garcia (Universidad Complutense de Madrid) and Michael Wolf (Technical University of Munich) published the gap result. [19] Wolf said it challenges the reductionist view, because the insurmountable difficulty "lies precisely in the derivation of macroscopic properties from a microscopic description". [19] Perez-Garcia stressed the upside: the same bizarre behaviour predicts new physics, such as one added particle changing a lump of matter's properties. [19]

Marian Pour-El was a logician at the University of Minnesota who moved into computable analysis in the late 1970s. [7] Her "most famous and surprising result", with J. Ian Richards, is the wave-equation case, and she and Richards wrote a book, *Computability in Analysis and Physics*. [7] Penrose and Dyson both used the result for their own arguments. [7]

Holger Bech Nielsen and Masao Ninomiya proved their theorem in 1981, and Daniel Friedan gave another proof in 1982. [9] Yigal Shamir extended it in 1993 to interacting theories. [10] David Kaplan and Martin Luscher then supplied the best-known routes around it, in 1992 and 1998, and Kaplan was still working on the problem in 2024. [11, 12, 14]

Martin Davis, a logician, has campaigned against the idea that hypercomputation is a real field. [8]

## Existing media

I haven't watched or listened to anything for this page, and I opened no film, video or podcast. What I know about the one piece below comes from the page I read, which is not evidence.

UCL's 2016 news release, "Mind the gap – it's been proved unsolvable", is the plain-language account of the spectral gap paper, with quotes from all three authors. [19] It states the Yang-Mills link and the Clay prize, and it has Cubitt's caution that particular cases may still be solvable. [19]

What I searched for and didn't find: a popular article or talk on the Nielsen-Ninomiya theorem and the Standard Model. The search returned lecture notes, papers and encyclopedia entries. I also found no piece that puts the gap theorem, Pour-El and Richards and fermion doubling side by side, which is what this page tries to do. I haven't searched video sites.

Overdone, in my view: headlines that turn the gap theorem into "the universe can't be a simulation". The paper doesn't say that. For a 2025 case where a press release did go that far, see [AGN-4](agn-4-godel-proof.md).

## What would prove it wrong

### Already tried

- Look for a physical hypercomputer. The designs I read are notional or conflict with known physics. [5]
- Check whether the Pour-El and Richards initial data can occur. The Stanford Encyclopedia says that's still open. [6]
- Get around fermion doubling by changing the rules of the lattice: Wilson, staggered, Ginsparg-Wilson, domain-wall and overlap fermions. All work for non-chiral cases, and the chiral gauge case works in 2D. [11, 12, 15, 16]

### Not yet run

- Test whether an undecidable model's finite-size behaviour appears in a real material. The authors say they are checking whether the results reach realistic quantum materials, and they wonder about quantum Hall systems. [1, 19]
- A lattice construction of the full chiral Standard Model in four dimensions. Kaplan says it "can likely be achieved". [14] A working one would remove the lattice obstacle for chiral matter.
- An experiment showing a physical process that beats every Turing machine, usable and repeatable. [My suggestion, following the usability tests in [5].] None is known.
- A simulator-side test: which parts of physics could a Turing-machine host not run to any set accuracy? The Deutsch-Wolfram thesis says none. [6] A counterexample would be a real finding.

## Rabbit holes

- The undecidability result needs an infinite lattice, and a finite lattice always has an answer. The distance between those is where the interesting physics sits. The authors show finite models whose gap looks closed, then opens at an uncomputable size. [1]
- Pour-El and Richards ask whether the continuum is essential. A host that uses continuous real numbers would be a different machine from a digital one. [6] See [PHY-10](phy-10-digital-physics.md) on digital physics, where the grid is part of the claim.
- Beane, Davoudi and Savage chose Wilson fermions because lattice QCD researchers began with them, then worked out what bounds that would put on a grid universe. [18] Their bound on the inverse spacing, about 10^11 GeV, comes from the highest-energy cosmic rays. [18] They also noted that chiral symmetry-preserving lattices would make some tests weaker. [18] My thought: the chirality obstacle may be the reason a grid host has to be clever, and cleverness leaves fewer fingerprints.
- Symmetric mass generation is a route to chiral fermions with no doublers by giving the mirror partners a large mass through interactions. I read about it only in Wikipedia's list. [16]
- [AGN-4](agn-4-godel-proof.md) covers a different Gödel-style argument made in 2025, and [AGN-2](agn-2-can-a-computer-simulate-physics.md) covers the cost of simulating physics. The undecidability results here are older, and narrower.
- Hypothesis A, a language model driving organisms: no link that I could see.

## Content kit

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

## Sources and gaps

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
