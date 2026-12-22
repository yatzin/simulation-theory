---
id: agn-2
title: Could any computer simulate the whole universe?
covers: [agn-2, agn-3, agn-8]
updated: 2026-12-22
phenomenon: {rating: Contested, reason: "Lloyd's count of what the universe holds is standard-physics arithmetic. The claim that classical computers can't handle quantum systems is, in Preskill's words, widely believed but unproven."}
link: {rating: None, reason: "These papers say what a host computer would need. They don't show that a host exists, and none of them rules one out."}
art: {file: agn-2.svg, alt: "Two horizontal bars on a scale where each step is ten times more. A short pale bar for all human computers up to 2001 reaches 10^31 operations. A long yellow bar for the most the universe can have done since the big bang reaches 10^120. A bracket under both reads 89 powers of ten apart.", caption: "Seth Lloyd's counts, drawn on a scale where each step right is ten times more. Human computers up to 2001 are his deliberately high estimate."}
sources:
  1: {title: "Computational capacity of the universe", who: "Seth Lloyd, Physical Review Letters (arXiv v1 read)", year: 2002, url: "https://arxiv.org/pdf/quant-ph/0110141", read: part}
  2: {title: "Ultimate physical limits to computation (abstract page)", who: "Seth Lloyd, Nature", year: 2000, url: "https://arxiv.org/abs/quant-ph/9908043", read: abstract}
  3: {title: "Computational complexity and fundamental limitations to fermionic quantum Monte Carlo simulations (abstract page)", who: "Matthias Troyer and Uwe-Jens Wiese, Physical Review Letters", year: 2005, url: "https://arxiv.org/abs/cond-mat/0408370", read: abstract}
  4: {title: "Quantized gravitational responses and the sign problem (arXiv version)", who: "Zohar Ringel and Dmitry Kovrizhin", year: 2017, url: "https://arxiv.org/pdf/1704.03880", read: part}
  5: {title: "Quantized gravitational responses, the sign problem, and quantum complexity (journal version, Europe PMC full-text feed)", who: "Zohar Ringel and Dmitry Kovrizhin, Science Advances", year: 2017, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5617380/fullTextXML", read: abstract}
  6: {title: "Quantum computing and the entanglement frontier", who: "John Preskill, rapporteur talk at the 25th Solvay Conference", year: 2012, url: "https://arxiv.org/pdf/1203.5813", read: part}
  7: {title: "Astrophysical constraints on the simulation hypothesis for this Universe: why it is (nearly) impossible that we live in a simulation", who: "Franco Vazza, Frontiers in Physics (arXiv version read)", year: 2025, url: "https://arxiv.org/pdf/2504.08461", read: part}
  8: {title: "Because you asked: the Simulation Hypothesis has not been falsified; remains unfalsifiable", who: "Scott Aaronson, Shtetl-Optimized blog", year: 2017, url: "https://www.scottaaronson.com/blog/?p=3482", read: part}
  9: {title: "Numerical sign problem", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Numerical_sign_problem", read: part}
  10: {title: "Quantum supremacy", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Quantum_supremacy", read: part}
  11: {title: "Programming the Universe", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Programming_the_Universe", read: part}
  12: {title: "Seth Lloyd", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Seth_Lloyd", read: part}
---
## Hook

Because the count is enormous and it still settles less than it seems to. In 2002 the MIT physicist Seth Lloyd worked out that the universe can have done at most 10^120 operations on 10^90 bits since the big bang. [1] All human computers up to 2001, on his deliberately high estimate, managed about 10^31 operations. [1] A computer built inside a universe like ours can't hold a full-detail copy of it. The papers don't show that a quantum host, or a host with different physics, couldn't. [1, 6, 7]

## Verdict

The arithmetic is solid. Lloyd's bounds follow from the speed limit that energy sets on any operation, the entropy limit on memory, and the standard big-bang model. [1] What's open is the claim behind AGN-8: that classical computers can't efficiently follow a highly entangled quantum system. Preskill calls that "widely believed but unproven". [6] The 2017 paper by Ringel and Kovrizhin (AGN-3) is a narrow result about one family of methods. It doesn't say the universe can't be simulated. [4, 5]

My read: the cost argument works against a classical computer made of our physics, and says little against a quantum computer or a host with different rules. Lloyd himself wrote that quantum computers can simulate any physical system that evolves by local interactions, so the same paper that sets the price also names the machine that could pay it. [1]

The simulation link is None. A price list for a hypothetical host isn't evidence for or against the host.

As of late 2026 I found no paper that costs a simulation which tracks only what observers measure. The 10^120 count is for tracking everything. [1]

## The theory

Lloyd's idea is that every physical system stores information and changes it as it evolves, so physics sets how much it can store and how fast it can process. [1] Two limits do the work. Speed: the number of operations per second is at most about 2E divided by pi times h-bar, where E is the system's energy above its lowest state (the Margolus-Levitin theorem). [1] Memory: the number of bits is at most the system's entropy divided by Boltzmann's constant and the natural log of 2. [1]

Apply both to the whole universe with the standard big-bang model and you get roughly 10^120 operations on 10^90 bits using matter alone. [1] Add gravity, with the holographic principle, and the bit count rises to about 10^120 too. [1] Lloyd says the numbers can be read three ways: as an upper bound on all computation the universe has done, as a lower bound on what a quantum computer needs to simulate it, or, more controversially, as the size of the computation the universe itself is performing. [1]

Quantum complexity is the second layer. Quantum computers are believed to solve some problems that classical ones can't solve in reasonable time, though that is unproven. [6] If so, a classical machine copying nature's quantum states would need resources that grow exponentially. [6] The sign problem is where this shows up in practice. Quantum Monte Carlo, a standard classical method, produces negative or complex weights for many systems, and the sampling stops working. [4, 9] For fermions, Troyer and Wiese proved that a generic fix would solve every problem in the class NP, which makes one unlikely. [3] Ringel and Kovrizhin looked at bosons, so the trouble can't be blamed on the swapping of fermions. [4] In their systems with quantized gravitational responses such as thermal Hall conductance, no local change of variables removes the sign problem. [4, 5]

Fans of the simulation idea take the costs as a spec sheet: a universe that behaves like a quantum computer suggests a quantum-computer host. Lloyd's 2006 book Programming the Universe proposes that the universe is a quantum computer, and that it could be fully simulated on one once a theory of quantum gravity exists. [11] The summary I read doesn't say he argued that we are simulated, and I haven't read the book, so I treat the spec-sheet reading as the fans' step.

## In plain words

Think of a map that has to be as detailed as the land. A map of a country can be drawn at 1:1 only if you have a second country the same size to draw it on. That's the Lloyd bound. A universe-sized copy needs at least as many memory cells as the universe has, and a copy inside the original runs out of room.

Quantum complexity is a different problem. Imagine the land is a maze whose walls move to match what you do. A pen-and-paper mapmaker gets nowhere, because every step changes the maze. A mapmaker who is allowed to build with the same moving walls has no such trouble. A classical computer is the pen and paper, and a quantum computer is the moving walls.

The picture breaks in two places. A real simulation could be a rough map that only fills in detail where someone looks, and nobody has costed that. And "same-sized country" assumes the host has our physics. A host with a bigger or differently built universe isn't bound by Lloyd's numbers.

## Evidence for

This is the best case that a full simulation of our universe can't be run. It is a case about the cost, and it applies to a host with our physics.

### The memory count has no slack

Lloyd's 10^90 bits is every degree of freedom of every particle in the universe, used as memory. [1] A simulation that tracks everything needs at least that many bits. [1] If gravity is counted with the holographic principle, the figure is about 10^120 bits. [1] My reasoning: a universe like ours can't contain a computer with more memory than the universe has, so it can't hold a full-detail copy of itself.

### The operations gap is 89 powers of ten

Lloyd's upper limit on operations is about 10^120 since the big bang. [1] He estimated that all man-made computers had done no more than about 10^31 operations over the previous two years, and about twice that in all of history. [1] That's a gap of roughly 89 powers of ten, and Lloyd says he erred "on the high side". [1]

### The energy bill

Vazza uses a related information bound plus the minimum heat cost of erasing a bit. For the visible universe he gets about 3.5 x 10^124 bits and about 8.9 x 10^108 erg to encode them, against about 2.7 x 10^78 erg of energy in the universe itself. [7] That is AGN-1, and [the case-against file](../topics/case-against.md) holds the critics' replies. I don't repeat them here. The point for this page: Vazza builds on Lloyd's black-hole computing limits. [7] My reading is that the two papers aren't fully independent checks.

### The sign problem is a proven wall for one method

Troyer and Wiese proved that the sign problem in fermionic quantum Monte Carlo is NP-hard, so a generic fix would also solve every problem in NP. [3] The numerical sign problem is listed as one of the major unsolved problems in many-particle physics, and it blocks calculations in condensed matter, nuclear and field theory. [9] Ringel and Kovrizhin found the same wall for bosons with quantized gravitational responses, and note that tensor-network methods, which avoid the sign problem by design, also struggle with the same quantum Hall states. [4]

### Nature seems to solve problems we can't

Preskill asks whether Nature already does tasks "beyond what can be simulated efficiently by classical computers". [6] He points to strongly correlated materials and complex molecules, where there are many mathematical questions we can't answer, "yet Nature provides answers". [6]

## Evidence against

This is why the cost case is weaker than it looks, strongest first.

### The same papers name a machine that can do it

Lloyd says quantum computers can simulate any physical system with local interactions using the same number of degrees of freedom, with operations that grow in proportion to the time simulated. [1] He calls the lower-bound reading of his numbers uncontroversial and adds that quantum computers' ability to simulate local theories is "a strong indication" that quantum gravity can be simulated too. [1] Preskill agrees that even quantum gravity "may be governed by a local Hamiltonian", and so allow efficient simulation by a quantum computer. [6] Both statements are expectations. Neither author had a finished theory of quantum gravity. [1, 6]

### The hardness is believed, not proven

Preskill's own wording is that the hardness of simulating entangled systems is "widely believed but unproven". [6] He lists special cases where classical simulation is known to be easy, such as free fermions. [6] Estimates also move. Google's 2019 claim that a 53-qubit run would take a supercomputer 10,000 years was answered by IBM, which said 2.5 days on its own machine, and Google's team later estimated six seconds on the Frontier supercomputer using better tensor-network methods. [10] That page is secondary, but it shows how quickly "classically impossible" can shrink.

### The 2017 paper is narrower than its headlines

Ringel and Kovrizhin study one framework, local sign-free quantum Monte Carlo, and say they don't address non-local methods such as determinant QMC or cluster algorithms. [4] Their abstract says that whether a fundamental obstruction exists in generic quantum systems "remains unclear". [4, 5] They also write that establishing an obstruction to classical simulation "is a rather ill-defined task". [4] Nothing in the paper mentions a simulated universe. [4, 5]

### The numbers assume full detail and our physics

My reasoning: Lloyd's count is for a machine that follows the exact time evolution of everything. [1] I found no paper that applies his method to a rougher simulation that only fills in what observers measure, so the number for that case is unknown, and it's the number that matters for the simulation idea. Vazza's lowest-resolution Earth case is the nearest attempt, and it is also AGN-1 territory. [7]

The bound also assumes our physics. Vazza's abstract limits its claim to a host that shares our properties, and says "universes with very different physical properties" could do it. [7] Lloyd's numbers don't bind a host with different laws.

### Lloyd's third reading is his own caveat

Lloyd says the idea that the universe actually performs these operations is "more controversial". [1] He writes that the universe "is certainly not a digital computer running Linux or Windows", though it does process information in a systematic way. [1] The bound on what's possible stands on firmer ground than any claim about what's running.

## Existing studies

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

## What people get wrong

The popular version on the left, and what the sources I opened say.

| The claim | What the source shows | Source |
|---|---|---|
| "Physicists proved in 2017 that we aren't in a simulation." | The abstract is about one family of methods and says the generic question "remains unclear". A computer scientist's reply the same year quotes one such headline and says the paper doesn't claim it. | Ringel and Kovrizhin [4, 5]; Aaronson [8] |
| "10^120 is what it costs to simulate the universe." | It's a lower bound for a full-detail quantum simulation. Nobody I found has worked out the cost of an approximate one. | Lloyd [1] |
| "Classical computers provably can't simulate quantum systems." | Preskill calls it widely believed but unproven, and some quantum-supremacy cost estimates have dropped sharply. | Preskill [6]; Wikipedia [10] |
| "The sign problem shows nature can't be computed." | It's a proven hardness for one method on fermions, and the general problem has no known fix, but there are solutions "in specific cases". It says nothing about nature doing the impossible. | Troyer and Wiese [3]; Wikipedia [9] |
| "Lloyd says the universe is a simulation." | His paper says the universe is a physical system with a computational capacity, and calls the reading that it is a computer "more controversial". | Lloyd [1] |
| "A quantum host removes the problem." | It removes the exponential scaling. It doesn't remove the memory and energy bounds, which Vazza says hold "regardless of the actual technique" used. | Lloyd [1]; Vazza [7] |

## People and story

Seth Lloyd is a professor of mechanical engineering at MIT. [12] He took a physics PhD at Rockefeller University in 1988 under Heinz Pagels, did postdoctoral work with Murray Gell-Mann at Caltech, then worked on quantum computation at Los Alamos before joining MIT in 1994. [12] He's known for work on designs for quantum computers and on quantum error correction. [12] His 1999 paper on the limits of an "ultimate laptop" came first, and the universe-sized version followed in 2001. [1, 2]

The sign problem has a longer history than the simulation debate. Troyer and Wiese's 2004 proof was a computer-science result placed inside a physics problem: it showed that a method physicists had used for decades couldn't be fixed in general unless NP problems are easy. [3] Ringel and Kovrizhin, at Oxford's Rudolf Peierls Centre when they wrote it, tied that wall to a property of matter, the thermal Hall response. [4] The journal version carries the longer title with "and quantum complexity". [5]

John Preskill's 2012 review began as a rapporteur talk at the 25th Solvay Conference on Physics, held in October 2011. [6] It's the source for the phrase "widely believed but unproven". [6]

In October 2017 the computer scientist Scott Aaronson wrote that a rash of popular articles had followed the Science Advances paper, one headed "Researchers claim to have found proof we are NOT living in a simulation". [8] He pasted the abstract and asked readers to judge for themselves. [8] I didn't open the article he quotes, so what any outlet said beyond that headline is unchecked.

## Existing media

I haven't watched or read any of these in full. What I know of each comes from the pages I opened, and none of it is evidence.

Programming the Universe (2006) is Lloyd's popular book. [11] Wikipedia says it proposes that the universe is a quantum computer and that entropy can be seen as a phenomenon of information. [11] I read about the book, not the book.

Scott Aaronson's blog post "Because you asked: the Simulation Hypothesis has not been falsified; remains unfalsifiable" (2017) is the closest thing I found to a reply to the "proved we're not simulated" headlines. [8] It's an expert's opinion piece. He gives four separate reasons the paper can't carry that conclusion, each fatal alone, and I use it here as a guide to the arguments, not as data. [8]

Overdone, in my view: the "scientists prove we aren't in a simulation" headline. Aaronson quotes one for the 2017 paper, and Vazza's 2025 title says "nearly" impossible. [7, 8] What I couldn't find is a piece that lays Lloyd's count, the sign-problem proofs and the supremacy cost revisions side by side and says which one limits which kind of host. I haven't searched video sites or podcasts, and I opened none.

## What would prove it wrong

### Already tried

- Look for a general fix to the sign problem in fermionic Monte Carlo. Troyer and Wiese showed any generic fix would solve NP, so none is expected. [3]
- Look for a sign-free local formulation of bosonic quantum Hall systems. Ringel and Kovrizhin showed a local change of variables can't do it when the thermal Hall response is quantized. [4, 5]
- Test the idea that quantum machines beat classical ones on a defined task. The supremacy claims since 2019 have been challenged with better classical methods, so the question is still open. [10]

### Not yet run

- Cost an approximate simulation. Take Lloyd's method and count only the operations needed to reproduce what a given set of observers can measure, then compare with 10^120. [My suggestion. No such study found.]
- Settle the quantum-versus-classical question itself. Aaronson says an unconditional proof that quantum computers can't be simulated classically has no hope until a famous open problem about complexity classes (P versus PSPACE) is solved. [8]
- Work out the overhead of simulating the Standard Model on a quantum computer. Lloyd says this "could be answered using current techniques" and that quantum gravity must wait for a theory. [1]
- Check whether the sign-problem wall holds for non-local algorithms, which Ringel and Kovrizhin leave open. [4]

## Rabbit holes

- If the universe is information, what's the unit? See [PHY-10](phy-10-digital-physics.md) for digital physics and whether any version has made a prediction.
- Lloyd's bit counts and Vazza's both rest on the idea that information has an energy cost. [PHY-14](phy-14-infodynamics.md) covers Landauer's heat cost and the claims built on it. Compare also [PHY-6](phy-6-holographic-principle.md) on the holographic bound, which sets Lloyd's 10^120 bit figure. [1]
- The energy bill for a universe-sized run is AGN-1, in [the case-against file](../topics/case-against.md). A different kind of limit, from logic and not from physics, is in [AGN-4](agn-4-godel-proof.md).
- Lloyd's bound is on a machine that tracks everything. Is there a lower bound for tracking only what observers measure? My speculation: it depends on how much of the world's state must stay consistent when nobody is looking, and I found no one who has worked this out.
- The sign problem and the gravitational response share a mathematical language, and Ringel and Kovrizhin call the link "intriguing". [4] Whether it points to anything about nature's own computation is open.
- Hypothesis [A](../topics/hypothesis-a-llms-drive-organisms.md) (language models drive organisms) and [B](../topics/hypothesis-b-thinking-in-words.md) (thinking in words) don't change these numbers. Whatever runs them still sits on the host's hardware. That's my view.

## Content kit

### 60-second script

Could a computer simulate the whole universe? One MIT physicist put a number on it.

In 2002 Seth Lloyd worked out that the universe can have done at most 10^120 operations on 10^90 bits. [1] Every computer humans built up to 2001 did about 10^31, on his high estimate. [1] That's 89 powers of ten short.

Then in 2017 came headlines saying physicists had proved we aren't in a simulation. [8] The paper studied one method for simulating quantum matter and said the general question "remains unclear". [5]

The real catch is quantum. Classical computers are widely believed to struggle with entangled systems, but nobody has proved it. [6] A quantum computer, Lloyd says, can simulate any local system. [1]

So the bill is huge, the host would need quantum hardware, and nobody has costed a rough-detail version. That's an open question, not a verdict.

### Slide outline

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

### Short quotes

Each is matched against its source by the page checker.

> "widely believed but unproven" [6]

> "almost certainly unattainable" [3]

> "remains unclear" [5]

> "a strong indication" [1]

> "is certainly not a digital computer running Linux or Windows" [1]

> "yet Nature provides answers" [6]

> "universes with very different physical properties" [7]

> "it's not ill-defined; it's just ridiculously hard!" [8]

### Visual ideas

- The two-bar chart at the top. Drawn for this project, so it's free to use.
- A zoom ladder from one bit to 10^90 bits, one rung per ten powers. Needs drawing; uses [1].
- A negative-sign cancellation sketch: many positive and negative terms nearly cancelling to leave a small answer. Needs drawing; uses [9].
- A timeline of the supremacy cost estimates from 10,000 years to seconds. Needs drawing; uses [10].
- Journal figures belong to their publishers. Ask before reusing.

## Sources and gaps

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
