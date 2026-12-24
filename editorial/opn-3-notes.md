# opn-3 notes: Do unknowable tiny programs and "least action" physics say anything about a computed world?

## Editorial change summary
The original gave conclusions before explaining a Turing machine, halting, "uncomputable" or the action, and repeated its verdict in several forms. New order: the machine (a full 2-state run), the contest, why S(n) can't be computed (the S(n)-solves-halting argument, from source 2), the known limit and six states, Omega, the action (a worked thrown-ball example), the quantum sum over routes, the case for and against, possible tests, a table, the conclusion. The misconceptions table is woven into the text. New pictures: opn-3-hero, opn-3-machine (animated), opn-3-bound, opn-3-paths (animated), opn-3-arrows (animated). The old chart opn-3.svg moved from the opening into the six-state section. Rating reasons: only US spelling changed ("idealised" to "idealized"). Title and ratings unchanged.

## Research and accuracy flags
- Antihydra's date: the original said July 2024. The Quanta article [7], dated July 2, says "just four days ago", so the draft says June 2024.
- "Mostly unpaid contributors": not in the sources (Quanta says most lack traditional academic credentials). Dropped.
- 2↑↑↑5 was called "a tower of exponentials". It is far larger than a single tower. The draft's explanation (2↑↑(2↑↑65536)) is arithmetic from the definition in source 2, not quoted from it.
- Elliptical orbit [4]: the page argues that two equal-action routes mean neither can be the minimum. Equal values don't by themselves rule out both being minima. Softened to "neither is the single least". A physicist or the cited textbook would settle it.
- "The classical path emerges because..." in source 4 is marked "citation needed" on Wikipedia. Source 6 supports the same point.
- 745 states: source 2 also reports smaller claimed machines (230 states for ZFC), and Aaronson's post [8] gives a different state count (643) for independence. The draft says 745 "and still smaller machines have been claimed". Current record not verified.
- "No algorithm computes Omega's digits": a few first bits of some Omegas can be computed. The draft says no program produces them "one after another without end".
- Antihydra's halting rule is taken from Wikipedia's wording ("twice as many odd values as even"). The exact counting convention wasn't checked against the BusyBeaverWiki.
- The Collatz conjecture is described only as a famous unsolved problem about repeating a simple arithmetic rule. The description is general knowledge, not from source 7.
- The thrown-ball scores are this article's own calculation, not from a source: heights h = H t(2 - t), g = 32 ft/s^2, S/m = integral of (v^2/2 - g h) from 0 to 2 = (4/3)(H^2 - 32H). It compares one family of routes only, and the text says so.
- The "longer total arrow, better odds" sentence is standard quantum theory (probability is the squared size of the sum); sources 4 and 6 describe the adding but the draft's wording is a simplification.
- The two-state machine run was recomputed by script and matches source 2 (6 steps, four 1s).
- The suggested tests are this article's reasoning, labelled so in the text.

## Dropped or changed claims
- Dropped: "mostly unpaid"; "stable" for variational integrators (source 9 says momentum-preserving and symplectic); "Only the S(5) row is a recent, formally checked result" (the 2025 BB(6) bound was also checked in Coq); the Chaitin table row (no year; the content is in the text); "first explicit bound" wording for Yedidia and Aaronson; the arXiv revision date (March 2026) and Rado's paper title (below).
- Changed: July to June 2024 (Antihydra); "tower of exponentials" corrected; elliptical orbit softened; "consistent" added to the formal-system statement; Aaronson's quote scoped to S(5).
- Feynman [10]: now cited for how Dirac's paper led him on; the original's point about electrodynamics without fields is under Rabbit holes below.
- Hamilton's principle quote is paraphrased with the same citation.
- No conclusion about the simulation hypothesis changed: link None.

## Cold-reader assessment
The six-state section is the hardest: tetration and pentation notation is a lot for a newcomer even with the worked 65,536 example. The arrows section asks the reader to accept "direction set by the action" without saying why. The action score's "energy of motion minus energy of height" has no intuitive reason offered, because the sources give none.

## Moved from the article
### Content kit
#### 60-second script

Take a program with five rules. It stops after exactly 47,176,870 steps. It took an online crowd about two years and 181 million checks to prove that's the longest. [1, 7]

Add a sixth rule and the answer is more than ten to the power of ten to the power of ten, with the tower ten million high. [8] Nobody knows the number.

That's a proved limit. No program can compute these values. [2] A short rule set can hide facts nobody can shortcut.

Now physics. Nature takes the path where one quantity, the action, stops changing. [4] It sounds like a solver searching. It isn't: it's the same equations written another way. [5]

So do these point to a simulation? No. They'd hold in a plain universe too. They're about rules, not about who runs them.

#### Slide outline

1. Title over the busy beaver chart
2. A Turing machine in one picture [2, 7]
3. S(1) to S(4): 1, 6, 21, 107 [2]
4. S(5): 181,385,789 machines, 47,176,870 steps [1]
5. S(6): bigger than a tower of exponents [8]
6. Antihydra and the Collatz barrier [7]
7. Omega: the halting probability [3]
8. What "uncomputable" does and doesn't mean
9. The action principle in one picture [4]
10. All paths, then interference [4, 6]
11. "Least" is the wrong word [4]
12. Rating: Established, simulation link None

#### Short quotes

Each is matched against its source by the page checker.

> "grew faster than any computable function" [2]

> "the first Busy Beaver value ever to be formally verified" [1]

> "conceivable that this is the last busy beaver number that we will ever know" [7]

> "there is no algorithm to compute its digits" [3]

> "equivalent to and allows for the derivation of the differential equations of motion" [5]

> "Newtonian and action-principle forms are equivalent" [4]

> "may be a minimum or a saddle point" [4]

#### Visual ideas

- The busy beaver chart at the top. Drawn for this project, so it's free to use.
- A 3-state machine running, step by step, for 21 steps. Needs drawing; the rules are in [2].
- A ball with many dashed paths and one solid one, fading as they cancel. Needs drawing; uses [4, 6].
- A "ladder" of machine sizes: 5 states settled, 6 open, 745 for ZF consistency. Needs drawing; uses [2, 7].
- Wikipedia's machine diagrams and journal figures belong to their authors. Check licences before reuse.

### Existing media
I haven't watched or listened to any video or podcast on these topics, and the two pieces below are articles I read in part. They are not evidence.

The Quanta Magazine feature by Ben Brubaker (July 2024) is the best plain-English account of the S(5) result and the people behind it. [7] Scott Aaronson's June 2025 blog post covers the BB(6) bounds, with a lot of tetration and some jokes. [8]

Overdone, in my view: "BB(6) is bigger than the atoms in the universe" as a punchline. It's true, but it hides the point, which is that a handful of rules is already past what anyone can verify. For least action, the common move is a one-line "nature takes the easiest path" that the physics sources say is wrong. [4] What I couldn't find is a piece that sets the two facts side by side and asks what each does and doesn't say about a computed world. I haven't searched video sites.

### Rabbit holes
- If the universe runs on short rules, which facts about it would be undecidable, and which would be settled? See [AGN-5](agn-5-undecidable-physics.md) for work on physics and uncomputability, and [AGN-4](agn-4-godel-proof.md) for the 2025 argument that Gödel-style limits rule out a simulation.
- [PHY-10](phy-10-digital-physics.md) covers the "world as information" tradition, where rules and computation are the base layer. The two facts here are the maths that tradition has to live with.
- 745 states is the size of a machine whose halting is equivalent to the consistency of ZF set theory. [2] That's the same shape as Gödel's incompleteness result, in machine form. The machine for the Riemann hypothesis is smaller, at 120 states. [2]
- Omega depends on the chosen programming language, so it isn't one number but a family. [3] I don't know whether anyone has asked which family member, if any, a physical process could realise.
- There's a "Super Omega" that can't be approached even by a program that never halts. [3] I haven't looked into what it means.
- The OPN-7 entry in `topics/` says compute-saving designs often use variational methods. I only found support for the narrow claim that variational integrators exist. [9]
- Feynman's electrodynamics without fields, written as an action over the paths of charges, is a case where the action form changed the physics people could imagine. [10] I read only the part of the lecture that mentions it.

### Source access notes
What I couldn't open or settle:

- I read the bbchallenge paper as an abstract only. Its method and the 181,385,789 count come from that abstract. I haven't read the proof.
- The Wikipedia busy beaver, Chaitin and action-principle pages were read in part, and they are secondary. I didn't open Radó's 1962 paper, Chaitin's papers, Dirac's 1933 paper or Feynman's 1948 paper.
- The Feynman Lectures chapter on least action (feynmanlectures.caltech.edu) returned a 403, so I didn't use it. The Nobel lecture was read in part.
- The Aaronson post was read in part, and I read none of its 165 comments beyond the first few. His BB(6) bounds are as he reports them.
- Date of the S(5) result: Quanta says the team declared victory on 2 July 2024, and the arXiv paper was submitted in September 2025. I treat 2024 as the result and 2025 as the paper.
- I found no source linking either fact to the simulation question. The simulation reading is mine.
- I opened no film, video or podcast.

### Other
Ligocki paragraph (People and story):

The sequel was a graduate student's website. Tristan Stérin launched the Busy Beaver Challenge about two years before July 2024, and the community grew to more than 20 contributors, most without traditional academic credentials. [7] One of them, Shawn Ligocki, said of his own predictions: "It's kind of like the halting problem. You just never can quite tell what's going to happen." [7] The contributors known as mxdys and Racheline then found Antihydra, the 6-state machine that looks like the Collatz conjecture. [7] Later, mxdys pushed the BB(6) bound to a tower of exponentials, with a proof in Coq. [8]

Rado's 1962 paper is titled "On Non-Computable Functions". [2] The bbchallenge paper was revised on arXiv in March 2026. [1]

Original tests section:

#### Already tried

- Decide every 5-state machine. All 181,385,789 were classified and the answer was checked in Coq. [1]
- Check whether the action form adds anything to mechanics. It gives the same equations. [4, 5]
- Check how the quantum version works. Paths are summed and the classical one survives by interference. [4, 6]

#### Not yet run

- Name a physical measurement that can be reduced to a halting question and then do it. Nobody in my sources has. [My suggestion; the idea comes from the OPN-3 entry in `topics/`.]
- Settle the 6-state machines, starting with Antihydra. If a proof appears, it would have to break the Collatz-style barrier Quanta describes. [7] That would sharpen what "short rules hide unknowable facts" means, but it still wouldn't be a test for a simulation.
- Find a version of "least action as a solver" that predicts something ordinary mechanics doesn't. I found none, and the equivalence in [5] suggests there can't be one in classical physics. [My reasoning.]
- Look for a measured limit that depends on how physics would be computed, for example a precision or step size. That belongs to the sibling pages below, not this one.

## Sources moved here
None.

## QC pass
- Reworded the opening of the tests section to remove "The following are" scaffolding.
- Checked: the two-state run, the five action scores, the ten-instruction count and the up-arrow explanation all come out as stated.
