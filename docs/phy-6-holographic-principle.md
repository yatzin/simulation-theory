---
id: phy-6
title: Is the universe a hologram, and is that the same as a simulation?
covers: [phy-6]
updated: 2026-12-23
phenomenon: {rating: Contested, reason: "A limit on information set by area comes from black hole physics, in a general form that has to be stated carefully, and the exact 'hologram' duality is worked out for a universe unlike ours. Whether our own universe works that way is open."}
link: {rating: Weak, reason: "The limit on information per area comes out of gravity and quantum physics with no computer in the argument. 'Hologram' means a description with fewer dimensions, not that anyone runs it."}
art: {file: phy-6-hero.svg, alt: "A ball filled with scattered dots on the left, an arrow, and the same ball on the right with dots only on its surface, followed by a question mark.", caption: "The question behind the hologram idea: could everything going on inside a region be described using only its surface? A simplified diagram."}
sources:
  1: {title: "The holographic principle", who: Raphael Bousso, year: 2002, url: "https://arxiv.org/pdf/hep-th/0203101", read: part}
  2: {title: "Dimensional Reduction in Quantum Gravity", who: "Gerard 't Hooft", year: 1993, url: "https://arxiv.org/pdf/gr-qc/9310026", read: part}
  3: {title: "The World as a Hologram", who: Leonard Susskind, year: 1994, url: "https://arxiv.org/pdf/hep-th/9409089", read: part}
  4: {title: "The Large N Limit of Superconformal field theories and supergravity", who: Juan Maldacena, year: 1997, url: "https://arxiv.org/pdf/hep-th/9711200", read: part}
  5: {title: "Information in Black Hole Radiation", who: Don N. Page, year: 1993, url: "https://arxiv.org/pdf/hep-th/9306083", read: part}
  6: {title: "Information Loss in Black Holes", who: Stephen Hawking, year: 2005, url: "https://arxiv.org/pdf/hep-th/0507171", read: part}
  7: {title: "The Black Hole Information Problem", who: Joseph Polchinski, year: 2016, url: "https://arxiv.org/pdf/1609.04036", read: part}
  8: {title: "Entanglement wedge reconstruction and the information paradox", who: Geoffrey Penington, year: 2019, url: "https://arxiv.org/pdf/1905.08255", read: abstract}
  9: {title: "The Page curve of Hawking radiation from semiclassical geometry", who: "Ahmed Almheiri, Raghu Mahajan, Juan Maldacena and Ying Zhao", year: 2019, url: "https://arxiv.org/pdf/1908.10996", read: abstract}
  10: {title: "The entropy of Hawking radiation", who: "Ahmed Almheiri, Thomas Hartman, Juan Maldacena, Edgar Shaghoulian and Amirhossein Tajdini", year: 2020, url: "https://arxiv.org/pdf/2006.06872", read: part}
  11: {title: "Lessons from the Information Paradox", who: Suvrat Raju, year: 2021, url: "https://arxiv.org/pdf/2012.05770", read: part}
  12: {title: "An apologia for islands", who: "Stefano Antonini, Chang-Han Chen, Henry Maxfield and Geoff Penington", year: 2025, url: "https://arxiv.org/pdf/2506.04311", read: abstract}
  13: {title: "Seeing Page Curves and Islands with Blinders On", who: "Hao Geng, Andreas Karch, Carlos Perez-Pardavila, Suvrat Raju, Lisa Randall and Marcos Riojas", year: 2026, url: "https://arxiv.org/pdf/2602.06543", read: part}
  14: {title: "From Planck data to Planck era: Observational tests of Holographic Cosmology", who: "Niayesh Afshordi, Claudio Corianò, Luigi Delle Rose, Elizabeth Gould and Kostas Skenderis", year: 2017, url: "https://arxiv.org/pdf/1607.04878", read: part}
  15: {title: "Study reveals substantial evidence of holographic universe", who: University of Southampton, year: 2017, url: "https://www.southampton.ac.uk/news/2017/01/holographic-universe.page", read: full}
  16: {title: "Interferometric Constraints on Quantum Geometrical Shear Noise Correlations", who: "Aaron Chou and others (Holometer collaboration)", year: 2017, url: "https://arxiv.org/pdf/1703.08503", read: part}
  17: {title: "Holometer rules out first theory of space-time correlations", who: Fermilab, year: 2015, url: "https://news.fnal.gov/2015/12/holometer-rules-out-first-theory-of-space-time-correlations/", read: full}
  18: {title: "Computational capacity of the universe", who: Seth Lloyd, year: 2001, url: "https://arxiv.org/pdf/quant-ph/0110141", read: part}
  19: {title: "The Cellular Automaton Interpretation of Quantum Mechanics", who: "Gerard 't Hooft", year: 2015, url: "https://arxiv.org/pdf/1405.1548", read: abstract}
---
## Hook

Some physicists think that everything happening inside a region of space could be fully described on the surface around it, the way a flat hologram holds a three-dimensional picture.

The idea has a serious origin in the physics of black holes. It has also produced headlines saying that the universe is a hologram, and a popular argument that a hologram must be a kind of computer file, so we must be living in a simulation.

Each of those is a different claim, with a different amount of support. To tell them apart, start with a plain question: how much can you pack into a space?

## How much can a space hold?

Information can be counted in bits. One bit is the answer to one yes-or-no question, such as whether a switch is on or off. A memory chip with more switches can hold more bits.

Now picture a ball-shaped region of space, and ask how many yes-or-no answers it would take to say exactly what is going on inside, down to the smallest detail. The natural guess is that this depends on the volume. Twice the room should mean twice as much to describe.

Volume and surface grow at different speeds, so it matters which one sets the limit. Here is what happens to a ball as you make it wider.

| Width of the ball | Room inside (volume) | Surface around it (area) |
|---|---|---|
| 1 | 1 | 1 |
| 2 times wider | 8 times more | 4 times more |
| 10 times wider | 1,000 times more | 100 times more |

The volume guess says a ball ten times wider can hold 1,000 times as much. The claim at the heart of the holographic idea is that its limit is only 100 times higher, because the limit follows the surface. [1, 3] The reason comes from black holes.

## Why a black hole's capacity follows its surface

A black hole is a region where gravity is so strong that, classically, nothing that crosses its edge gets back out. That edge is called the horizon. From outside, a classical black hole looks almost featureless: you can measure its mass, spin and charge, but not what fell in. [1]

That raises a problem. A cup of hot tea has entropy, which you can think of as the number of bits you're missing about it: the exact motion of every molecule, given that you only know things like its temperature and volume. Physics has a well-tested rule, the second law of thermodynamics, that total entropy doesn't go down. If you drop the tea into a featureless black hole, its entropy seems to vanish from the world. [1]

Starting in 1972, Jacob Bekenstein proposed a way out. A black hole itself has entropy, in proportion to the area of its horizon, and the second law applies to the total of the black hole's entropy and everything outside. [1] When the tea falls in, the horizon grows by enough to keep the total from dropping.

In the mid-1970s Stephen Hawking showed that black holes give off a faint glow, now called Hawking radiation. Something that glows this way has a temperature, so the entropy is a real physical quantity and not only a bookkeeping trick. Hawking's calculation also fixed the exact amount: a quarter of the horizon's area, measured in tiny squares called Planck areas. [1]

A Planck area is about 2.6 × 10<sup>−70</sup> square meters. [1] Turning a quarter of the area into bits gives roughly one bit for every 2.8 of these squares, or about 1.4 × 10<sup>69</sup> bits per square meter. [1, 2] For comparison, one estimate from 2001 put everything stored in all the world's computers at about 10<sup>21</sup> bits. [18]

The strange part is the word "area". The tea, and every other ordinary thing, can store more when there is more room. A black hole's entropy tracks its surface. [1]

## Why the limit applies to ordinary things too

A rule about black holes would be a curiosity if it stopped there. An argument that goes back to Bekenstein, and that Susskind developed, shows why it doesn't. You can follow it as a thought experiment. [1, 3]

Take any ordinary object that is stable and not dominated by its own gravity, and draw the smallest sphere that fits around it. Suppose, for the sake of argument, that the object has more entropy than a black hole of that size would have. It must weigh less than that black hole, or it would already be one. [1]

![Step one. A sphere holds an ordinary object. A bar shows the object's entropy rising above a dashed line that marks the entropy of a black hole of the same size.](phy-6-step-box.svg "Step 1. Suppose an ordinary object holds more entropy than a black hole that would just fit the same sphere. A thought experiment, not to scale.")

Now send a shell of matter falling inward around it, carrying exactly the missing mass. The shell has some entropy of its own, or at least none less than zero. [1]

![Step two. A ring of matter shrinks inward toward the sphere. The bar now shows the object's entropy plus the shell's entropy, still above the black hole line.](phy-6-step-shell.svg "Step 2. A shell with just the right mass falls in. The total entropy is the object's plus the shell's.")

The object and shell together now collapse into a black hole that just fills the sphere. A black hole's entropy is fixed by its area, so the total has dropped to that value. [1]

![Step three. The sphere is now a black hole. The bar has fallen to the dashed black hole line, and the part above it is marked as lost.](phy-6-step-hole.svg "Step 3. The result is a black hole, whose entropy is set by its area. If we started above that value, total entropy has gone down, which the second law forbids.")

Total entropy went down, which the second law doesn't allow. So the starting assumption was wrong: the object could never have had that much. [1, 3] No ordinary object in that sphere can hold more than the black hole can.

This also shows what was wrong with the volume guess. If you count every way of filling each tiny cell of space, almost all the arrangements you count carry so much energy that they would have collapsed into a black hole first. [1, 2]

The simple sphere version has conditions, and it fails if you apply it to any volume you like. In a closed universe or a collapsing star, for instance, the entropy inside a surface can exceed the surface's limit. [1] Physicist Raphael Bousso proposed a more careful version that measures the entropy crossed by light rays leaving the surface in particular directions. A 2002 review by Bousso reports that no physically realistic counterexample to it had been found. [1]

So the evidence for a limit set by area is what Bousso calls "strong". It is evidence from theory, checked against many worked examples, not a measurement anyone has made. The review also says of this link between geometry and information: "It has yet to be explained." [1]

## The world as a hologram

If surfaces set the limit on how much a region can hold, maybe a description written on the surface is all you ever need.

Gerard ’t Hooft made that proposal in 1993. The argument was that at the very smallest scales, what can be observed "can best be described as if they were Boolean variables defined on a two-dimensional lattice, evolving with time". [2] In everyday terms, picture a flat grid of on-off switches that change from moment to moment. ’t Hooft compared this to a hologram. [2]

Leonard Susskind developed the idea in a 1994 paper called "The World as a Hologram", crediting ’t Hooft, Charles Thorn and earlier work of Susskind's own. [3] Susskind's version needs about one switch for each Planck area of the boundary, and no more for the room inside. [3] This proposal is the holographic principle.

The hologram on a credit card is a flat film that shows a picture with depth when light hits it. The comparison helps with one thing: a flat surface can carry the full detail of something that looks solid.

It misleads in other ways. A credit card hologram is a picture of an object, made by someone, and you need light and a viewer to see it. The physics claim involves no original object, no light and no viewer. It says that two descriptions, one with an extra dimension and one without, can cover the same events. It also doesn't say the world is really flat, or that you could travel to the edge and look at the image.

Nor does it say that space is made of pixels. The bound limits how much a region can hold; it doesn't say the room inside is a grid. ’t Hooft noted that a simple grid cutting up space and time seems to conflict with symmetries that relativity requires. [2]

## A hologram that can be written down

In 1993 and 1994 the principle was a bold argument with no full example. In 1997 Juan Maldacena proposed one. [4]

It concerns a kind of universe called anti-de Sitter space, or AdS. This is a space that curves in the opposite way to a sphere, and it has a boundary infinitely far away. [1, 4] Maldacena conjectured that string theory, a theory that includes gravity, inside such a space is equivalent to a quantum theory without gravity living on that boundary. [4, 6] The second kind of theory is called a conformal field theory, or CFT, and the pairing is known as AdS/CFT.

![A disk labeled as the inside, with gravity and a black hole, and a ring around it labeled as the boundary theory with no gravity. A double arrow says the two describe the same physics.](phy-6-boundary.svg "AdS/CFT in outline: a theory with gravity inside and a theory without gravity on the boundary describe the same events. A simplified diagram; real AdS has more dimensions.")

"Equivalent" means that every question you can ask in one has a matching question in the other, with the same answer. The boundary theory isn't a photograph of the inside. It looks quite different, has no gravity, and has one dimension fewer. [1, 4]

Because of this, AdS/CFT is the clearest case of holography physicists have. It is still a conjecture, not a proven theorem, supported by a large body of theoretical work. [1, 7] It has also been put to work on the hardest puzzle about black holes.

## Does a black hole destroy information?

Burn a book and the words seem gone. In principle they aren't: the flames, smoke and ash carry subtle traces, and quantum theory says that a complete record of them would let you work backward. This rule, that information is never destroyed, is called unitarity. [6, 7]

Hawking's calculation seemed to break it. In the approximation used, the radiation from a black hole is purely random heat that says nothing about what fell in. If the black hole keeps radiating until it is gone, the information goes with it. [6] This is the black hole information paradox, and Hawking raised it in the mid-1970s. [6, 7]

A burning lump of coal shows how things normally go. The first light it gives off is linked, in the quantum sense called entanglement, with the coal that remains: neither has a complete description on its own. As the coal burns away, later light picks up what was left inside, and at the end the outgoing light holds the whole story. [7]

In 1993 Don Page considered what follows if black holes behave the same way. The amount of entanglement between the radiation and the black hole should rise at first, peak around the middle of the black hole's life, and then fall back to zero. [5, 7] A graph of this is called the Page curve, and the turning point is the Page time. Hawking's calculation gives a line that only climbs. [7]

![A graph over the life of a black hole. One line rises steadily. A second rises, turns over at a point marked Page time, and falls to zero.](phy-6-page.svg "What each account predicts for the entanglement of the radiation. A line that returns to zero means the information gets out. A simplified diagram, not measured data.")

Page also showed why Hawking's kind of approximation might miss this: the information could come out so slowly at first, or be so spread out, that it would never show up there. [5] Nobody has measured this. The curve is a theoretical prediction about something no one has watched happen.

AdS/CFT offered a way to argue the point. The boundary theory obeys unitarity, so if the two sides are equivalent, a black hole inside AdS can't destroy information either. [6, 7] In 2005 Hawking, who had argued for loss, reversed position and wrote that "Elementary quantum gravity interactions do not lose information or quantum coherence." [6] Joseph Polchinski's review in 2016 called AdS/CFT a "partial resolution": it implies the information survives, but leaves open where Hawking's original argument went wrong. The review also points to a newer puzzle about the edge of a black hole, called the firewall puzzle, as a sign "that there is much that we do not understand". [7]

## Islands, and an argument that's still going

In 2019 new calculations got the Page curve by working with the geometry of the black hole itself. [8, 9]

The method finds the entropy by comparing candidate surfaces in the spacetime and taking the one that gives the lowest value. [10] Geoffrey Penington showed that in an evaporating black hole in AdS, the winning surface jumps to a new place, just inside the horizon, at exactly the Page time. [8] After the jump, part of the black hole's interior counts as belonging to the radiation. [8, 9] Ahmed Almheiri and colleagues named such regions "islands". [9]

![Two views of a black hole and its radiation. Before the Page time the whole interior belongs to the black hole. After it, a region inside, labeled island, is shaded the same as the radiation.](phy-6-island.svg "Before the Page time the interior counts with the black hole. Afterward a region inside it, the island, counts with the radiation, and the entropy curve turns down. A simplified diagram.")

This is a large step, with limits its authors state. A 2020 review by Almheiri and colleagues says the method gives the radiation's entropy but not its exact quantum state, so it doesn't tell you how to read out what fell in. The derivations also rest on a mathematical technique that isn't yet precisely defined for gravity. The authors think these gaps are technical ones that are unlikely to change the basic picture. [10]

The clearest of these calculations also use a particular setup: a black hole in AdS connected to an outside "bath" without gravity that soaks up the radiation. [9, 10, 13] Our universe has no such bath.

That is where the current argument starts. In 2025 Stefano Antonini, Chang-Han Chen, Henry Maxfield and Penington argued that islands don't need the bath, that they can appear in flat space too, and that the Page curve is "physically observable" in careful enough experiments on many copies of a black hole. [12]

In February 2026 Hao Geng, Andreas Karch, Carlos Perez-Pardavila, Suvrat Raju, Lisa Randall and Marcos Riojas replied. They argue that in a standard theory of gravity, "information does not 'emerge' from a black hole in the manner suggested by the Page curve", because it was available far outside all along. [13] In their account a Page curve appears only when an observer is denied part of what could be measured, so it tracks information moving between the measured and unmeasured parts. [13] This builds on an idea Raju had reviewed in 2021 and called holography of information: in quantum gravity, a copy of the information inside a region is also available near its boundary. [11]

Neither group is arguing that the information is destroyed. They disagree about what the Page curve and the islands mean. [12, 13]

## Is our universe a hologram?

The best-understood hologram is built for a universe unlike ours. AdS curves one way, while our universe is expanding faster and faster, which gives it a different kind of horizon. [4, 10] Polchinski put the gap plainly:

> "For special spacetimes, like anti-de Sitter, we have good answers to some of these questions, but it is not clear how these carry over to cosmology." [7]

Physicists have explored holography for universes like ours, including ones resembling de Sitter space, which expands in an accelerating way. [1] That work has no example as worked out as AdS/CFT. [7, 14] So calling our universe a hologram stretches a result from one kind of space to another. Two studies made headlines as tests, and each tested something narrower.

The first looked at the cosmic microwave background, the faint afterglow of the early universe. In 2017 Niayesh Afshordi, Kostas Skenderis and colleagues took a class of holographic models of the universe's first moments, compared their predictions with satellite measurements of that afterglow, and set them against the standard model of cosmology. [14]

The holographic models turned out "competitive". The paper also says the standard model "does a better job globally", that the holographic ones fit marginally better only when the largest patterns on the sky are left out, and that applying holography to cosmology "is conjectural". [14] The data ruled out some versions of the models and allowed others. [14]

The University of Southampton's press release said the study provided "what researchers believe is the first observational evidence that our universe could be a vast and complex hologram", with as much support as the usual explanation. [15] A model that fits about as well as the standard one has survived a test. That is weaker than evidence that it is right.

The second study was built to find a graininess in space. Craig Hogan had proposed a model in which space itself jitters very slightly. Fermilab built the Holometer to look for it: two laser instruments with 40-meter arms, side by side and independent, with their signals compared. [16, 17] A jitter belonging to space should show up in both at once, while ordinary noise in each could be tracked down and removed.

![Two laser instruments side by side, each with a jagged signal below. One panel shows the prediction, with the two signals moving together. The other shows the result, with the two signals unrelated.](phy-6-holometer.svg "Hogan's model predicted a jitter shared by both instruments. The Holometer found no such shared jitter at the predicted level. A simplified diagram, not measured data.")

The shared jitter wasn't there. In December 2015 Fermilab announced that the team had "ruled out Hogan's theory of a pixelated universe", and Hogan stressed that it was only one theory. [17] The final paper in 2017 sets limits on a particular family of jitter patterns. [16] It didn't test the area limit or AdS/CFT, so it can't show that the universe isn't holographic.

## Thirty-three years in one table

Everything here is theoretical work except the two tests from 2015 to 2017. No black hole has been seen to give its information back.

| Year | Who | What they did | What came of it |
|---|---|---|---|
| 1993 | Page | Estimated how information could leave a black hole | It could stay hidden from simple approximations [5] |
| 1993 | ’t Hooft | Proposed describing the world on a two-dimensional grid | A proposal, with no working model [2] |
| 1994 | Susskind | Developed the proposal as "The World as a Hologram" | One switch per Planck area [3] |
| 1997 | Maldacena | Conjectured AdS/CFT | A concrete example, not proven [4, 7] |
| 2001 | Lloyd | Counted the universe's possible bits and operations | Huge but finite numbers [18] |
| 2002 | Bousso | Reviewed and generalized the area limit | No realistic counterexample found [1] |
| 2005 | Hawking | Recalculated in AdS | Argued information is preserved [6] |
| 2015, 2017 | Holometer team | Original experiment on space-time jitter | One model ruled out, limits on a family [16, 17] |
| 2017 | Afshordi and others | Original test of holographic early-universe models on sky data | Competitive, standard model better overall [14] |
| 2019 | Penington | Gravity calculation of an evaporating black hole | The Page curve appears [8] |
| 2019, 2020 | Almheiri and others | Introduced islands, then reviewed the method | The Page curve, not the exact state [9, 10] |
| 2025 | Antonini and others | Argued islands don't need a bath | The Page curve is observable in principle [12] |
| 2026 | Geng and others | Replied | The curve reflects what is left unmeasured [13] |

## Is a hologram the same as a simulation?

The case for a connection is easy to state. The universe seems to have a finite storage capacity, like a disk. The capacity is counted in bits, and ’t Hooft's description sounds like switches being updated over time. [1, 2] A description with one dimension fewer looks like the sort of shortcut a programmer would want. And when Bousso reviewed the limit in 2002, it still had no explanation. [1]

Seth Lloyd put numbers on the storage. In 2001 Lloyd calculated that the matter in the observable universe could register about 10<sup>90</sup> bits, or about 10<sup>120</sup> if gravity is counted using the holographic limit, and could have performed at most about 10<sup>120</sup> basic operations since the beginning. Lloyd noted that these also set the minimum a quantum computer would need to simulate the universe accurately. [18]

That makes the simulator's job finite, though enormous. It doesn't show that anyone is doing it. Lloyd's paper says a system's capacity to store and process information follows from the laws of physics, and it treats the idea of the universe as a computer as the more controversial reading. [18]

The objections are stronger. The limit comes from an argument about gravity, quantum theory and the second law, and no computer appears anywhere in it. [1] A hard drive has a capacity because of how it was built, but a finite capacity alone doesn't show that something was built. Saying "a computer explains the area rule" would need a reason why a computer must follow that rule, and since a programmer could choose any rule, the idea predicts none in particular.

The hologram is also not a program. AdS/CFT says two theories describe the same physics. [4, 6] It doesn't say that either one is being run, or that the flat one is the real one and the other a display. Nobody has shown that computing the boundary version would be cheaper, so the compute-saving story is a guess.

’t Hooft has separately pursued the idea that quantum mechanics could be a way of analyzing a system that is classical, meaning not quantum, at its core. [19] That comes closer to a world running on simple rules, but it is a proposal about nature, not evidence of a designer or a machine, and it is a different claim from the area limit. Related ideas are covered on the pages about [digital physics](phy-10-digital-physics.md) and [tests of the simulation hypothesis](phy-12-tests.md).

So here is what you can tell a friend. There is strong theoretical evidence, though no direct measurement, that the information a region can hold, measured in the careful way Bousso described, is limited by area and not volume. There is a well-supported but unproven example, AdS/CFT, where a world with gravity is fully described by a theory without it on the boundary. Whether our own universe works that way is open, and so is the meaning of the black hole calculations made since 2019.

The link to a simulation is weak. To make it stronger, someone would need a version of the simulation idea that predicts something ordinary physics doesn't, such as a particular limit or a particular glitch, and then find it. A holographic model that beat the standard model on sky data would be a win for holography, but it still wouldn't say whether anything is computing the universe.

## Sources

Most papers were read only in part, and four (8, 9, 12 and 19) only as abstracts. Bekenstein's and Hawking's original papers from the 1970s weren't opened, so their work is described through later reviews. The dispute over islands was active in 2026 and may have moved since.
