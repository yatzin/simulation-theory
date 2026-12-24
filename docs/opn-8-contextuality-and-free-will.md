---
id: opn-8
title: Are quantum outcomes fixed in advance, or created when we measure?
covers: [opn-8, opn-11]
updated: 2026-12-23
phenomenon: {rating: Contested, reason: "The theorems and experiments are Established: no simple pre-set values, and random bits certified by a loophole-free Bell test. What that means for 'created at measurement' depends on assumptions and on which reading of quantum theory you pick."}
link: {rating: Weak, reason: "A simulator could produce outcomes on demand and supply the randomness, but ordinary quantum theory says the same with no simulator, and statistics on the results can never certify that they are truly random."}
art: {file: opn-8-hero.svg, alt: "Two panels. On the left, labeled written in advance, a card already shows 1 before the measurement and still shows 1 after it. On the right, labeled made when measured, the card shows a question mark before the measurement and 1 after it.", caption: "Two pictures of the same measurement. The result afterwards is identical; the difference is whether there was an answer beforehand."}
sources:
  1: {title: "The Kochen-Specker Theorem", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/kochen-specker/", read: part}
  2: {title: "The Strong Free Will Theorem", who: "John Conway and Simon Kochen, Notices of the AMS (arXiv copy)", year: 2008, url: "https://arxiv.org/pdf/0807.3286", read: full}
  3: {title: "What Does the Free Will Theorem Actually Prove?", who: "Sheldon Goldstein, Daniel Tausk, Roderich Tumulka and Nino Zanghi", year: 2009, url: "https://arxiv.org/pdf/0905.4641", read: full}
  4: {title: "Free will theorem", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Free_will_theorem", read: part}
  5: {title: "An Introduction to QBism with an Application to the Locality of Quantum Mechanics", who: "Christopher Fuchs, N. David Mermin and Ruediger Schack", year: 2013, url: "https://arxiv.org/pdf/1311.5253", read: part}
  6: {title: "Quantum-Bayesian and Pragmatist Views of Quantum Theory", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/quantum-bayesian/", read: part}
  7: {title: "Certified randomness in quantum physics", who: "Antonio Acin and Lluis Masanes", year: 2017, url: "https://arxiv.org/pdf/1708.00265", read: part}
  8: {title: "Random Numbers Certified by Bell's Theorem (abstract page)", who: "Stefano Pironio and others", year: 2010, url: "https://arxiv.org/abs/0911.3427", read: abstract}
  9: {title: "Experimentally Generated Randomness Certified by the Impossibility of Superluminal Signals (abstract page)", who: "Peter Bierhorst and others", year: 2018, url: "https://arxiv.org/abs/1803.06219", read: abstract}
  10: {title: "Certified randomness using a trapped-ion quantum processor (abstract page)", who: "Minzhao Liu and others", year: 2025, url: "https://arxiv.org/abs/2503.20498", read: abstract}
  11: {title: "No extension of quantum theory can have improved predictive power", who: "Roger Colbeck and Renato Renner", year: 2010, url: "https://arxiv.org/pdf/1005.5173", read: part}
  12: {title: "State-independent experimental test of quantum contextuality (abstract page)", who: "Gerhard Kirchmair and others", year: 2009, url: "https://arxiv.org/abs/0904.1655", read: abstract}
  13: {title: "A Snapshot of Foundational Attitudes Toward Quantum Mechanics", who: "Maximilian Schlosshauer, Johannes Kofler and Anton Zeilinger", year: 2013, url: "https://arxiv.org/pdf/1301.1069", read: part}
  14: {title: "Challenging local realism with human choices", who: The BIG Bell Test Collaboration, year: 2018, url: "https://arxiv.org/pdf/1805.04431", read: part}
  15: {title: "Rethinking Superdeterminism", who: "Sabine Hossenfelder and Tim Palmer", year: 2020, url: "https://arxiv.org/pdf/1912.06462", read: part}
  16: {title: "Bohmian Mechanics", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/qm-bohm/", read: part}
  17: {title: "A Private View of Quantum Reality (interview with Christopher Fuchs)", who: "Amanda Gefter, Quanta Magazine", year: 2015, url: "https://www.quantamagazine.org/quantum-bayesianism-explained-by-its-founder-20150604/", read: part}
---
## Hook

When you measure a tiny particle, are you reading an answer it was already carrying, or does the answer only come into being when you ask?

It sounds like a question nobody could settle, but part of it can be settled. Some simple versions of "it was there all along" run into flat contradictions, and experiments back that up. Other versions survive, and physicists still argue about which to believe.

The question also matters to anyone wondering whether our world is a computer simulation. A program could, in principle, make up each answer only when something asks for it.

## A measurement with a strict rule

Start with the everyday idea of measuring. You measure a table and learn a length the table already had. It's natural to think a physics experiment does the same with a particle.

In quantum physics, "measuring" doesn't require a person to look. Any physical interaction that leaves a record of the particle's state counts, such as a detector clicking (the [double-slit experiment](phy-1-double-slit.md) shows why). The open question is what the record is a record *of*.

One measurement makes the problem sharp. Particles have a property called spin, which you can measure along any direction you choose. For one kind of particle, which physicists call spin 1, a particular version of this measurement (the squared spin) can only ever give 0 or 1. [2]

Now pick three directions at right angles to each other, like the three edges that meet at the corner of a box. Quantum theory lets you measure all three together, and it says the answers are always two 1s and one 0, in some order. [2]

![Three small diagrams, each showing three directions at right angles. The first gives the answers 1, 0, 1, the second 1, 1, 0 and the third 0, 1, 1.](opn-8-triple.svg "The rule for a spin-1 particle: along any three directions at right angles, the answers are two 1s and one 0. A simplified drawing, not measured data.")

So far nothing is strange. You could imagine that the particle carries a hidden list with a 0 or a 1 written next to every possible direction, and that measuring simply reads three entries. The list only has to respect the rule: every set of three right-angle directions must contain exactly one 0.

## Why the list can't be written

The trap comes from the fact that one direction belongs to many sets of three. Take the direction pointing straight up. You can pair it with two horizontal directions, or turn that pair a little around the vertical and get another valid set that still includes "up".

![Two sets of three right-angle directions that share the vertical direction. A dashed line asks whether the shared direction has the same value in both sets.](opn-8-context.svg "One direction, two different sets of partners. A list written in advance gives the shared direction a single value, whichever set you measure.")

A list written in advance has one entry for "up". That entry has to work in every set "up" belongs to, and the same is true for every other direction. Each choice you make for one set restricts your choices in the sets that overlap it.

In 1967 Simon Kochen and Ernst Specker showed that the restrictions can't all be met. Their proof used a carefully chosen collection of 117 directions. [1] Asher Peres later found a much simpler collection of just 33. Try any way you like of writing 0 or 1 against those 33, and somewhere you'll break the rule. [2] Cabello and colleagues later built a proof with only 18, in a mathematical space with four dimensions instead of three. [1]

This is the Kochen-Specker theorem. It's a piece of mathematics, so no experiment is needed to check the logic. In the words of the Stanford Encyclopedia of Philosophy, given one extra assumption,

> "certain sets of QM observables cannot consistently be assigned values at all" [1]

"QM observables" means the things quantum mechanics says you can measure, such as the spin along one direction.

The extra assumption is the one you probably made without noticing: the answer for "up" is the same whichever partners you measure alongside it. It's called noncontextuality, meaning a property's value doesn't depend on the context in which you measure it. [1]

The theorem had a forerunner. In 1932 the mathematician John von Neumann offered a proof that no hidden list of this kind could exist. John Bell showed in 1966 that the proof asked too much of the hidden values. Bell then gave a better argument of the same kind, and pointed out that it too leaned on noncontextuality. [1]

## What has to give

The theorem doesn't say "measurement creates reality". It says that three natural ideas can't all be true if quantum theory is right: every measurable property has a value at all times; the value doesn't depend on what else is measured; and each property corresponds to exactly one of the mathematical measurements in quantum theory. [1] Rejecting the third turns out to amount to a form of context dependence, so in practice there are two ways out. [1]

The first is to say that not every property has a value before it's measured. Perhaps none of the disputed ones do, and the result comes about through the meeting of particle and apparatus. This is the reading behind the popular line "measurement creates the value".

The second is to keep pre-set facts but let the result depend on the whole experimental arrangement. A theory called Bohmian mechanics does this. In it, particles always have definite positions and move in a completely determined way, guided by a wave. [16] Its predictions for measurements match standard quantum theory, provided the particles' starting positions are spread out at random in just the right statistical pattern. [16]

Strictly, it borrows from the first way out too, since position is the thing that always has a value. [1] Spin isn't a number the particle carries around. The result depends on where the particle started and on how the apparatus is arranged, so measuring "up" with one set of partners can give a different result from measuring it with another. [16] The Stanford entry on the theory says that the Kochen-Specker theorem and related results

> "show that any hidden-variables formulation of quantum mechanics must be contextual" [16]

"Hidden variables" are extra facts beyond what standard quantum theory describes, like the particle's exact position here. So the theorem rules out the simplest kind of hidden list and leaves cleverer kinds standing. Which way out is right doesn't, for now, look like something an experiment can decide:

> "as things presently stand, the choice between these two options seems not to be a matter of empirical testing, but one of pure philosophical argument" [1]

## Checking it in a laboratory

Mathematics shows that quantum theory clashes with context-free values. Whether nature sides with quantum theory is a job for experiment.

This is harder than it looks. To compare "up" in two different sets, you'd need two different measurements, and one run of an experiment only performs one of them. [1] Physicists have found indirect routes, deriving statistical patterns that context-free values would have to obey and quantum theory says they won't. [1]

In 2003 Huang and others ran a test of this kind on single particles, and the results matched quantum predictions. [1] Barrett and Kent doubted that such tests really refute noncontextual values. [1]

In 2009 Gerhard Kirchmair and colleagues used trapped ions, which are electrically charged atoms held in place by electric fields. They looked for a clash that should appear whatever state the ions were prepared in, and found one. [12] Because their method registered the ions reliably, a common escape route was closed: the idea that the detectors happened to catch a misleading sample. [12] The authors report that imperfections and disturbances in the measurements can't explain the results in noncontextual terms. [12]

One more objection goes like this. No real instrument can point in a direction with perfect precision. Meyer, Kent and Clifton showed that there are sets of directions extremely close to the troublesome ones that *can* be given a consistent list of 0s and 1s. Perhaps, they argued, experiments have only ever tested those neighbors. [1]

There are replies. The theorem concerns the values a particle possesses, whether or not anyone can aim precisely enough to read them. [1] Cabello also showed that these consistent-list models make predictions that differ measurably from quantum theory. [1] The Stanford entry concludes that, as long as there is a continuous range of directions to measure, well-designed statistical tests can still count as evidence that nature is contextual. [1]

## Two particles and the free will theorem

John Conway and Kochen pushed the argument further by using a pair of particles. Their question was whether a particle's answer could be fixed by anything at all in the past. [2]

Quantum theory allows two spin-1 particles to be "twinned": send them far apart, measure both along the same direction, and they give the same answer. [2] This link is an example of entanglement.

Put experimenter A with one particle and experimenter B with the other. A chooses three right-angle directions and measures all three. B chooses a single direction. When B's direction matches one of A's, B's answer matches A's answer for it. [2]

![Animation: a source sends two particles to two experimenters. A picks three directions and gets 1, 0 and 1. B picks the second of those directions and gets 0, matching.](opn-8-twins.svg "The setup of the free will theorem. Where the two experimenters happen to choose the same direction, the twinned particles give the same answer. An illustration of the rule, not measured data.")

The last ingredient comes from relativity. If two events are far enough apart that even light couldn't get from one to the other in time, observers moving differently can disagree about which happened first. [2] So Conway and Kochen assumed that each experimenter can choose freely, and that one particle's response doesn't depend on the other experimenter's choice. They called this assumption MIN. [2]

Now suppose A's particle had its answers settled by facts from the past. The argument then shows that B's particle would have to be carrying a ready-made answer for each of the 33 directions, obeying the two-1s-and-one-0 rule. That's exactly the list that can't exist. [2]

So, if those assumptions hold, the particle's response

> "is not determined by the entire previous history of the universe" [2]

Here "history" means everything earlier than the response, as judged by any observer. The theorem is conditional: *if* the experimenters' choices aren't fixed by the past, then the particles' responses aren't either. [2] The word "free" means only that. The authors chose the provocative phrase "free will" on purpose, and suggest that this freedom in particles may be what ultimately explains ours, but the theorem doesn't show that particles decide anything. [2]

A determinist can also refuse the starting condition. The settings could be chosen by a computer program instead of a person, and the authors argue the proof still holds as long as the particles aren't in on the program. They grant, though, that

> "a determined determinist could maintain" [2]

that the choice of program was fixed from the dawn of time. [2]

### Does it rule out chance as well?

You might think a theory with dice in it could escape: the answers aren't determined, they're rolled. Conway and Kochen said dice don't help. Any random numbers a theory needs could be rolled ahead of time and stored, and as they put it,

> "it will plainly make no difference to let them be given in advance" [2]

The stored numbers would then be part of the past, and the theorem would apply.

In 2009 Sheldon Goldstein, Daniel Tausk, Roderich Tumulka and Nino Zanghì disagreed. They pointed out that storing the dice rolls can break MIN, because working out which stored roll to use may require knowing both experimenters' choices. [3] They gave examples of chance-based models that satisfy all three of the theorem's assumptions, and concluded that

> "letting the randomness be given in advance makes a big difference for the purpose at hand" [3]

Their verdict is that the theorem only rules out deterministic models, and that this part wasn't new: Bell had already shown in 1964 that such models need one side's setting to affect the other side. [3] The dispute partly turns on what "doesn't depend on" should mean when outcomes are random. The critics report that Kochen suggested a stricter meaning than theirs, which they didn't accept. [3] Kochen published what is described as a simpler and more general proof in 2022. [4]

One of the critics had a personal stake. Tumulka had built a theory with random events that respects relativity, and had argued that the free will theorem didn't apply to it. Conway and Kochen replied in an appendix to their paper. [2] [3]

## How to check that a number is really random

If particles' answers aren't settled in advance, they should make excellent random numbers. That raises a practical problem: how would you know a random-number box isn't cheating?

Looking at the output doesn't work. It's

> "impossible to certify with finite computational power that a given sequence is random" [7]

Imagine a seller who generates a long list of good random numbers, saves a copy, loads the list onto a memory stick inside a box and sells you the box. The numbers pass any statistical test, yet the seller knows every one of them. [7] A computer program that grows a long sequence from a short starting number, called a seed, raises the same worry: the sequence can look random while being completely predictable to whoever holds the seed.

A Bell test gets around this by testing the boxes themselves. You have two separated boxes. In each round you give each one a randomly chosen setting, it returns a 0 or 1, and afterwards you compare the two sets of answers and compute a score. Boxes working from answers written in advance can't push that score above a certain ceiling. Boxes sharing entangled particles can. [7] That ceiling is the heart of a [Bell test](phy-3-bell-tests.md).

![Animation: random settings go into two separated boxes, each returns 0 or 1, and a score bar rises past a marked ceiling.](opn-8-bell.svg "A Bell test judges the boxes by their score, without opening them. A score above the ceiling means the answers weren't all written in advance. A simplified diagram, not measured data.")

So if your boxes beat the ceiling, their answers contain real unpredictability, and you didn't have to trust whoever built them. [7] This rests on conditions. Your settings mustn't be linked to what's inside the boxes, and the boxes mustn't signal to each other during a round. [7] Notice the circle: you need some randomness for the settings before you can certify more. [7]

In 2010 Stefano Pironio and colleagues showed the idea working with two entangled atoms about a meter apart. Their result guaranteed 42 new random numbers, with 99% confidence. [8] It took about a month, and a later review notes that the figure assumes the equipment wasn't behaving maliciously. [7]

In 2018 Peter Bierhorst and colleagues used entangled particles of light in a "loophole-free" Bell test, one designed to close the known ways a classical system could fake the result. They extracted 1,024 random bits, evenly balanced to within one part in a trillion. Those bits couldn't have been predicted within any physical theory that forbids faster-than-light signals and lets the settings be chosen independently. [9]

That year another large project attacked the settings problem. About 100,000 people played an online video game whose purpose was to produce unpredictable choices, and their 97,347,490 choices were sent to 12 laboratories on five continents. [14] The 13 experiments there weren't making random numbers. They tested "local realism", the view that things have their properties before anyone checks and that nothing travels faster than light, and reported strong disagreement with it. [14] The authors also say the results put independent settings "in strong disagreement with causal determinism", the view that every event is fixed by earlier causes. [14] That conclusion is theirs, and it leans on treating human choices as independent.

A different method appeared in 2025. Minzhao Liu and colleagues sent puzzles over the internet to a 56-qubit quantum computer, built from trapped ions, that they didn't have to trust. The puzzles were made from a small random seed and picked so that ordinary computers couldn't quickly produce good answers, and the team checked the replies on supercomputers. They certified 71,313 bits' worth of unpredictability. [10] This route needs no Bell test, but it assumes limits on what a cheater can compute, along with other conditions. [10]

## The assumption behind every result

Every one of these results needs the settings, or the seed, to be independent of the thing being tested. Suppose instead that everything, including your choice of setting, was arranged together from the start. Then a particle's hidden facts could be matched to the question it was going to be asked. This idea is called superdeterminism.

Because nothing can disprove it, Antonio Acín and Lluís Masanes write that, in the strict sense of unpredictable to any possible observer,

> "the generation of randomness from scratch is impossible" [7]

Sabine Hossenfelder and Tim Palmer argue that superdeterminism is dismissed too quickly, and that the usual objections borrow intuitions from everyday physics that may not apply to quantum particles. They also discuss how it might be tested. [15] They note that choosing settings using light from distant quasars, an impressive experiment, can't rule it out: the link could have been there all along. [15]

The same kind of assumption sits behind a stronger result. Roger Colbeck and Renato Renner showed that, if quantum theory's predictions are correct and measurement settings can be chosen freely, no extension of quantum theory can predict the outcomes better than quantum theory itself does. [11] "Freely" has a strict meaning in their paper, and Bohmian mechanics doesn't meet it, because in that theory a distant setting can influence a result. [11] That's how Bohm's determined world and their theorem can both be right.

## What physicists make of it

One response to all this goes further than "there's no value until measurement". QBism was developed by Christopher Fuchs and colleagues. It says the mathematical state that quantum theory assigns to a particle isn't a description of the particle. It's a summary of one person's (or agent's) expectations about what they'll experience. In the words of Fuchs, N. David Mermin and Ruediger Schack,

> "A measurement does not, as the term unfortunately suggests, reveal a pre-existing state of affairs." [5]

For a QBist, a measurement is an action that creates a new experience for the agent, and the famous "collapse" is that agent updating their beliefs. [5] The three authors conclude that reality differs from one agent to another, stitched together by what agents tell each other, and that this removes the apparent faster-than-light influence between distant particles. [5] Fuchs has summed up the theory by saying that quantum mechanics "is a law of thought". [17]

This isn't "consciousness creates reality". The outcome is personal to the agent, but QBism's idea of an agent isn't limited to conscious humans. [6] It also isn't solipsism, the belief that only your own mind exists. Mermin's answer to that charge is that experiencing other people leads to the firm belief that they have private experiences too. [6] On the QBist account, quantum theory has few direct implications for what physical reality is like, although Fuchs also draws from it that agents actively help create what happens next. [6]

Most specialists in one survey preferred something else. A poll of 33 people at a 2011 conference on the foundations of quantum mechanics, published in 2013, let them tick more than one answer. On quantum randomness, 48% chose "irreducible", 9% said it is "only apparent" and none chose "hidden determinism". As favorite interpretation, 42% picked Copenhagen (the traditional textbook approach), 18% many-worlds (every outcome happens, in separate branches), 6% QBism and nobody Bohmian mechanics. [13] It's a small sample from one meeting, and the authors say it can't claim to be representative. [13]

## Could a simulation be doing this?

The argument for a connection goes like this. A video game doesn't need to decide what's in a room until someone opens the door. If particles carry no ready-made answers, perhaps the universe is producing them on demand, the way a program would, and taking its dice rolls from a random-number generator.

The comparison is fair as far as it goes. A program can certainly produce an answer only when something asks, and the theorems really do rule out the simplest ready-made list.

It doesn't go very far, for three reasons. Ordinary quantum theory already says what the experiments show, with no program in it, so they can't favor a simulator over plain physics. The theorems also don't force answers to be made on demand, since a determined, contextual theory like Bohm's still works. [16] And producing answers on demand doesn't obviously save any work: a program would still have to get the links between twinned particles right.

What about the dice? A simulator using a seeded generator might seem catchable. A poor generator could give itself away through patterns in the output. A good one couldn't be exposed that way with any certainty, and no finite amount of data can certify that the results are truly random either. [7]

A Bell test might look like the answer, because a pre-written list in a box can't pass it. But its rules, such as no communication between the boxes, are rules for things inside the world. A single program that computes both particles and both settings isn't bound by them. That's reasoning about a hypothetical machine, and nothing observed suggests there is one.

![Three rows. A pre-written list in each box cannot beat the Bell ceiling. Entangled particles can. A single program that sees both settings could.](opn-8-who.svg "Why a Bell test can expose a cheating box but not a hypothetical simulator. The third row is a thought experiment.")

The same goes for the computer-based method of 2025. Its guarantee assumes a cheater with limited computing power, [10] and whoever could simulate a universe needn't fit that description.

For the idea to be testable, someone would have to say what a simulator does that quantum theory doesn't: a pattern in the dice, a failure of the statistics in some situation, a limit on precision. None of the sources here proposes one. On precision, you might expect a computer grid, which allows only certain directions, to rescue the simple hidden list. Cabello's analysis suggests it wouldn't, because lists of that kind still disagree measurably with quantum theory. [1]

## What's settled and what isn't

The main results, oldest first:

| Year | Who | What they did | What they found |
|---|---|---|---|
| 1967 | Kochen and Specker [1] | Mathematical proof with 117 directions | No fixed, context-free list of values fits quantum theory |
| 2003 | Huang and others [1] | Experiment on single particles | Matched quantum predictions; its force has been questioned |
| 2008 | Conway and Kochen [2] | Stronger free will theorem (mathematical) | Under their assumptions, responses aren't fixed by the past |
| 2009 | Goldstein and others [3] | Published reply | Argued the theorem covers deterministic models only |
| 2009 | Kirchmair and others [12] | Experiment on trapped ions | Clash with context-free values |
| 2010 | Pironio and others [7, 8] | First demonstration of Bell-certified randomness | 42 certified random numbers |
| 2010 | Colbeck and Renner [11] | Mathematical proof | With free settings, no extension predicts better |
| 2013 | Schlosshauer and others [13] | Poll of 33 conference participants (taken 2011) | No agreed interpretation |
| 2018 | Bierhorst and others [9] | Loophole-free Bell experiment with light | 1,024 certified random bits |
| 2018 | BIG Bell Test [14] | 13 experiments using human choices | Strong disagreement with local realism |
| 2025 | Liu and others [10] | Quantum computer used over the internet | 71,313 bits of certified unpredictability |

What's established is that the simplest picture is wrong. A particle can't carry one fixed answer for every question, independent of how it's asked, and still behave as quantum theory says. Experiments side with quantum theory. Bell tests can also produce numbers that are certifiably unpredictable, as long as the settings are independent and the other stated conditions hold.

What isn't established is that answers are created by measurement. A determined theory with context-dependent results remains possible, so does superdeterminism, and the readings of quantum theory that drop pre-set values disagree about what they put in their place. The free will theorem's claim to exclude chance-based models is disputed.

The link to simulation is weak. "Outcomes made on demand" is one way to describe some interpretations, and a program could behave that way, but the description predicts nothing that physics doesn't already predict. It shows that a simulation could be compatible with these results, which is much less than showing there is one.

## Sources

The experiments by Pironio, Bierhorst, Liu and Kirchmair are reported here from their summaries only. The Huang experiment and the Meyer, Kent and Clifton argument are described through the Stanford entry, and the 2022 proof through Wikipedia.
