# agn-2 notes: Could any computer simulate the whole universe?

## Editorial change summary
- Problems: the page opened with its verdict ("Because the count is enormous"), used bits, entropy, sign problem, NP, fermion and QMC before explaining them, repeated the same points across Theory, Evidence for, Evidence against and the misconception table, and carried research-process remarks.
- New order: what a copy needs (bits, operations) -> Lloyd's two limits -> why an inside computer can't hold a copy -> the quantum doubling -> what a quantum computer changes -> the sign problem -> the 2017 headline (Aaronson's four gaps) -> observer-only shortcuts (Bostrom) -> studies table -> conclusion.
- Added explanations: bits, operations, powers of ten, entropy, exponential doubling, entanglement, Monte Carlo sampling, why cancellation hurts, NP, fermions and bosons, Aaronson's four points (the original used only one of them in the text).
- Pictures: new agn-2-hero.svg, agn-2-doubling.svg (animated), agn-2-ops.svg, agn-2-sign.svg (animated). The old agn-2.svg is no longer used by the draft.
- New source [13]: Bostrom 2003, author's copy, opened and logged in sources/agn-2.tsv with status 200.

## Research and accuracy flags
- The original said "As of late 2026 I found no paper that costs a simulation which tracks only what observers measure" and "nobody has costed a rough-detail version". Too strong: Bostrom (2003) gives a rough observer-focused estimate (10^33 to 10^36 operations, brain-dominated) and Vazza prices a low-resolution Earth. The draft now says what is missing is a from-physics cost of keeping all measurements consistent. A search for later work would settle whether even that exists.
- "All human computers up to 2001 managed about 10^31 operations": Lloyd's 10^31 is for the previous two years; all history is about twice that. The draft's text says so. The picture still labels "up to 2001: about 10^31" (right to the order of magnitude).
- Lloyd's 10^90 and 10^120 were checked against arXiv v1 only, not the published PRL text.
- "A computer inside the universe can't hold a full copy" is an inference from Lloyd's first two readings. It is about a direct simulation; it doesn't rule out compressed descriptions.
- Lloyd's 10^90 is the maximum matter could register (maximum entropy), not the information actually present. A reader may miss the difference.
- The published reply to Vazza (Edge and Brown) is mentioned without a citation and linked to opn-5, which covers it. Not read for this page.
- Vazza's Table 1 gives the universe's size as 4.47 x 10^31 cm while the text gives 14.3 Gpc (about 4.4 x 10^28 cm). Looks like a typo; effect on the bit count not traced.
- Vazza's 3.5 x 10^124 bits and Lloyd's 10^120 differ by about four powers of ten; not fully traced.
- Supremacy figures (10,000 years, 2.5 days, six seconds) come from Wikipedia; Google and IBM papers not read.
- "A large working quantum computer would be a far more demanding device of this kind" is editorial inference from Bostrom's exception, not something Bostrom says.
- The link rating reason says none of the papers rules a host out. Vazza's abstract says a same-physics host is "just impossible". The reason could say "rules out every kind of host". Rating left unchanged.
- The phenomenon rating box says "The idea is contested" while the reason mixes a solid calculation and an unproven conjecture. Left unchanged.
- sign picture uses invented numbers (1,000, 998, 0.5%), labeled as made up in the picture.

## Dropped or changed claims
- Changed (material): the "no one has costed a rough version" conclusion, see the first flag.
- Softened: "a classical machine copying nature's quantum states would need resources that grow exponentially [6]" now reads as an expectation for highly entangled systems in general, with the known easy cases.
- Softened: "Ringel and Kovrizhin showed" is now "argued" (it is a physics argument, not a theorem).
- Corrected: 10^31 wording (two years vs all history).
- Dropped from the article, kept below: "my read" verdict paragraph (rewritten as the conclusion); tensor-network methods also struggling with quantum Hall states [4]; the Ringel and Kovrizhin remark that the link is "intriguing" [4]; Lloyd's biography beyond his post and field [12]; 25th Solvay Conference date (October 2011) [6]; Aaronson quote "it's not ill-defined; it's just ridiculously hard!" (paraphrased) [8]; free fermions named as the easy case (now "certain special kinds of particle system") [6]; Vazza's title wording "nearly impossible" [7].
- Dropped from the text, kept below: Lloyd calling the lower-bound reading "uncontroversial" [1]; Aaronson pasting the abstract and asking readers to judge [8]; the remark that Troyer and Wiese's proof covered a method used "for decades" [3]; Ringel and Kovrizhin's Oxford affiliation [4].
- Dropped: Lloyd's order of work "1999 paper came first, universe version in 2001" [1, 2] (the order is kept, the years are in the table).

## Cold-reader assessment
- The speed limit sentence (pi times Planck's constant) is the densest; a reader can skip it without losing the thread.
- "Quantized gravitational response" is still hard. It is explained only as sideways heat flow in fixed steps.
- P versus PSPACE is named and not explained.
- "Complex numbers" gets only a one-line gloss.

## Moved from the article
### Content kit
#### 60-second script

Could a computer simulate the whole universe? One MIT physicist put a number on it.

In 2002 Seth Lloyd worked out that the universe can have done at most 10^120 operations on 10^90 bits. [1] Every computer humans built up to 2001 did about 10^31, on his high estimate. [1] That's 89 powers of ten short.

Then in 2017 came headlines saying physicists had proved we aren't in a simulation. [8] The paper studied one method for simulating quantum matter and said the general question "remains unclear". [5]

The real catch is quantum. Classical computers are widely believed to struggle with entangled systems, but nobody has proved it. [6] A quantum computer, Lloyd says, can simulate any local system. [1]

So the bill is huge, the host would need quantum hardware, and nobody has costed a rough-detail version. That's an open question, not a verdict.

##### Slide outline

1. Title over the two-bar chart
2. Lloyd's two limits: energy sets speed, entropy sets memory [1]
3. 10^120 operations, 10^90 bits [1]
4. 10^31: every human computer to 2001 [1]
5. What "sign problem" means [4, 9]
6. Troyer and Wiese: NP-hard [3]
7. Ringel and Kovrizhin 2017: the real claim [4, 5]
8. The headline and the reply [8]
9. Classical cost estimates that shrank [10]
10. What a quantum host fixes, and what it doesn't [1, 7]
11. The missing number: cost of an approximate run
12. Rating: Contested, simulation link None

##### Short quotes

Each is matched against its source by the page checker.

> "widely believed but unproven" [6]

> "almost certainly unattainable" [3]

> "remains unclear" [5]

> "a strong indication" [1]

> "is certainly not a digital computer running Linux or Windows" [1]

> "yet Nature provides answers" [6]

> "universes with very different physical properties" [7]

> "it's not ill-defined; it's just ridiculously hard!" [8]

##### Visual ideas

- The two-bar chart at the top. Drawn for this project, so it's free to use.
- A zoom ladder from one bit to 10^90 bits, one rung per ten powers. Needs drawing; uses [1].
- A negative-sign cancellation sketch: many positive and negative terms nearly cancelling to leave a small answer. Needs drawing; uses [9].
- A timeline of the supremacy cost estimates from 10,000 years to seconds. Needs drawing; uses [10].
- Journal figures belong to their publishers. Ask before reusing.

### Existing media
I haven't watched or read any of these in full. What I know of each comes from the pages I opened, and none of it is evidence.

Programming the Universe (2006) is Lloyd's popular book. [11] Wikipedia says it proposes that the universe is a quantum computer and that entropy can be seen as a phenomenon of information. [11] I read about the book, not the book.

Scott Aaronson's blog post "Because you asked: the Simulation Hypothesis has not been falsified; remains unfalsifiable" (2017) is the closest thing I found to a reply to the "proved we're not simulated" headlines. [8] It's an expert's opinion piece. He gives four separate reasons the paper can't carry that conclusion, each fatal alone, and I use it here as a guide to the arguments, not as data. [8]

Overdone, in my view: the "scientists prove we aren't in a simulation" headline. Aaronson quotes one for the 2017 paper, and Vazza's 2025 title says "nearly" impossible. [7, 8] What I couldn't find is a piece that lays Lloyd's count, the sign-problem proofs and the supremacy cost revisions side by side and says which one limits which kind of host. I haven't searched video sites or podcasts, and I opened none.

### Rabbit holes
- If the universe is information, what's the unit? See [PHY-10](phy-10-digital-physics.md) for digital physics and whether any version has made a prediction.
- Lloyd's bit counts and Vazza's both rest on the idea that information has an energy cost. [PHY-14](phy-14-infodynamics.md) covers Landauer's heat cost and the claims built on it. Compare also [PHY-6](phy-6-holographic-principle.md) on the holographic bound, which sets Lloyd's 10^120 bit figure. [1]
- The energy bill for a universe-sized run is AGN-1, in [the case-against file](../topics/case-against.md). A different kind of limit, from logic and not from physics, is in [AGN-4](agn-4-godel-proof.md).
- Lloyd's bound is on a machine that tracks everything. Is there a lower bound for tracking only what observers measure? My speculation: it depends on how much of the world's state must stay consistent when nobody is looking, and I found no one who has worked this out.
- The sign problem and the gravitational response share a mathematical language, and Ringel and Kovrizhin call the link "intriguing". [4] Whether it points to anything about nature's own computation is open.
- Hypothesis [A](../topics/hypothesis-a-llms-drive-organisms.md) (language models drive organisms) and [B](../topics/hypothesis-b-thinking-in-words.md) (thinking in words) don't change these numbers. Whatever runs them still sits on the host's hardware. That's my view.

### Source access notes
What I couldn't open or settle:

- Lloyd's paper was read from the arXiv version (v1, October 2001), not the Physical Review Letters text, and I stopped before its last pages. Whether the published numbers differ is unchecked. His 1999 paper was read as an abstract only.
- Troyer and Wiese were read as an abstract. I didn't read the proof.
- Ringel and Kovrizhin were read in the arXiv PDF in part, up to the discussion section. The journal version was read as its abstract in the Europe PMC feed. The Science website and the PMC page itself didn't open.
- Preskill's talk was read in part. Feynman's 1982 paper, which the topic entry mentions, didn't open (Springer returned a challenge page), so I haven't checked what it says.
- The supremacy figures come from Wikipedia, which cites sources I didn't open. I haven't read the Google or IBM papers.
- The article that Aaronson quotes for the "proof we are NOT living in a simulation" headline wasn't opened, so I can't say which outlets ran it.
- Vazza's paper was read in part. His table lists the system size of the full universe as 4.47 x 10^31 cm, while the text gives the observable radius as 14.3 Gpc, which is about 4.4 x 10^28 cm. That looks like a typo in the table, and I didn't trace its effect on the bit count. His 3.5 x 10^124 bits and Lloyd's 10^120 differ by about four powers of ten. Lloyd says he ignores factors such as 2 pi and uses a rough age of 10^10 years, but I didn't trace the whole gap.
- I haven't read the Edge and Brown commentary on Vazza, so the reply to Vazza is not covered here.
- Status for 2026: I found no new paper on the cost of an approximate simulation. That could be a gap in my search.
- I haven't read Programming the Universe, and I opened no film, video or podcast.

### Other
Original verdict:

The arithmetic is solid. Lloyd's bounds follow from the speed limit that energy sets on any operation, the entropy limit on memory, and the standard big-bang model. [1] What's open is the claim behind AGN-8: that classical computers can't efficiently follow a highly entangled quantum system. Preskill calls that "widely believed but unproven". [6] The 2017 paper by Ringel and Kovrizhin (AGN-3) is a narrow result about one family of methods. It doesn't say the universe can't be simulated. [4, 5]

My read: the cost argument works against a classical computer made of our physics, and says little against a quantum computer or a host with different rules. Lloyd himself wrote that quantum computers can simulate any physical system that evolves by local interactions, so the same paper that sets the price also names the machine that could pay it. [1]

The simulation link is None. A price list for a hypothetical host isn't evidence for or against the host.

As of late 2026 I found no paper that costs a simulation which tracks only what observers measure. The 10^120 count is for tracking everything. [1]

Original "In plain words":

Think of a map that has to be as detailed as the land. A map of a country can be drawn at 1:1 only if you have a second country the same size to draw it on. That's the Lloyd bound. A universe-sized copy needs at least as many memory cells as the universe has, and a copy inside the original runs out of room.

Quantum complexity is a different problem. Imagine the land is a maze whose walls move to match what you do. A pen-and-paper mapmaker gets nowhere, because every step changes the maze. A mapmaker who is allowed to build with the same moving walls has no such trouble. A classical computer is the pen and paper, and a quantum computer is the moving walls.

The picture breaks in two places. A real simulation could be a rough map that only fills in detail where someone looks, and nobody has costed that. And "same-sized country" assumes the host has our physics. A host with a bigger or differently built universe isn't bound by Lloyd's numbers.

Original "People and story" (parts dropped or compressed):

Seth Lloyd is a professor of mechanical engineering at MIT. [12] He took a physics PhD at Rockefeller University in 1988 under Heinz Pagels, did postdoctoral work with Murray Gell-Mann at Caltech, then worked on quantum computation at Los Alamos before joining MIT in 1994. [12] He's known for work on designs for quantum computers and on quantum error correction. [12] His 1999 paper on the limits of an "ultimate laptop" came first, and the universe-sized version followed in 2001. [1, 2]

The sign problem has a longer history than the simulation debate. Troyer and Wiese's 2004 proof was a computer-science result placed inside a physics problem: it showed that a method physicists had used for decades couldn't be fixed in general unless NP problems are easy. [3] Ringel and Kovrizhin, at Oxford's Rudolf Peierls Centre when they wrote it, tied that wall to a property of matter, the thermal Hall response. [4] The journal version carries the longer title with "and quantum complexity". [5]

John Preskill's 2012 review began as a rapporteur talk at the 25th Solvay Conference on Physics, held in October 2011. [6] It's the source for the phrase "widely believed but unproven". [6]

In October 2017 the computer scientist Scott Aaronson wrote that a rash of popular articles had followed the Science Advances paper, one headed "Researchers claim to have found proof we are NOT living in a simulation". [8] He pasted the abstract and asked readers to judge for themselves. [8] I didn't open the article he quotes, so what any outlet said beyond that headline is unchecked.

Original "What would prove it wrong":

#### Already tried

- Look for a general fix to the sign problem in fermionic Monte Carlo. Troyer and Wiese showed any generic fix would solve NP, so none is expected. [3]
- Look for a sign-free local formulation of bosonic quantum Hall systems. Ringel and Kovrizhin showed a local change of variables can't do it when the thermal Hall response is quantized. [4, 5]
- Test the idea that quantum machines beat classical ones on a defined task. The supremacy claims since 2019 have been challenged with better classical methods, so the question is still open. [10]

##### Not yet run

- Cost an approximate simulation. Take Lloyd's method and count only the operations needed to reproduce what a given set of observers can measure, then compare with 10^120. [My suggestion. No such study found.]
- Settle the quantum-versus-classical question itself. Aaronson says an unconditional proof that quantum computers can't be simulated classically has no hope until a famous open problem about complexity classes (P versus PSPACE) is solved. [8]
- Work out the overhead of simulating the Standard Model on a quantum computer. Lloyd says this "could be answered using current techniques" and that quantum gravity must wait for a theory. [1]
- Check whether the sign-problem wall holds for non-local algorithms, which Ringel and Kovrizhin leave open. [4]

Tensor-network remark: Ringel and Kovrizhin note that tensor-network methods, which avoid the sign problem by design, also struggle with the same quantum Hall states. [4]

Original studies table:

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Lloyd [2] | 2000 | Bounds on speed and memory from energy and entropy | A 1 kg, 1 litre "ultimate laptop" | Limits set by the speed of light, the quantum scale and gravity | Not applicable: a calculation |
| Lloyd [1] | 2002 | The same bounds applied to the universe, using the standard big-bang model | The whole universe | No more than about 10^120 operations on about 10^90 bits | Not applicable. Vazza reuses Lloyd's black-hole limits [7] |
| Troyer and Wiese [3] | 2005 | Proof of computational hardness | Fermionic quantum Monte Carlo | Sign problem is NP-hard, so a generic fix is "almost certainly unattainable" | Not applicable: a proof |
| Preskill [6] | 2012 | Review of what's believed about classical and quantum complexity | A survey talk | Hardness "widely believed but unproven" | Not applicable |
| Ringel and Kovrizhin [4, 5] | 2017 | Arguments in physics: quantized gravitational responses and sign-free QMC | Bosonic systems, local QMC | Obstruction to local sign-free QMC; generic case "unclear" | Not applicable. I didn't look for follow-ups |
| Google, IBM and others [10] | 2019 to 2024 | Quantum supremacy claims and classical rebuttals | 53 qubits and later | Classical cost estimates fell from 10,000 years to days to seconds | Contested, per the Wikipedia summary |
| Vazza [7] | 2025 | Information bounds plus the heat cost of erasing bits | Universe, Earth, low-detail Earth | About 3.5 x 10^124 bits for the full universe | Critique posted; see the case-against file |

None of the rows is an experiment on a simulation. They are calculations and proofs about what a host would need.

## Sources moved here
None

## QC pass
- Link rating reason in front matter rewritten: "none of them rules one out" was wrong, since Vazza rules out a same-physics host. Rating unchanged.
- Reworded the uncited "published reply" sentence and its pointer phrasing; the dispute is covered with its sources on opn-5.
- "Bostrom agreed with the physicists" (2003 came before Lloyd's and Vazza's debate as framed) changed to "Bostrom granted the point".
- Checked against [1], [6], [8], [10] and [13]: the order-of-magnitude caveat, the quantum-computer lower bound, the book analogy, Aaronson's four gaps, the Google and IBM estimates and the Bostrom passages hold up.
