---
id: agn-5
title: Do math results show physics can't be fully computed or put on a grid?
covers: [agn-5, agn-6, agn-7]
updated: 2026-12-23
phenomenon: {rating: Contested, reason: "The theorems are solid (a 2D lattice gap problem no program can always settle, a no-go result for chiral fermions on a lattice). Whether nature itself does anything a computer can't is open."}
link: {rating: None, reason: "The results limit particular ways of computing physics, and the loopholes are known. They give no reason to think we are, or aren't, simulated."}
art: {file: agn-5-hero.svg, alt: "Two panels. On the left, a grid with the same rule repeated in every square feeds a computer, which shows a question mark. On the right, one spinning particle is placed on a grid and a second particle with the opposite spin appears beside it.", caption: "Two places where the math pushes back: a question about a grid that no program can always answer, and a grid that hands you an extra particle you didn't ask for. A simplified diagram."}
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

You can write down the complete rule for a grid of tiny quantum parts and still face a question about it that no computer program can answer for every such rule. That was proved in 2015. [3]

A second proof, from 1981, says that if you try to put certain kinds of matter on a grid, extra particles appear that you never asked for. [9] Our universe contains exactly that kind of matter.

If we were living in a simulation, something would have to be computing our physics, perhaps on a grid. So do these results rule that out? They do limit something, and the useful part is working out what.

## What it means to compute physics

Physics gives you rules. Tell it how things stand now, apply the rules, and you get how they'll stand later, or what properties a material will have. To compute physics is to have a program do that work, following its instructions one step at a time.

In the 1930s Alan Turing described an imaginary machine that captures this kind of step-by-step work. It reads and writes symbols on a strip of tape, following a fixed table of instructions, and it can have as much tape as it needs. It's now called a Turing machine, and your laptop can't compute anything that it can't.

The Church-Turing thesis says that whatever can be worked out by a mechanical step-by-step method can be worked out by a Turing machine. [4, 6] It was a claim about a person following rules with pencil and paper. [6] It's widely accepted, though it can't be proved like a theorem. [4]

Whether nature obeys the same limit is a separate question. One "physical" version of the thesis says it does:

> "Every finite physical system can be simulated to any specified degree of accuracy by a universal Turing machine." [6]

Philosophers call this the Deutsch-Wolfram thesis, after the physicists David Deutsch and Stephen Wolfram, and whether it's true is an open question. [6]

If it's true, an ordinary computer of enough size could in principle reproduce any finite chunk of our world as closely as you like. Math could get in the way in three places. There might be questions about physical rules that no program can answer, physical processes that no program can copy, and particular ways of building the computation, such as a grid, that can't hold our kind of matter.

## A question no program can answer

Some programs finish and some don't. A program that counts down from ten stops when it reaches zero. A program told to count upward until it finds a number smaller than zero will run forever.

![Two programs run side by side. The first counts down from 3 and stops at 0. The second counts upward and never stops.](agn-5-halting.svg "One program stops and one never does. Here you can tell which is which by reading the instructions. For some programs you can't.")

For those two you can tell which is which by reading them. Is there a single checking program that could do this for every program, always answering "stops" or "runs forever" correctly?

Turing proved there isn't. [1, 4] The idea of the proof is a trap. Suppose you had such a checker. You could write a new program that asks the checker about itself and then does the opposite: if the checker says it will stop, it loops forever, and if the checker says it will loop, it stops. The checker is wrong either way, so it can't exist.

This is called the halting problem, and a question with no general method of solving it is called undecidable. The word is precise. It doesn't mean that nobody has found the method yet. It means no method exists.

It also doesn't mean that every case is hopeless. You've just sorted two programs. What's impossible is one procedure that handles all of them. You can't simply run a program and wait, either, because if it hasn't stopped after a billion years, it might stop tomorrow.

## The energy gap

The physics question that runs into this wall concerns energy. A quantum system, such as the atoms in a lump of material, can only sit at certain energies, a bit like rungs on a ladder. The lowest rung is called the ground state.

In some materials there's a clear jump from the bottom rung to the next one. In others there are rungs as close to the bottom as you care to look. The size of that first jump is the spectral gap, and the two kinds of material are called gapped and gapless.

![Two energy ladders. The gapped one has a large empty space between the lowest rung and the next. The gapless one has rungs crowding right down to the lowest.](agn-5-ladder.svg "Gapped: it takes a definite amount of energy to leave the lowest state. Gapless: any amount, however small, will do. A simplified diagram.")

The gap matters because it controls how a material behaves at very low temperatures. When a material changes from insulator to superconductor, for example, that dramatic change comes from its gap closing. [19]

Physicists often study such questions with a model: a grid of identical sites, each able to be in a handful of states, with one rule for how neighboring sites affect each other. The rule is short enough to write down completely. The gap, though, is defined by what happens as the grid grows without limit. [1] You're asking about the infinitely large version.

## Hiding a computer inside a grid

In 2015 Toby Cubitt, David Perez-Garcia and Michael Wolf announced in *Nature* that the question "is it gapped or gapless?" is undecidable for a family of these grid models. [3] The full proof, about 150 pages, was published in 2022. [2]

Their method was to design rules that make the grid run a computer program. All the models have the same basic form, on a flat square grid with each site affecting only its neighbors. [1] What differs between them is a number, call it *n*, written into the strengths of the interactions. [1]

The lowest-energy arrangement of the grid then behaves like a record of a computation: it reads *n* out of those strengths and runs a universal Turing machine (one that can imitate any other) with *n* as its input. [1, 3] The rules are arranged so that the outcome of the program settles the gap. If the program stops on input *n*, the model is gapped. If it runs forever, the model is gapless. [1]

![A chain of four boxes. A number n is written into the rule. The grid of sites acts out a program run on n. If the program stops the model is gapped, and if it runs forever it is gapless.](agn-5-machine.svg "How the proof links two questions. Anyone who could always say whether these models have a gap could also solve the halting problem. A simplified diagram.")

Now suppose you had a program that could take any of these rules and say "gapped" or "gapless". You could feed it the rule carrying *n*, read the answer, and know whether the machine stops on *n*. That would solve the halting problem, which Turing showed is impossible. So the gap program can't exist. [1, 3]

The authors made the result hard to dodge in two ways. Every model is promised to be clearly one thing or the other, so there are no borderline cases to blame. [1, 2] And the quantum part of the rule can be made as small as you like compared with the ordinary, non-quantum part. [1]

The result reaches into logic too. Choose any consistent set of mathematical axioms (starting assumptions), and there is a model of this kind for which neither "gapped" nor "gapless" can be proved from them. [1, 3]

The models are still artificial. They were built for the proof, and at the time of the announcement the authors were still looking at whether anything similar happens in realistic materials. [19] Their paper in *Nature* said that was yet to be determined. [6]

## Why bigger and bigger simulations can mislead

The usual way to study a grid model is to solve a small grid on a computer, then a bigger one, then a bigger one, and see where the trend is heading. For some models this fails badly. [1]

The gap can shrink steadily as the grid grows, so that everything suggests a gapless material. Then at some size it suddenly jumps to a large value. [1] The paper also builds models that do the reverse. [1]

![A plot of gap size against grid size. The points fall steadily toward zero, then at one grid size jump up to a high level and stay there.](agn-5-threshold.svg "The gap seems to be closing, then opens at a certain grid size. A simplified diagram of the behavior the authors describe, not calculated data.")

You can see why from the construction. A small grid has only room for the first steps of the hidden program. If the program eventually stops, the gap appears only once the grid is large enough to hold the whole run. No program can tell you in advance how large that is, or you could use it to solve the halting problem. In the authors' words, "the threshold size itself is an uncomputable number". [1]

So a simulation that stopped one size too early would report the wrong answer. That sounds like a serious problem for anyone computing a world. It's a smaller one than it sounds.

A grid of any definite size has a definite gap, and a large enough computer could calculate it. The review of this field, whose authors include all three of the gap paper's, puts it this way: since finite problems can be settled by listing the possibilities, an undecidable problem "must necessarily conceal an infinite somewhere". [4] It might be infinitely many particles or infinite precision, and no experiment reaches either. [4]

The same authors are careful about what belongs to nature and what belongs to the description:

> "undecidability is not a feature of the physical system; it is a feature of the mathematical model we use to describe that physical system." [4]

A real sample, when measured, gives some definite value. [4] That doesn't mean the material has solved an unsolvable problem, only that a model with an infinite grid is an idealization. [4]

So the Deutsch-Wolfram thesis, which speaks of finite systems, is left standing. The theorem limits what anyone can predict from a rule alone. Cubitt said this means a general method "cannot exist", which limits how far we can predict the behavior of quantum materials. [19]

It also doesn't settle any particular famous case. One open problem is whether the theory of the strong nuclear force has a gap, known as the Yang-Mills mass gap, with a $1 million prize for a proof. [19] Cubitt noted that "It's possible for particular cases of a problem to be solvable even when the general problem is undecidable". [19] The paper says its results are still a long way from showing that any specific conjecture like this is beyond proof. [1]

The wider point does stand. Wolf said the work challenges the idea that knowing the small-scale parts is enough, because the difficulty lies in deriving large-scale behavior from the microscopic description. [19] Perez-Garcia pointed to the upside: in these models, adding even one particle to a large lump of matter could in principle change its properties dramatically. [19]

## Could nature outrun a computer?

The gap result is about predicting. A bolder claim would be that some real physical process produces, step by step in time, something no Turing machine could produce. That would break the Deutsch-Wolfram thesis directly.

### A wave with an uncomputable future

The best-known candidate involves a standard equation that describes how waves spread through three-dimensional space. In 1981 the logician Marian Pour-El and her colleague J. Ian Richards found a starting shape for a wave that a computer can describe as accurately as you like, but whose later shape a computer can't work out. [4, 7] If such a wave could be set up, the thesis would be false. [6]

The catch is in the starting shape. It isn't smooth, and the solutions belong to a broadened kind that mathematicians allow for rough waves. [4, 7] Whether nature can produce those starting conditions "is an open question". [6]

The physicist Roger Penrose used the result to test these ideas, and concluded that the roughness makes it implausible that any device could exploit the effect to beat ordinary computers. [7] Freeman Dyson used the same result to argue that analogue life, which works with continuously varying quantities, could outdo digital life. [7]

### Machines that would beat Turing

The hunt for a device that computes what no Turing machine can is called hypercomputation. To count as a working one, a system would need inputs you can set, outputs you can read and runs you can repeat, and it would have to be buildable and reliable. [5]

One design performs each step in half the time of the one before, so it gets through infinitely many steps in a finite time. There's no evidence such a machine can be built. [5] A version that builds ever smaller copies of itself is ruled out because matter is made of atoms and obeys quantum mechanics. [5]

Quantum computers don't help here. An ordinary computer can imitate any standard quantum computer, however slowly, so they add no new answerable questions. [8]

Randomness is a subtler case. If radioactive decay is truly random, the string of results it produces is almost certainly one that no Turing machine could generate. [5] But you can't use it to get the answer to a chosen question, so it does something a Turing machine can't without computing anything more. [5]

The logician Martin Davis has called hypercomputation "a myth". [8] His summary is that "if non-computable inputs are permitted, then non-computable outputs are attainable". [8] Put simply, a machine that gives out uncomputable things because you put uncomputable things in hasn't achieved much. The gap theorem is different on this point, since its difficulty arises even when the rule's numbers are computable. [6]

On the other side, the mathematician Robin Gandy argued in 1980 that any machine made of separate parts, behaving predictably, with a smallest part size and a top speed for signals, can't outdo a Turing machine. [6] Our world has a top speed. Whether it's built of separate parts is not known, so the argument doesn't close the case.

## Why a grid gives you an extra particle

The third result has a different flavor. It concerns the most natural way to put physics into a computer: chop space into a grid and keep track of values only at the grid points. Physicists already do this for the force that holds atomic nuclei together, simulating tiny volumes of space. [18]

Matter particles such as electrons and quarks are called fermions. They have a property called handedness. Very roughly, picture a particle spinning either clockwise or counterclockwise as you watch it fly away from you. (The picture is exact only for particles with no mass.) These are called right-handed and left-handed.

Nature treats the two differently. The weak force, which drives some kinds of radioactive decay, acts on left-handed particles and not in the same way on right-handed ones. A theory with this lopsidedness is called chiral, from the Greek for hand, and the Standard Model, our theory of particles and forces, is chiral. [9]

### Waves on a grid

In quantum physics a particle is also a wave, and a grid can only record a wave's height at its points. A wave that wiggles very fast, between the points, leaves exactly the same record as a slow one.

![A row of grid points. A slow wave passes through them. Then a much faster wave is drawn that passes through exactly the same points.](agn-5-alias.svg "Two different waves, one set of readings. A grid can't tell them apart, so there is a limit to how short a wave it can hold. A simplified diagram.")

So on a grid, momentum (which for a wave means how tightly it wiggles) doesn't run on forever. Go far enough up and you arrive back where you started. The range of momenta is a loop.

### The curve that has to come back

Physicists plot a particle's energy against its momentum. In a smooth world with one space dimension, the curve for a massless right-moving particle is a straight line that rises through zero once. Where it crosses zero, you have your particle. In this bookkeeping the energy can go below zero, and in one dimension "handedness" is simply which way the particle moves: a rising crossing is a right-mover.

On a grid the momentum axis is a loop, so the curve has to end where it began. [16] A smooth curve that goes up through zero must somewhere come back down through zero. That second crossing behaves like another particle, moving the other way. [16]

![A graph of energy against momentum. A straight dashed line crosses zero once. A wavy solid curve for the grid rises through zero in the middle, then must fall back through zero at the edge, marking a second particle.](agn-5-doubling.svg "On a grid the curve must return to its starting height, so every upward crossing forces a downward one: an extra particle of the opposite handedness. A simplified one-dimensional diagram.")

The extra particles are called doublers. The straightforward way of putting one kind of fermion on a four-dimensional grid (three of space and one of time) gives you 16 particles instead of one, because each of the four directions doubles the count: 2 × 2 × 2 × 2 = 16. That is the one you wanted and 15 doublers. [16]

In 1981 Holger Bech Nielsen and Masao Ninomiya proved this isn't bad luck with one formula. [9] It happens whenever the grid theory meets a short list of reasonable-looking conditions: the rule is the same everywhere, sites only influence nearby sites, energies come out as ordinary real numbers, and the relevant charge (a quantity that is counted in whole units, like electric charge) is exactly conserved. [9] Under those conditions, left-handed and right-handed fermions always come in equal numbers. [9]

A chiral world needs unequal numbers, so the Standard Model can't be put on a grid in the straightforward way. [9] Daniel Friedan gave a second kind of proof in 1982, and a version of the theorem applies to other methods of making the calculation finite, not only grids. [9] In 1993 Yigal Shamir showed the problem persists on a regular grid when particles interact, given certain conditions. [10]

## Getting around the doubling

A theorem only binds you if you accept its conditions. So the way forward is to give one up, and physicists have found several ways to do it. [16]

Wilson's method adds a term that removes the unwanted copies at the price of spoiling the left-right symmetry. [16] Another method, called staggered fermions, gives up the sameness of neighboring points and reduces the number of copies. [16]

In 1998 Martin Luscher showed that a rule proposed by Ginsparg and Wilson keeps an exact form of the left-right symmetry with no doublers. It escapes the theorem because the symmetry takes a different shape from the one the proof assumed. [11]

David Kaplan proposed a stranger route in 1992: add an extra dimension. [12] A particle of one handedness then lives on a surface or defect inside the larger grid, and the doublers can be separated off. [12] You can picture two walls, with the particle you want on one and its mirror partner on the other, far away.

![A block representing a grid with one extra dimension. A left-handed particle sits on the near wall and its right-handed mirror partner sits on the far wall, separated by a wide gap.](agn-5-walls.svg "The extra-dimension idea: keep the wanted particle on one wall and push its mirror partner to the other. A simplified diagram.")

Keeping the symmetry is one thing. Building the complete chiral theory, with its forces, is harder. A review by Shamir in 1995 said there was still no grid definition of the full Standard Model. [17]

In 2016 Dorota Grabowska and Kaplan proposed a version in which the mirror particles couple to the forces ever more weakly as the walls move apart, and which only works if a consistency condition on the particle types (called anomaly cancellation) holds. [13] In 2024 Kaplan showed how chiral fermions with exact force symmetry can appear on the boundary of a higher-dimensional space "without any light mirror partners", and wrote that this "can likely be achieved on a lattice". [14] Separately, in 2023, Berkowitz, Cherman and Jacobson posted a grid construction of a chiral theory in a simplified world with two dimensions. [15]

The full four-dimensional Standard Model on a grid hasn't been shown in any of this work. So the obstacle is real and narrowing, and the question is still open.

## Where the simulation idea comes in

The [simulation hypothesis](phl-1-bostrom-multiverse.md) is the idea that our world, us included, is a computer simulation run by someone else. These three results are sometimes brought in against it. Each one bears on a different kind of simulator.

A simulator that runs our rules forward doesn't need to decide anything about them. It computes one particular world, step by step, and never has to say whether every possible grid model is gapped. If the simulated world is finite, the undecidable questions don't arise for it at all. A simulator that wanted to skip the small steps and jump straight to large-scale behavior would be in a harder spot, because for some rules no general shortcut exists.

The wave result would matter more. If our world contained uncomputable starting conditions that affected what happens, no digital computer could reproduce it. But there's no evidence that it does. [6]

The grid result bears on a simulator that uses a grid and the simplest recipe for it. A simulator could use one of the workarounds, or some method that isn't a grid at all, and we know nothing about what it would choose.

The strongest case for taking these results seriously is that they are some of the rare places where math puts firm limits on definite designs of simulator. A version of the idea that names its design can then be checked. In 2012 Silas Beane, Zohreh Davoudi and Martin Savage did this. They assumed our universe is a simulation on a cubic grid using Wilson's method, and worked out what we'd see. [18]

The energies of the most powerful cosmic rays already observed mean that any such grid spacing must be smaller than about 10⁻²⁷ meters. [18] A grid also has preferred directions. If the grid is what caps the energy of those cosmic rays, they should arrive unevenly, in a pattern with the symmetry of a cube. [18] That is a limit on one design, not evidence for it or against simulation in general. Their calculation covered electromagnetism only, because chiral theories like the weak force "have not yet been successfully latticized", and they noted that better grid methods would weaken some of their other limits. [18]

The strongest objection is that each result can be sidestepped by a different design. An idea that survives by switching designs whenever one is ruled out makes no prediction, so passing these tests counts for nothing in its favor. The same freedom means these theorems can't refute it.

You may also meet the reverse argument: computers can be hidden inside physical rules, so physics must be computation. Grid models aren't the only example. Researchers have shown that frictionless billiard balls and certain equations of continuous change can also be made to carry out any computation. [4] This shows that some physical rules are rich enough to compute. It doesn't show that anything is computing them.

## What could be tested

Three findings would change the picture, and none of them has happened.

The first is a physical process that beats every Turing machine in a usable, repeatable way. That would refute the Deutsch-Wolfram thesis, and with it the idea that a digital computer could reproduce our world. [6] A version of this test is to check whether the Pour-El and Richards starting conditions can actually occur, which is still unsettled. [6]

The second is a real material that behaves like these models. The gap authors suggested it would be interesting to look at quantum Hall systems (electrons in a thin layer under a strong magnetic field), some of which have maps of phases with endlessly fine detail. [1] Finding it would be a striking physics result, though even then a finite sample would be computable. [4]

The third is a working grid version of the full Standard Model in four dimensions. That would remove the grid obstacle for our kind of matter. [14] It would show that a grid simulator is possible, not that one exists.

## What's settled and what isn't

The mathematics is solid in two places. No program can decide, for every model in the Cubitt, Perez-Garcia and Wolf family, whether it has an energy gap. [1, 3] And a grid theory that meets the Nielsen-Ninomiya conditions gets equal numbers of left-handed and right-handed fermions. [9]

Neither shows that nature does anything a computer can't. The one well-known candidate for that, the wave example, rests on starting conditions that may be impossible. [6, 7] Whether every finite physical system can be computed is open, and so is the full Standard Model on a grid. [6, 14]

As evidence about whether we're simulated, all of this comes to nothing either way. The results tell you that certain ways of computing physics hit walls, and where the walls are. They don't tell you whether anyone is computing us, or how.

| Year | Who | What they did | What they found |
|---|---|---|---|
| 1980 | Gandy [6] | Argument from basic assumptions about machines | Predictable machines of separate parts, with a size floor and speed limit, can't beat Turing machines |
| 1981 | Nielsen and Ninomiya [9] | Mathematical proof | Grid fermions come in left and right pairs, under stated conditions |
| 1981 | Pour-El and Richards [4, 6] | Mathematics of the wave equation | A computable starting wave with an uncomputable solution |
| 1982 | Friedan [9] | Another proof of the Nielsen-Ninomiya theorem | Same conclusion by different methods |
| 1992 | Kaplan [12] | Proposal using an extra dimension | A way to separate off the doublers |
| 1993 | Shamir [10] | Proof covering interacting particles | The obstacle remains on a regular grid under three conditions |
| 1998 | Luscher [11] | Mathematical proof | An exact form of the left-right symmetry without doublers |
| 2012 | Beane, Davoudi and Savage [18] | Worked out what a grid universe would look like | Limits on one kind of grid |
| 2015, 2022 | Cubitt, Perez-Garcia and Wolf [2, 3] | Proof linking the gap to the halting problem | No general method can decide the gap |
| 2016 | Grabowska and Kaplan [13] | Proposal with two walls | A route to a chiral theory, with mirror particles that must meet a condition |
| 2023 | Berkowitz, Cherman and Jacobson [15] | Grid construction | A chiral theory in two dimensions |
| 2024 | Kaplan [14] | Theoretical demonstration | A route that can likely be put on a grid |
| 2025 | Perales-Eceiza and others [4] | Review of undecidability in physics | Surveys the results, and ties undecidability to infinite idealizations |

All of these are mathematics, arguments or proposals. None is a laboratory experiment.

## Sources

Most of these sources were read only in part, and several research papers only as summaries, so details of their arguments go no further than those summaries. The account of the Pour-El and Richards wave comes from later descriptions, not from the 1981 paper.
