# The case against

[Back to TOPICS.md](../TOPICS.md)

Note on the format: for this theme, "Why it might point to a simulation" holds the pro-simulation reply or the way the objection can be turned round. "Best counterargument" holds the strongest form of the objection and how solid it is.

<a id="agn-1"></a>

### AGN-1. Energy and computing cost: Vazza 2025
- **What it is:** Vazza (Frontiers in Physics, April 2025) uses the holographic bound and the information-energy link to estimate what it would cost to simulate the visible Universe, Earth only, or a low-resolution Earth. His Table 1 gives about 3.5e124 bits and 8.9e108 erg for the full-resolution Universe, about 9.8e74 bits and 3.0e59 erg for a full-resolution Earth (the paper's text, equation 13, gives 2.55e59 erg for the same case, an internal mismatch), and about 1.65e51 bits and 4.3e35 erg for a low-resolution Earth fixed by neutrino data.
- **Why it might point to a simulation:** The paper itself says only that a Universe "sharing the same properties" can't do it, and that "universes with very different physical properties" could. A simulator needn't render everything: Vazza's own footnote 4 concedes a skilled simulator could fake the astronomical data fed to astrophysicists, which means a cheap, local, on-demand rendering isn't ruled out by the calculation. Critics (Edge and Brown) have a published Frontiers commentary, 21 April 2026, which argues his target is broader than Bostrom's and says it doesn't assess the numbers; Bostrom's 2025 FAQ also says critiques assuming a fully comprehensive simulation "miss the point".
- **Best counterargument:** The calculation is simple physics (Bekenstein/holographic bound plus the minimum entropy per bit flip), and it gets very large numbers even for the cheapest case, e.g. initialising an Earth simulation costs about the energy needed to unbind the Milky Way, and the same again every timestep. The weak point isn't the arithmetic but the choice of resolution: the result depends on assuming a simulator that must resolve everything at fixed fine scale. It is a paper by one author in a mid-tier journal with a posted commentary, and I found no confirmed rebuttal. Popular misreading: "science proves we aren't in a simulation." The paper's own abstract limits the claim to hosts with the same physics.
- **Evidence label:** Contested
- **Sources:** [Vazza, Astrophysical constraints on the simulation hypothesis, 2025](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1561873/pdf); [Vazza, arXiv preprint 2504.08461, 2025](https://arxiv.org/abs/2504.08461); [Edge and Brown, Physicists Keep Refuting the Wrong Simulation Hypothesis, 2026](https://simulism.substack.com/p/physicists-keep-refuting-the-wrong) (fringe); [Edge and Brown, Commentary on Vazza, Frontiers in Physics, 2026](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2026.1808725/full)
- **Deep-dive questions:** Does the cost fall sharply if the simulator only renders what observers measure, and what does that do to "the physics is consistent everywhere"?; Does Vazza's holographic bit count apply to a quantum computer host, or only to classical bit counting?; What did the posted Frontiers commentary say, and did Vazza reply?

<a id="agn-2"></a>

### AGN-2. Lloyd's computational capacity of the universe
- **What it is:** Lloyd (PRL 2002) works out how much information the universe can register and how many operations it can have performed, treating the universe as a physical system. His result: no more than 10^120 operations on 10^90 bits over its history.
- **Why it might point to a simulation:** Turned round, it says the universe is a computation of bounded size, which is what a simulated universe would look like: finite bits and finite operations. It also gives a ceiling any same-physics host can't beat, which makes it the baseline Vazza-style arguments build on.
- **Best counterargument:** Lloyd's paper counts the universe's own capacity; it doesn't claim anything about being simulated, and a simulator in a larger or differently-built host isn't bound by it. A host of the same physics, though, can't simulate a full copy of our universe inside a smaller part of itself. The numbers are standard-physics estimates, so the objection is solid as far as same-physics hosts go and silent otherwise.
- **Evidence label:** Established
- **Sources:** [Lloyd, Computational capacity of the universe, 2001/2002](https://arxiv.org/abs/quant-ph/0110141); [Vazza, Astrophysical constraints on the simulation hypothesis, 2025](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1561873/pdf)
- **Deep-dive questions:** How much of Lloyd's 10^120 is needed to simulate only the observed part of the world with approximate physics?; Does the holographic bound change the bit count that Lloyd's method gives?

<a id="agn-3"></a>

### AGN-3. Ringel and Kovrizhin 2017: sign problem and quantum complexity
- **What it is:** The paper (arXiv 1704.03880, Science Advances 2017) shows that quantized gravitational responses, such as thermal Hall conductance, block "local sign-free" quantum Monte Carlo for bosonic systems. It ties a specific physical property to a specific failure of one family of classical simulation methods.
- **Why it might point to a simulation:** If some physics really can't be simulated by classical Monte Carlo, a simulator would need quantum hardware, which is no obstacle in principle; the paper pushes the question toward "what sort of computer is the host?" and not toward "no host."
- **Best counterargument:** The paper doesn't say the universe can't be simulated. Its abstract is about a restricted class (bosonic systems, local sign-free QMC representations), and it says the question of a fundamental obstruction in generic quantum systems "remains unclear." Popular misreading: "proof we're not in a simulation." The abstract has no such claim, and I did not open the 2017 press release or news pieces, so what any particular outlet said is unchecked. Aaronson's 3 Oct 2017 blog post (opened) quotes one such headline, "Researchers claim to have found proof we are NOT living in a simulation," and says the paper doesn't claim it. The paper was published in Science Advances 3(9), 2017 under the title "Quantized gravitational responses, the sign problem, and quantum complexity" (confirmed from the Europe PMC record). See the deep dive agn-2-can-a-computer-simulate-physics.
- **Evidence label:** Established
- **Sources:** [Ringel and Kovrizhin, Quantized gravitational responses and the sign problem, 2017](https://arxiv.org/abs/1704.03880); [Preskill, Quantum computing and the entanglement frontier, 2012](https://arxiv.org/abs/1203.5813)
- **Deep-dive questions:** Which news stories wrote "not a simulation" and what did the authors say about it?; Does a quantum-computer host remove the obstruction, and would that host be bounded by the same energy argument?

<a id="agn-4"></a>

### AGN-4. Goedel-style limits: Faizal, Krauss, Shabir and Marino 2025
- **What it is:** The paper (arXiv 2507.22950, J. Holography Applications in Physics 2025) argues that Goedel, Tarski and Chaitin imply a wholly algorithmic theory of everything is impossible, proposes a non-algorithmic "Meta-Theory of Everything," and concludes that because a simulation would be algorithmic, the universe can't be one.
- **Why it might point to a simulation:** Redden's reply (below) turns it round: undecidability limits what a system can prove, not what it can run. Conway's Game of Life is Turing-complete, full of undecidable questions, and still runs fine. So Goedel limits don't touch execution.
- **Best counterargument:** Redden's comment (arXiv 2512.11807, submitted 14 Nov 2025, v2 9 Dec 2026) says the authors' step from "incompleteness" to "can't execute" is unjustified unless nature actually needs undecidable propositions resolved, i.e., hypercomputation. That is the strong form of the objection: it is only valid if physics contains non-algorithmic processes, which the paper asserts and doesn't demonstrate. Hossenfelder's Nov 2025 video (read as a transcript) makes a related point: the argument assumes we can measure something provably uncomputable, and nobody has. The paper's simulation conclusion is one sentence in the abstract and one passage on its last page of text, resting on the assumption that reality is produced by the authors' own non-algorithmic meta-theory. Redden's comment has a second version dated 9 Dec 2026. See the deep dive agn-4-godel-proof.
- **Evidence label:** Contested
- **Sources:** [Faizal, Krauss, Shabir and Marino, Consequences of Undecidability in Physics on the Theory of Everything, 2025](https://arxiv.org/abs/2507.22950); [Redden, Provability vs. Execution, 2025](https://arxiv.org/abs/2512.11807v1)
- **Deep-dive questions:** Does the paper give any physical observable that requires non-algorithmic understanding?; What do the JHAP discussion and the authors' reply say?

<a id="agn-5"></a>

### AGN-5. Undecidability in physics: the spectral gap (Cubitt et al.)
- **What it is:** Cubitt, Perez-Garcia and Wolf (Nature 2015; full version Forum of Mathematics, Pi 2022) prove that deciding whether a translationally invariant 2D lattice Hamiltonian is gapped or gapless is undecidable. They build families of such Hamiltonians where the answer depends on a halting problem.
- **Why it might point to a simulation:** A running simulation never has to decide the spectral gap in general; it evolves one concrete system. The result also hints that physics has the same structure as computation (halting problems inside Hamiltonians), which fits a computational universe. It is sometimes read in the opposite direction, as proof physics exceeds computation.
- **Best counterargument:** It's a theorem about the general problem over a family of Hamiltonians in the thermodynamic limit, not about any one Hamiltonian in nature, and not about running dynamics. The abstract says nothing about simulating the universe. Solid mathematics, weak as an argument against simulation.
- **Evidence label:** Established
- **Sources:** [Cubitt, Perez-Garcia and Wolf, Undecidability of the Spectral Gap (full version), 2015/2022](https://arxiv.org/abs/1502.04573); [Redden, Provability vs. Execution, 2025](https://arxiv.org/abs/2512.11807v1)
- **Deep-dive questions:** Does undecidability of the gap show up in any physically realistic Hamiltonian?; Could a simulator be forced to hit an undecidable question in finite time for a specific system?

<a id="agn-6"></a>

### AGN-6. Church-Turing thesis, hypercomputation and Pour-El and Richards
- **What it is:** The physical Church-Turing thesis says anything physically computable is Turing-computable; the SEP entry notes ordinary computers compute only a tiny subset of all functions and asks whether physics permits more. Pour-El and Richards found computable initial data for the wave equation whose solution is not computable, and Penrose used it as a test case.
- **Why it might point to a simulation:** If the thesis holds for physics, then a Turing-complete host can in principle reproduce the universe, and the whole argument runs. Pour-El and Richards's example uses non-smooth initial data, and a simulation only needs the physics it can realise from physical, finite data.
- **Best counterargument:** If nature really used continuous reals or hypercomputation in a way that mattered, no digital simulation would capture it. The Pour-El example is the standard evidence, but Penrose himself (per the Wikipedia biography) concluded the non-smooth initial conditions make it implausible that a device could exploit this. So there's no known physical process that beats a Turing machine, and also no proof there isn't. I only checked secondary sources on Pour-El and Richards, not the 1981 paper.
- **Evidence label:** Contested
- **Sources:** [Piccinini, Computation in Physical Systems, SEP, rev. 2025](https://plato.stanford.edu/entries/computation-physicalsystems/); [Wikipedia, Marian Pour-El](https://en.wikipedia.org/wiki/Marian_Pour-El); [Wikipedia, Church-Turing thesis](https://en.wikipedia.org/wiki/Church%E2%80%93Turing_thesis)
- **Deep-dive questions:** Is there any experiment that could show nature does something non-Turing?; Do quantum field theories with infinite degrees of freedom need continuous reals in an essential way?

<a id="agn-7"></a>

### AGN-7. Chiral fermions on a lattice: Nielsen-Ninomiya
- **What it is:** The Nielsen-Ninomiya theorem (1981) says that under locality, hermiticity, translation invariance and quantized, exactly conserved charge, a lattice theory of fermions comes with equal numbers of left- and right-handed ones (fermion doubling). Wikipedia states one consequence: the Standard Model, which is chiral, can't be put on a lattice in the naive way.
- **Why it might point to a simulation:** Beane, Davoudi and Savage (2012) assume a simulation on a cubic lattice with Wilson fermions and derive observable bounds, so lattice simulations are testable. Turned round, the lattice route's difficulty with chirality is what a test would probe: if reality is a lattice, the doubling workarounds leave fingerprints.
- **Best counterargument:** The theorem is firm, but it has known evasions (Wilson, staggered, Ginsparg-Wilson, domain-wall and overlap fermions), and it only constrains lattice simulations of this kind. A host needn't use a lattice at all. Shamir (1993) showed the spectrum stays vector-like under broad assumptions, so a full chiral gauge theory on the lattice was hard at the time. Status checked in the AGN-5 deep dive: 2D chiral gauge theories have been put on a lattice (Berkowitz, Cherman and Jacobson 2023), and Kaplan (2024) proposes a route for higher dimensions that he says "can likely be achieved on a lattice". A full four-dimensional chiral Standard Model on a lattice hasn't been shown, as far as I found.
- **Evidence label:** Established
- **Sources:** [Wikipedia, Nielsen-Ninomiya theorem](https://en.wikipedia.org/wiki/Nielsen%E2%80%93Ninomiya_theorem); [Shamir, On the absence of chiral fermions in interacting lattice theories, 1993](https://arxiv.org/abs/hep-lat/9307002); [Beane, Davoudi and Savage, Constraints on the Universe as a Numerical Simulation, 2012](https://arxiv.org/abs/1210.1847)
- **Deep-dive questions:** Where do lattice chiral gauge theories stand now?; Would a non-lattice simulation (spectral, tensor-network or symbolic) face a different obstacle?

<a id="agn-8"></a>

### AGN-8. Quantum complexity and the cost of classical simulation
- **What it is:** It is widely believed, but unproven, that classical computers can't efficiently simulate highly entangled quantum systems (Preskill 2012). Simulating generic quantum states classically needs resources that grow exponentially.
- **Why it might point to a simulation:** Turned round, a universe that behaves like a quantum computer is a good fit for a quantum-computer host. This also gives the classical-simulation cost problem an exit: the host is quantum, as Feynman suggested (I did not open Feynman). The hard-to-simulate nature of our physics is a feature a simulator would have to have solved.
- **Best counterargument:** It's an argument about a classical host. A quantum host fixes the scaling, but then the energy and hardware arguments (Vazza, Lloyd) still apply to the host's own physics. Preskill's belief is explicitly unproven. Solid against a classical-computer simulator, silent otherwise.
- **Evidence label:** Contested
- **Sources:** [Preskill, Quantum computing and the entanglement frontier, 2012](https://arxiv.org/abs/1203.5813); [Ringel and Kovrizhin, Quantized gravitational responses and the sign problem, 2017](https://arxiv.org/abs/1704.03880)
- **Deep-dive questions:** Is there a clean theorem that a quantum host can simulate any quantum field theory efficiently?; What does "efficient" mean when the quantum host also has an energy budget?

<a id="agn-9"></a>

### AGN-9. Chaos and finite precision
- **What it is:** In chaotic systems tiny numerical errors grow exponentially, so a finite-precision simulation drifts from the true orbit. The shadowing lemma (Hammel, Yorke and Grebogi 1987/88) says that near a hyperbolic invariant set a numerical pseudo-orbit stays close to some true orbit.
- **Why it might point to a simulation:** A simulated world doesn't have to follow the one exact trajectory; it only has to follow a physically possible one, and shadowing says a rounded run is such a trajectory (with slightly different initial conditions). Rounding noise would look like ordinary noise to anyone inside.
- **Best counterargument:** The rigorous statement is for hyperbolic sets; for non-hyperbolic systems shadows last only finite time, and Wikipedia notes that some shadowing trajectories may not be physically realizable. Whether the real universe is shadowable over cosmological time isn't established. I only opened Wikipedia's summary of the lemma, not the papers.
- **Evidence label:** Established
- **Sources:** [Wikipedia, Shadowing lemma](https://en.wikipedia.org/wiki/Shadowing_lemma); [SEP, Chaos, rev. 2024](https://plato.stanford.edu/entries/chaos/)
- **Deep-dive questions:** Does quantum measurement noise already do the job that rounding errors would?; Could precision-induced drift ever be measurable?

<a id="agn-10"></a>

### AGN-10. Unfalsifiability: Hossenfelder and whether it's science
- **What it is:** Hossenfelder (Big Think, 2021, updated 2023) says the simulation hypothesis is unscientific: the problem isn't consciousness but that Bostrom implicitly assumes our observations can be reproduced by a different underlying algorithm, when nobody knows how to produce General Relativity and the Standard Model from one. She compares it to religion because it doesn't explain how.
- **Why it might point to a simulation:** Specific versions are testable: Beane et al. derive bounds on a cubic lattice from the cosmic-ray cutoff (b^-1 above about 10^11 GeV), and Vazza's paper is an example of physics constraining the idea. So it isn't unfalsifiable in every form.
- **Best counterargument:** Any version where the host can change the rules, or hide, is unfalsifiable by construction, and the testable versions test one narrow model (a lattice) and not the hypothesis. Hossenfelder also says that "computing the laws" in itself isn't unscientific, which narrows her complaint to the hidden-controller part. Solid as a criticism of the generic hypothesis, weaker against specific proposals. The Neukart et al. paper also proposes experiments (I opened it but only read the abstract).
- **Evidence label:** Contested
- **Sources:** [Hossenfelder, Why the simulation hypothesis is pseudoscience, Big Think, 2021/2023](https://bigthink.com/thinking/why-the-simulation-hypothesis-is-pseudoscience/); [Beane, Davoudi and Savage, Constraints on the Universe as a Numerical Simulation, 2012](https://arxiv.org/abs/1210.1847); [Neukart et al., Constraints, observations and experiments on the simulation hypothesis, 2022](https://arxiv.org/pdf/2212.04921)
- **Deep-dive questions:** Which proposed tests have actually been run, and what did they find?; Does a hypothesis that survives every test by definition belong in physics or in metaphysics (Chalmers's framing)?

<a id="agn-11"></a>

### AGN-11. The unknown-host-physics reply
- **What it is:** The reply that the base world needn't share our physics, so limits derived from our energy, entropy or computability don't bind the host. Vazza's paper states that only very different universes could host one.
- **Why it might point to a simulation:** It makes the simulation hypothesis immune to the objections from our physics. Chalmers's version has creators "outside physical space-time," so no bound derived inside applies.
- **Best counterargument:** It saves the claim and loses its content. Bostrom's argument depends on descendants of our own civilisation running ancestor simulations, which needs similar motives (Bostrom's FAQ says the paper uses ancestor simulations because the method is "more solid" there, and that the host's physics may differ); if the host is arbitrary, nothing predicts what it would run or how many runs there are, so the "most observers are simulated" count has no basis. Kipping's work adds that unproven feasibility of simulation has to enter as model uncertainty, which pushes the odds below 50%. This is my analysis, partly following those papers; no source I opened makes the "empties" argument in these words.
- **Evidence label:** Speculation
- **Sources:** [Vazza, Astrophysical constraints on the simulation hypothesis, 2025](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1561873/pdf); [Bostrom, Are You Living in a Computer Simulation?, 2003](https://simulation-argument.com/simulation.pdf); [Kipping, A Bayesian Approach to the Simulation Argument, 2020](https://arxiv.org/abs/2008.12254v1); [Chalmers, The Matrix as Metaphysics](https://consc.net/papers/matrix.html)
- **Deep-dive questions:** Is there any non-trivial statement about the host that survives "unknown physics"?; Does the Bostrom trilemma still go through without ancestor simulations?

<a id="agn-12"></a>

### AGN-12. Self-undermining scepticism
- **What it is:** If we might be simulated, then our evidence for physics, including the evidence used to argue for or against the simulation, could be fabricated. Vazza's footnote 4 concedes, for the sake of argument, that the simulator could also produce fake data to keep astrophysicists busy; he doesn't argue from it. Birch (2013) argues that Bostrom's argument needs "selective scepticism": trusting our evidence on computing limits while doubting it on our own make-up.
- **Why it might point to a simulation:** Chalmers argues the hypothesis isn't sceptical but metaphysical: if we're in a simulation, chairs and bodies are still real and many of our beliefs are still true, so the argument doesn't wreck knowledge.
- **Best counterargument:** The inference "we're simulated, so physics measurements are unreliable" cuts against using physics to argue for simulation (Bostrom's trilemma relies on forecasts about computing power), and against using it to argue against (Vazza's energy calculation, Lloyd). Chalmers's reply handles the knowledge worry but leaves open that our laws might not be the host's. The point is a logical standoff, not an empirical finding. Both sides can invoke it.
- **Evidence label:** Speculation
- **Sources:** [Chalmers, The Matrix as Metaphysics](https://consc.net/papers/matrix.html); [Vazza, Astrophysical constraints on the simulation hypothesis, 2025](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1561873/pdf)
- **Deep-dive questions:** Can any observation distinguish "simulated with our physics" from "base reality" at all?; Does a metaphysical (not sceptical) reading change what we should do?

<a id="agn-13"></a>

### AGN-13. The consciousness objection
- **What it is:** Bostrom's argument assumes substrate-independence: a suitable program would be conscious. Koch (2014 interview) says a digital simulation of a brain would never be conscious ("it's never wet inside the computer"), and Findlay, Koch, Tononi and colleagues (2024, arXiv) argue that under Integrated Information Theory two systems can be functionally equivalent without being phenomenally equivalent.
- **Why it might point to a simulation:** Hossenfelder says the simulated consciousness step is the least problematic part: consciousness could be a property of any system that processes information, and rejecting that needs an explanation. (The next step is my inference, not Hossenfelder's.) If we were simulated, our sense of being minds would itself be the evidence that simulated minds are minds. Seth makes the converse point: if digital simulation can't produce consciousness, our being conscious rules out being digitally simulated.
- **Best counterargument:** If IIT or something like it is right, a digital-computer simulation of observers produces no observers, and Bostrom's counting argument never starts. But IIT is itself disputed (a 2023 letter from 124 scholars called it pseudoscience, and one of its key predictions failed in a 2025 test, yet 44.9% of 166 consciousness researchers surveyed in 2018 to 2019 called it promising), and Koch's rejection is hardware-specific (neuromorphic hardware could be conscious). It's a serious objection to the ancestor-simulation version, not to a simulation built on different hardware.
- **Evidence label:** Contested
- **Sources:** [Koch interview, MIT Technology Review, 2014](https://www.technologyreview.com/2014/10/02/171077/what-it-will-take-for-computers-to-be-conscious/); [Findlay et al., Dissociating Artificial Intelligence from Artificial Consciousness, 2024/2025](https://arxiv.org/abs/2412.04571); [Bostrom, Are You Living in a Computer Simulation?, 2003](https://simulation-argument.com/simulation.pdf); [Hossenfelder, Big Think, 2021/2023](https://bigthink.com/thinking/why-the-simulation-hypothesis-is-pseudoscience/)
- **Deep-dive questions:** Does the objection apply to LLM-run agents (hypothesis A) if they run on ordinary digital hardware?; What would count as evidence that a given simulated mind is or isn't conscious?

<a id="agn-14"></a>

### AGN-14. Parsimony and Occam
- **What it is:** The objection that a simulation adds an extra layer (a host, a simulator, motives) to explain a world that needs only itself. Kipping (Universe 2020) gives a Bayesian version: because simulation feasibility is unproven, model uncertainty means the chance we are sims is below 50%, tending to 50% as the number of simulations grows.
- **Why it might point to a simulation:** Bostrom's counting argument is itself a parsimony move: if many simulated minds exist, "simulated" is the typical case, and "base reality" is the special one needing explanation. Kipping adds that if humanity starts running such simulations, the odds would shift sharply towards us being sims.
- **Best counterargument:** The Bayesian result depends on priors, and Bostrom, objected to equal priors (Scientific American, 2020). Bostrom's objection to equal priors is in that article: he calls the indifference step "rather shaky". The Stanford Encyclopedia says the default razor counts kinds of thing, not copies, so "many nested worlds" costs little under it; a host level and unknown physics could still count as extra kinds. It's a judgement call, not a result.
- **Evidence label:** Speculation
- **Sources:** [Kipping, A Bayesian Approach to the Simulation Argument, 2020](https://arxiv.org/abs/2008.12254v1); [Bostrom, Are You Living in a Computer Simulation?, 2003](https://simulation-argument.com/simulation.pdf)
- **Deep-dive questions:** What prior should one put on "simulations are feasible"?; Does Kipping's nulliparous argument change if simulated worlds can simulate in turn?

## Not found or not verified

- Ringel and Kovrizhin: I couldn't verify any press claim that the paper proves we aren't in a simulation. The abstract makes no such claim; I didn't open news coverage. The arXiv ID I first tried (1701.04213) was a different paper (a solar physics one); the right one is 1704.03880. Also the published title is "Quantized gravitational responses, the sign problem, and quantum complexity" and I confirmed the preprint title, not the journal page itself.
- Faizal et al. rebuttals: only Redden (arXiv 2512.11807) was opened. Smith and Stocks, the preprints.org paper and the JHAP discussion/reply were found by search but not opened (403 or not fetched), so I cite none of them. I did not verify what the original paper's body says beyond the abstract and first page.
- Vazza: a Frontiers page says a commentary has been posted; I didn't open it. Edge and Brown's Substack says they published a response in Frontiers in Physics; I couldn't locate it. I also did not open the IFLScience coverage.
- Pour-El and Richards 1981 (wave equation): not opened; only secondary descriptions (Wikipedia). Details about the mechanism (bounded vs unbounded operators) came from search summaries and aren't cited.
- Nielsen-Ninomiya: I opened Wikipedia and Shamir 1993, not the 1981 papers. Current state (abstracts only): see the AGN-5 deep dive.
- Hossenfelder on quantum computers not helping with general relativity: appeared in a search summary, not in the part of the page I read, so I dropped it.
- Feynman's quantum simulation argument and Searle's Chinese room: not opened, not cited.
- Bostrom's reply to Kipping on equal priors: appeared in a search summary of Scientific American; not opened.
