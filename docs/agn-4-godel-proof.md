---
id: agn-4
title: Did physicists prove in 2025 that we can't be in a simulation?
covers: [agn-4, agn-10]
updated: 2026-12-23
phenomenon: {rating: Speculation, reason: "The logic theorems are solid. The step the paper needs, that nature itself does something no algorithm can do, is assumed, and nobody has measured it."}
link: {rating: None, reason: "The paper argues against a simulation from a premise nobody has shown. Its authors say undecidable results in physics already support that premise, while critics such as Redden and Hossenfelder say the argument fails because proving is not the same as running and the premise is assumed. It gives no reason either way."}
art: {file: agn-4-hero.svg, alt: "On the left, a grid of squares labeled a computer following rules. On the right, a galaxy among stars labeled our universe. A large question mark between them asks whether they are the same kind of thing.", caption: "The question behind the headlines: could everything in our universe be produced by a computer following rules?"}
sources:
  1: {title: "Consequences of Undecidability in Physics on the Theory of Everything", who: "Mir Faizal, Lawrence Krauss, Arshid Shabir and Francesco Marino", year: 2025, url: "https://arxiv.org/pdf/2507.22950", read: full}
  2: {title: "Consequences of Undecidability in Physics on the Theory of Everything (arXiv listing)", who: "Faizal, Krauss, Shabir and Marino", year: 2025, url: "https://arxiv.org/abs/2507.22950", read: abstract}
  3: {title: "UBCO study debunks the idea that the universe is a computer simulation", who: "UBC Okanagan News", year: 2025, url: "https://news.ok.ubc.ca/2025/10/30/ubco-study-debunks-the-idea-that-the-universe-is-a-computer-simulation/", read: full}
  4: {title: "Physicists Have Mathematically Proven the Universe Is Not a Simulation", who: SciTechDaily, year: 2025, url: "https://scitechdaily.com/physicists-have-mathematically-proven-the-universe-is-not-a-simulation/", read: part}
  5: {title: "Physicists prove the Universe isn't a simulation after all", who: ScienceDaily, year: 2025, url: "https://www.sciencedaily.com/releases/2025/11/251110021052.htm", read: part}
  6: {title: "Provability vs. Execution: A Comment on 'Consequences of Undecidability in Physics on the Theory of Everything' (PDF, version 2)", who: Evan Redden, year: 2026, url: "https://arxiv.org/pdf/2512.11807", read: full}
  7: {title: "Provability vs. Execution (arXiv listing, version 1 abstract)", who: Evan Redden, year: 2025, url: "https://arxiv.org/abs/2512.11807v1", read: abstract}
  8: {title: "Physicists Prove That Universe is not a Simulation (transcript of the video)", who: "Sabine Hossenfelder, via Rosetta", year: 2025, url: "https://rosetta.to/u/sabinehossenfelder/physicists-prove-that-universe-is-not-a-simulation", read: full}
  9: {title: "The incomplete algorithm", who: "Gordon Bonnet, Skeptophilia", year: 2025, url: "https://www.skeptophilia.com/2025/11/the-incomplete-algorithm.html", read: full}
  10: {title: "Why the simulation hypothesis is pseudoscience", who: "Sabine Hossenfelder, Big Think", year: 2023, url: "https://bigthink.com/thinking/why-the-simulation-hypothesis-is-pseudoscience/", read: full}
  11: {title: "Gödel's Incompleteness Theorems", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/goedel-incompleteness/", read: part}
  12: {title: "Conway's Game of Life", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life", read: part}
  13: {title: "Undecidability in Physics: a Review", who: "Álvaro Perales-Eceiza, Toby Cubitt, Mile Gu, David Pérez-García and Michael Wolf", year: 2025, url: "https://arxiv.org/abs/2410.16532", read: abstract}
  14: {title: "Implications of computer science theory for the simulation hypothesis", who: David Wolpert, year: 2026, url: "https://arxiv.org/abs/2404.16050", read: abstract}
  15: {title: "Can Math Finally Prove We Live in a Simulation? It's Complicated", who: "Tormod Guldvog, Science Reader", year: 2025, url: "https://sciencereader.com/simulation-hypothesis-dueling-mathematical-frameworks/", read: part}
  16: {title: "Undecidability Does Not Kill Simulation", who: Micah Blumberg, url: "https://svgn.substack.com/p/undecidability-does-not-kill-simulation", read: part}
  17: {title: "Constraints on the Universe as a Numerical Simulation", who: "Silas Beane, Zohreh Davoudi and Martin Savage", year: 2012, url: "https://arxiv.org/abs/1210.1847", read: abstract}
---
## Hook

In the autumn of 2025, headlines announced that physicists had used some of the deepest results in mathematics to prove that our universe can't be a computer simulation. [3, 4, 5]

That would be a remarkable thing to settle. The idea that we live inside someone's computer has usually been treated as something you can argue about forever and never test.

The mathematics the physicists used is sound. The trouble is the step from that mathematics to the universe.

## The paper and the headlines

The simulation hypothesis is the idea that our world, including you, is a computer simulation run by someone else.

In 2025 four researchers, Mir Faizal, Lawrence Krauss, Arshid Shabir and Francesco Marino, posted a physics paper about the limits of any "theory of everything". Near the end, it says those limits rule out the simulation hypothesis. [1] The paper was published in the *Journal of Holography Applications in Physics*. [2]

In October, the University of British Columbia Okanagan, where Faizal is an adjunct professor, put out a press release. It said the research "has mathematically proven" that a simulated universe isn't just unlikely but impossible. [3] Science news sites repeated the claim in their headlines. [4, 5]

To judge it, you need two ideas first: what a computer can do, and what a famous theorem says rules can't do.

## What a simulation would have to be

An *algorithm* is a recipe that can be followed mechanically: a list of exact steps that needs no insight or guesswork. A recipe for long division is one. Every computer program is one too.

So a computer simulation of a universe would be an algorithm. It would hold a description of how things are now, apply its rules to work out how they are next, and repeat.

That gives a clear way to attack the simulation hypothesis. If you could show that something in our universe can't be produced by any algorithm, then no ordinary computer could be producing it. This is the route the paper takes. [1]

## What Gödel showed about rules

The paper starts from the hunt for a theory of quantum gravity. That's the missing theory that would join gravity with quantum physics, the physics of very small things. The authors say such a theory would be a set of basic statements plus mechanical steps for deriving results from them, and that space and time would come out as results. [1]

Mathematicians call that kind of package a *formal system*. Picture a rulebook: a few starting statements, and strict rules for getting new statements from old ones. A proof is a chain of those steps.

You might hope that a good enough rulebook could settle every question it can express. In 1931 the logician Kurt Gödel showed that it can't. Take any rulebook that never contradicts itself, whose rules can be applied mechanically, and that is rich enough to do basic arithmetic. There will be statements in its own language that it can neither prove nor disprove. [11]

Roughly, the trick is to build a sentence that amounts to "this sentence can't be proved from these rules". If the rules proved it, they'd have proved something false. So a trustworthy rulebook can't prove it, which means the sentence is true. [3, 11]

You can't fix this by adding the missing statement to the rulebook. The bigger rulebook has new statements it can't settle, and so on without end. [11]

![A large box holds all the true statements about whole numbers. A smaller shape inside it holds what one set of rules can prove. One true statement lies outside the smaller shape.](agn-4-godel.svg "Whatever consistent rulebook you choose for arithmetic, some true statements fall outside what it can prove. A simplified diagram.")

The paper adds two related results. Alfred Tarski showed that such a system can't define, in its own language, what it means for its statements to be true. The paper also cites a theorem by Gregory Chaitin, which it reads as putting sufficiently complicated statements out of the system's reach. [1]

These are theorems about what can be proved inside a set of rules. Nothing so far mentions the universe.

## The paper's argument

The authors' first conclusion is that a theory of everything made purely of algorithms is impossible, because some facts would always escape it. Their example is the fine detail of what goes on inside a black hole. [1]

To cover the missing facts, they add something to the rulebook. They call the result a "Meta-Theory of Everything". It contains an outside judge of truth (their term is a *truth predicate*) that certifies statements no computer procedure could. They say this judge would be a real feature of nature, the way the geometry used by Einstein's theory of gravity is. [1]

The step to simulation is then short. The authors point out that arguments for the simulation hypothesis assume every physical truth can be produced by running a finite algorithm. [1] That's a real assumption, and a fair one to question. A simulation is an algorithm, so it could copy only the part of reality that rules can capture. It would leave out whatever the outside judge supplies. [1] In the paper's words:

> "Since it is impossible to simulate a complete and consistent universe, our universe is definitely not a simulation." [1]

The abstract says the framework "implies" this. The closing passage goes further and calls the simulation hypothesis "logically impossible". [1]

Here is the whole argument as three links in a chain.

![Three boxes in a chain. Box 1: a fixed rulebook can't prove every truth in it. Box 2: nature does something no computer can do. Box 3: so no computer could simulate our universe.](agn-4-chain.svg "The paper's argument, one link at a time. The first link comes from Gödel and others. The second is what the authors add to reach the third.")

The last link does follow from the middle one. If nature really does something that no algorithm can do, then an ordinary computer can't reproduce it. Everything hangs on how you get from the first box to the second.

## Proving something and running it are different

Evan Redden of Western Governors University wrote a short comment on the paper. It says Gödel-type limits affect "what can be proven within that description, not whether the universe can be simulated." [6]

Redden's example is the Game of Life, devised by the mathematician John Conway. It's played on a grid of squares, each either alive (filled) or empty. On each turn, every square looks at its eight neighbors and follows the same short rule. [12]

Watch five filled squares follow that rule. The shape they make, called a glider, changes form and crawls across the grid.

![The rules of the Game of Life beside a grid. Five filled squares change shape turn by turn and move diagonally across the grid.](agn-4-life.svg "A glider in Conway's Game of Life. Every four turns it regains its shape, one square further down and to the right. Nothing is needed to move it except the rule.")

This little system is more powerful than it looks. With a large enough starting pattern, it can carry out any calculation an ordinary computer can. [12] That brings a famous limit with it. There is no general method that can tell, for every starting pattern, whether it will eventually settle down. Computer scientists call questions like this *undecidable*. [6, 12]

So the Game of Life has exactly the kind of unanswerable questions the paper is worried about. It runs perfectly well anyway. To get the next turn, you only apply the rule to the current one. You never have to know how the story ends. [6]

That is the gap between the first box and the second. "No rulebook can prove every truth about this system" doesn't mean "no computer can run this system". Gödel's theorems are about proof, and they don't say a program can't run. [6, 11]

![The same three boxes. The first is marked proven mathematics. The arrow to the second is broken, and the second is marked assumed, not shown. The third is marked only as strong as box 2.](agn-4-chain-gap.svg "The same chain with its weak link marked. A simulation only has to run the rules, not prove every truth about them.")

The paper tests a simulation against a universe that is "complete and consistent". [1] But whoever ran a simulation wouldn't need a complete theory of everything that happens inside it, or a proof of every true statement about it. They'd need rules that produce the next moment. We don't have to prove everything about physics for physics to carry on.

## What nature would have to do

The paper's side has a possible answer. Suppose nature can't work out its next moment without first solving one of those unsolvable questions. Then no ordinary computer could keep up.

That would be *hypercomputation*: a physical process that computes what no ordinary computer can, even with unlimited time. Redden points out that none has been shown to be physically possible. [6]

The paper's evidence is that undecidability already appears in physics. [1] It does. A 2025 review surveys a growing body of such results, mostly about systems of many interacting particles and about quantum information. [13] One example the paper gives is that no algorithm can decide, in every case, whether a certain kind of quantum system has an "energy gap", a minimum jump in energy needed to lift it out of its lowest state. [1] Results like this are a whole [branch of physics](agn-5-undecidable-physics.md).

Look at the words "in every case". The theorem says there's no single method that works for every system you could describe. It doesn't say that any particular lump of matter is doing something a computer couldn't copy. [1, 16] The paper moves from the first to the second, arguing that because there's no general way to decide whether a many-particle system will settle into an even temperature, the routes from deep physics to ordinary space must include steps beyond any algorithm. [1]

The physicist Sabine Hossenfelder, in a video about the paper, put the problem this way:

> "It sounds like a clever argument. Unfortunately, it assumes its major premise." [8]

A premise is a starting assumption. Hossenfelder's point is that nobody has ever measured a quantity that is provably impossible to compute. The cases discussed so far rely on an idealization taken to infinity, such as infinitely many atoms. Assuming we can measure such a thing, Hossenfelder says, amounts to assuming from the start that we aren't simulated. [8]

The paper takes the opposite view: the undecidable results in physics already give "empirical backing", meaning support from observation, for its outside judge of truth. [1] A result about an idealized infinite system is a theorem, though, and not a measurement.

Hossenfelder also turns the argument around: if we never measure anything an algorithm couldn't compute, maybe that's because we are algorithms. [8] This shows how the reasoning can be run either way. It isn't evidence that we're simulated, because not having seen something uncomputable is a long way from showing that there's nothing of the kind.

Hossenfelder's verdict on the paper was blunt:

> "I give this paper a 9 out of 10 on the meter because I think it's just logically wrong." [8]

The blogger Gordon Bonnet, who isn't offering a technical rebuttal, landed on the same gap. Even if a simulation had truths its inhabitants couldn't reach, it could still look entirely convincing to them. [9] Micah Blumberg, in a self-published post, makes Redden's point as well: a limit on deciding questions about a process isn't a limit on the process running. [16]

## The appeal to the human mind

The paper has a second support. It draws on the Lucas–Penrose argument, which says that human mathematicians can see the truth of Gödel's unprovable sentences, so our minds must be doing something no computer does. The authors thank Roger Penrose in their acknowledgments. [1] Hossenfelder also likens the paper's reasoning to Penrose's. [8]

This argument has been disputed for decades. The catch is in the word "trustworthy" from earlier. Gödel's sentence is true only if the rulebook never contradicts itself. To "see" that the sentence is true, a mind would have to be able to tell whether any given rulebook is consistent. The Stanford Encyclopedia of Philosophy calls that "highly implausible". [11]

So the paper can't lean on human insight to show that something non-algorithmic exists in nature. That claim is itself unsettled, with the standard criticism running against it. [1, 11]

## A proof that points the other way

The computer scientist and physicist David Wolpert, of the Santa Fe Institute, has also applied theorems to the question. [14, 15] Wolpert starts from an assumption called the physical Church–Turing thesis: anything that happens physically can, in principle, be computed. From there the paper proves that our universe could be a simulation, even one that we ourselves are running. [14]

This doesn't collide with the Faizal paper as mathematics. One assumes that nature is computable, and the other says it isn't. Each conclusion rests on its starting point. [1, 14, 15]

Neither starting point has been established for our universe. A proof that something is possible, given an assumption, isn't evidence that it has happened.

## Can the simulation idea be tested at all?

The UBC press release says the research moves the question into "mathematics and physics". [3] That touches an old complaint, that the simulation hypothesis can't be tested and so isn't science. [8] If someone really could prove we aren't simulated, the idea would have been testable after all.

Hossenfelder made a version of that complaint in 2021, before this paper existed. Saying the universe is "computing" its own laws is not unscientific, Hossenfelder said. The trouble begins with the extra claim that a hidden controller sits outside and can interfere. Believers also don't explain how an algorithm could reproduce the known laws of physics. That makes it a matter of faith, though, in Hossenfelder's words, "This doesn't mean it's wrong." [10] "Unscientific" and "false" are different charges.

Some specific versions can be checked. In 2012 Silas Beane, Zohreh Davoudi and Martin Savage asked what we'd see if the universe were computed on a three-dimensional grid stepped through time, like a finely pixelated world. They worked out that the highest-energy particles arriving from space limit how coarse such a grid could be, and that those particles might reveal the grid by favoring some directions over others. [17] That tests one design, one of several [proposed tests](phy-12-tests.md), and says nothing about other ways of building a simulation.

A version where the controller can hide, or rewrite the rules at will, can't be tested from inside. So "the simulation hypothesis" is better seen as a family of claims, some of which stick their necks out and many of which don't.

## Where that leaves the question

The mathematics doesn't deliver the proof that the headlines announced. Gödel's and Tarski's theorems are established results about formal systems. [11] The paper's conclusion also needs nature to do something no algorithm can, and that is asserted rather than demonstrated. [1, 6, 8]

The paper's title is about theories of everything, and simulation gets one short passage at the end. That passage states that the universe is produced by the authors' own Meta-Theory, without a separate argument for it. [1] Publication in a journal doesn't answer the objections, and "mathematically proven" is much too strong. [3, 6, 8]

What stays open is the real question underneath: does anything in nature go beyond computation? Nobody has shown that it does. Nobody has shown that it can't. A provably uncomputable process, actually measured, would give the paper's premise its first support. Even then, it would rule out only computers like ours. A world running the simulation might have different physics and more powerful machines, a reply with [its own problems](agn-11-replies-to-the-skeptics.md).

So the paper gives you no reason to believe we're simulated and no sound reason to believe we aren't. It is a good example of where the question turns: on facts about nature that a theorem alone can't supply.

| Who | Year | What they did | What they concluded | Kind of work |
|---|---|---|---|---|
| Beane, Davoudi and Savage [17] | 2012 | Worked out signs of a grid-based simulation | Cosmic particles limit how coarse the grid could be | Original study of one design |
| Wolpert [14] | 2024, revised 2026 | Computer science proofs | Being simulated is possible, if physics is computable | Original theory |
| Faizal, Krauss, Shabir and Marino [1, 2] | 2025 | Argument from logic theorems, no experiment | The universe can't be a simulation | Original theory |
| Perales-Eceiza and others [13] | 2025 | Surveyed undecidable problems in physics | A wide range of such problems is known | Review of published work |
| Redden [6, 7] | 2025, revised 2026 | Comment using the Game of Life | Limits on proof don't stop a simulation running | Reply to the paper |
| Hossenfelder [8] | 2025 | Video critique | The paper assumes what it needs to show | Reply to the paper |

## Sources

The review of undecidability in physics, Wolpert's paper and the 2012 grid study were read only as summaries. Hossenfelder's video was read as a transcript made from its captions.
