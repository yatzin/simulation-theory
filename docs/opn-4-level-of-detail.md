---
id: opn-4
title: Do games cut corners to save computing, and does physics show the same shortcuts?
covers: [opn-4, agn-9, opn-14]
updated: 2026-12-23
phenomenon: {rating: Established, reason: "Level of detail, culling, fixed time steps, float limits, chaos, shadowing and the universality proofs are all documented. That physics contains any such shortcut is not."}
link: {rating: Weak, reason: "Games and physics share some math, and some physical models can act as computers. No shortcut of the game kind has been found in physics. Cosmic-ray data limit how coarse a grid in space could be, and no grid has been found."}
art: {file: opn-4-hero.svg, alt: "A game seen from above. A player looks to the right. A rock near the player is drawn in full detail, a farther one is rougher, the farthest is a plain block, and an object behind the player is not drawn.", caption: "A common way games save work: full detail up close, rougher shapes farther away, and nothing for what the camera can't see. A simplified diagram."}
sources:
  1: {title: "Large world coordinates", who: Godot Engine documentation, url: "https://docs.godotengine.org/en/stable/tutorials/physics/large_world_coordinates.html", read: full}
  2: {title: "Fix Your Timestep!", who: Glenn Fiedler, year: 2004, url: "https://gafferongames.com/post/fix_your_timestep/", read: part}
  3: {title: "Level of detail (computer graphics)", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Level_of_detail_(computer_graphics)", read: part}
  4: {title: "Hidden-surface determination", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Hidden-surface_determination", read: part}
  5: {title: "Far Lands", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Far_Lands", read: part}
  6: {title: "Chaos", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/chaos/", read: part}
  7: {title: "Butterfly effect", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Butterfly_effect", read: part}
  8: {title: "Shadowing lemma", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Shadowing_lemma", read: full}
  9: {title: "On the Reliability of N-body Simulations", who: Tjarda Boekholt and Simon Portegies Zwart, year: 2014, url: "https://arxiv.org/pdf/1411.6671", read: part}
  10: {title: "Climate Modelling in Low-Precision: Effects of both Deterministic & Stochastic Rounding", who: "E. Adam Paxton, Matthew Chantry, Milan Klöwer, Leo Saffin and Tim Palmer", year: 2021, url: "https://arxiv.org/pdf/2104.15076", read: part}
  11: {title: "Undecidability of the Spectral Gap", who: "Toby Cubitt, David Perez-Garcia and Michael Wolf", year: 2015, url: "https://arxiv.org/pdf/1502.04573", read: part}
  12: {title: "Mind the gap - it's been proved unsolvable", who: "UCL Faculty of Mathematical & Physical Sciences", year: 2016, url: "https://www.ucl.ac.uk/mathematical-physical-sciences/news/2016/feb/mind-gap-its-been-proved-unsolvable", read: full}
  13: {title: "Undecidability of the Spectral Gap in One Dimension", who: "Johannes Bausch, Toby Cubitt, Angelo Lucia and David Perez-Garcia", year: 2018, url: "https://arxiv.org/pdf/1810.01858", read: part}
  14: {title: "Universality in Elementary Cellular Automata", who: Matthew Cook, year: 2004, url: "https://wpmedia.wolfram.com/uploads/sites/13/2018/02/15-1-1.pdf", read: part}
  15: {title: "Rule 110", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Rule_110", read: part}
  16: {title: "Conway's Game of Life", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life", read: part}
  17: {title: "Constraints on the Universe as a Numerical Simulation", who: "Silas Beane, Zohreh Davoudi and Martin Savage", year: 2012, url: "https://arxiv.org/pdf/1210.1847", read: part}
  18: {title: "Astrophysical constraints on the simulation hypothesis for this Universe: why it is (nearly) impossible that we live in a simulation", who: Franco Vazza, year: 2025, url: "https://arxiv.org/pdf/2504.08461", read: part}
---
## Hook

Video games stay fast by quietly cutting corners, and some people wonder whether the universe does the same.

A game draws a distant mountain roughly, skips whatever is behind you, and moves its world forward in small jumps. If our world were running on someone's computer, you might expect to catch it doing something similar.

Physics does have a few things that look a bit like a game's tricks. The question is whether any of them is really a shortcut, or whether the resemblance ends at the surface.

## How a game saves work

Picture a game with a large open landscape. Drawing every object in it at full detail, many times a second, would take far more work than most machines can manage. So the game spends its effort where you're likely to notice.

One trick is to keep several versions of the same object, some detailed and some crude. When the object is far away, the game draws a crude one. As you walk closer, it swaps in a richer one.

![A player walks toward a rock. The rock is drawn with four corners when far away, eight corners at middle distance, and full detail up close.](opn-4-lod.svg "The same rock, drawn three ways depending on how far away the player is. A simplified diagram.")

This is called level of detail. Besides distance, a game can use other measures, such as how important an object is or how fast it's moving past. You often don't notice, because the difference is small on something distant or quick. [3]

A second trick is to not draw what can't be seen at all. Objects outside the camera's field of view are thrown out before drawing, and so are surfaces hidden behind solid things such as walls. [4] This is called culling.

Both are ordinary, deliberate engineering. The world in the game isn't finished everywhere at once. It's finished where the camera needs it.

## Jumps in time, gaps between numbers

A game also has to move things, and it does that in steps. It works out where everything is, waits a tiny moment, and works it out again.

One common recipe uses steps of a fixed size, such as one sixtieth of a second. The reason is that the results depend on the step size. With steps that are too big, a fast object can pass straight through a wall, or a simulated spring can fly apart. If the computer can't keep up, a programmer can cap the number of steps per frame, and the game's world appears to slow down. [2] Glenn Fiedler set out these problems in a 2004 guide for game programmers called "Fix Your Timestep!" [2]

The other limit is on numbers. A computer stores a position using a limited number of digits, in a format called floating point. That means only certain positions can be stored, and an object has to sit on the nearest one.

The available positions aren't evenly spread. They're packed tightly near the center of the game world, the point where all coordinates are zero, and spaced more widely the farther out you go. [1]

![Three rows of tick marks showing allowed positions. Near the center the marks are very close together. Farther out they are wider apart, and a dot jumps from mark to mark.](opn-4-float.svg "In single precision, the smallest step a position can take grows with distance from the center. Distances are in the game's own units, often meters. Figures from the Godot game engine's documentation; spacing not to scale.")

The documentation for the Godot game engine says precision is greatest close to zero, and that far from it objects can appear to "vibrate" as their position snaps to the nearest storable value. It offers two cures: use numbers with more digits (double precision), or keep moving the center so it stays near the player (origin shifting). [1]

Early versions of Minecraft showed what happens without a cure. Errors from this kind of rounding, together with numbers overflowing their limits, built up with distance from the world's center. Very far out, the landscape broke into a wall of corrupted terrain that players called the Far Lands. [5]

So a game leaves clues if you know where to look. Its detail depends on the viewer, its time moves in ticks, and its accuracy depends on how far you are from a special point.

## Why look for this in physics

The simulation hypothesis is the idea that our world, including us, is a computer simulation run by someone else. Its best-known defense is [a philosopher's argument](phl-1-bostrom-multiverse.md). The line of thought about shortcuts is narrower: any computer with limited power would have to economize, and economizing might leave marks we could find.

Three things in real science make people suspect such marks. Quantum physics, the physics of very small things, behaves differently depending on whether something has been recorded. Some natural systems magnify the tiniest rounding error. And some very simple rules turn out to be able to run any computer program.

Each of these is a real and well-studied fact. What needs checking is whether any of them is a shortcut.

## Looking for the game's clues in physics

### A grid in space

A game's ticks and storable positions amount to a grid: there's a smallest step, and nothing in between. Could space and time be built that way?

In 2012 the physicists Silas Beane, Zohreh Davoudi and Martin Savage asked what we'd see if the universe were simulated on a cubic grid, something like a three-dimensional sheet of graph paper with time also cut into steps. They had to assume a particular method of building the simulation, based on how physicists themselves simulate tiny patches of space. [17]

Their tightest limit came from cosmic rays, which are particles that arrive from space, some carrying enormous energy. A grid would limit how much energy a particle could have: the coarser the grid, the lower the ceiling. Since very energetic particles do arrive, the grid, if there is one, has to be very fine. [17]

In their units, the spacing can be no larger than about 10<sup>-11</sup> GeV<sup>-1</sup>. [17] Converted to everyday units, that's about 2 × 10<sup>-27</sup> meters (10<sup>-11</sup> × 1.97 × 10<sup>-16</sup> meters). It's hundreds of billions of times smaller than the femtometer, the unit used to measure the nuclei of atoms.

The number of cosmic rays does drop off at very high energies. Physics has an ordinary explanation: such particles collide with the faint leftover light that fills the universe and lose energy. A very particular grid spacing could also produce a cutoff, and the authors pointed out how to tell them apart. If a cubic grid set the ceiling, the highest-energy cosmic rays would not be the same in every direction. They would follow the shape of the grid. [17]

![Two diagrams of energy limits by direction. On the left the limit is a circle, the same in every direction. On the right it is a rounded square, varying with direction.](opn-4-grid.svg "What a cubic grid could do to the highest-energy cosmic rays, if the grid set their energy limit. The shapes are illustrative, not data.")

That pattern is a proposed sign, and Beane's team didn't report seeing it. What their work gives is a limit: it says how fine a grid would have to be, and doesn't show that one exists or rule out a much finer one. A related idea treats [the speed of light as a processor's speed limit](phy-4-speed-of-light.md).

### A center where accuracy is best

Godot's trouble comes from distance to one special point. [1] Physics has no known center of that kind, and no one has reported that measurements get coarser the farther you are from some place.

The absence doesn't settle much. Engines already hide the problem with more digits or by shifting the center. [1] A capable simulator could do the same, and then there'd be nothing to see.

### Is quantum physics a rough sketch?

Fire particles one at a time at a barrier with two slits and they build up stripes on a screen behind it. Arrange for something to record which slit each one used, and the stripes go away. People sometimes read this as the universe drawing detail only when someone looks.

The word "observe" causes the trouble. In quantum physics, an observation is any physical interaction that leaves a record, such as a detector, a stray particle of light or an air molecule. No conscious person is needed. The [double-slit experiments](phy-1-double-slit.md) show this.

There's a second problem with the comparison. Level of detail saves work by throwing information away. The stripes come from both possible routes contributing to the result, so the unrecorded particle can't be a crude stand-in that ignores one of them. The calculation needs the full detail of every path to come out right.

A defender could suggest a different shortcut: the simulator calculates everything about the unrecorded particle and only picks a definite result when a record forms. That is possible. But it matches ordinary quantum physics in every experiment, so no observation would favor it, and it no longer looks like level of detail.

## Chaos: when the last digit matters

Some systems magnify small differences. Start them from two almost identical states and the gap between the two keeps multiplying, until the two histories look nothing alike. This behavior is called chaos. [6] The growth is typically exponential, which means the gap multiplies by a similar factor in each stretch of time, until it's as large as the system allows. [6]

The meteorologist Edward Lorenz ran into it in 1961. Lorenz wanted to look more closely at part of a weather simulation, and as a shortcut restarted it from the middle, typing in numbers from an earlier printout. The printout showed 0.506. The computer had been working with 0.506127. The new forecast was completely different. [7]

![Two wavy lines, starting at 0.506127 and 0.506, lie on top of each other for a long stretch and then go separate ways.](opn-4-lorenz.svg "A tiny difference in the starting number stays invisible for a while, then takes over. A simplified diagram using a standard textbook chaos system, not Lorenz's weather model.")

Lorenz later described what the printouts showed:

> "the differences more or less steadily doubled in size every four days or so, until all resemblance with the original output disappeared somewhere in the second month." [7]

Those are days of simulated weather. Doubling adds up quickly: ten doublings, or about 40 days at that rate, make a difference about a thousand times bigger (2<sup>10</sup> = 1,024).

This isn't only a weather or game problem. In 2014 the astronomers Tjarda Boekholt and Simon Portegies Zwart simulated many systems of three stars pulling on one another, twice each. One version used the usual method, with standard double-precision numbers. The other used special software that could carry as many digits as needed and take ever finer steps until the answer stopped changing. [9]

On average, at least half of the usual runs ended up so far from the careful ones that the two couldn't be compared case by case. [9] The errors came from both of a game's limits: stepping through time in finite jumps, and rounding the numbers. [9]

The statistics across the whole batch still came out right, provided the time steps were small enough and runs that badly broke conservation of energy were thrown out. [9] Each individual story could be wrong while the overall picture held.

## A rounded run can still be a real one

If rounding sends a chaotic simulation off course, you might conclude that a computer could never produce a believable world. There's a catch in that reasoning.

The rounded run does leave the path it was supposed to follow. But there may be a different starting point, very close to the first, whose exact path stays right beside the rounded run. The rounded run is then a close copy of something that really could happen, only not the thing you asked for.

![A gold rounded run. An exact path from the same start wanders away from it. An exact path from a slightly different start stays alongside it.](opn-4-shadow.svg "The rounded run strays from the exact path with the same start, yet another exact path, starting slightly elsewhere, stays with it. A drawn diagram, not computed data.")

A mathematical result called the shadowing lemma says when this is guaranteed. For a well-behaved kind of chaotic region that mathematicians call hyperbolic, any wanted level of closeness can be met: if the rounding errors are small enough, some true path "shadows" the computed one. [8] A 1988 paper by Stephen Hammel, James Yorke and Celso Grebogi carries the title "Numerical orbits of chaotic processes represent true orbits". [8]

The guarantee has limits. It's stated for those hyperbolic regions, and some shadowing paths may not be physically possible. [8] Nobody has established that the real universe meets the conditions over its whole history.

Long-run averages can survive rounding too. In 2021 E. Adam Paxton, Tim Palmer and colleagues ran three models used to study climate and fluid flow, up to a simplified model of the global atmosphere, with far fewer digits than usual. Single precision was more than enough, and half precision was often sufficient. In their tests, "small rounding errors in the short-term forecast do not accumulate in time so as to disrupt the long-time statistics of the system." [10]

So chaos doesn't show that a simulated world would look broken. It means a simulator couldn't promise one exact future with limited digits, while still producing a world with believable behavior. For someone inside, that might look like ordinary randomness. That last step is a reasonable possibility, and nothing here proves it.

## Simple rules that can compute

Take a single row of cells, each either filled or empty. To make the next row, look at each cell and its two neighbors, and follow a fixed table of eight cases. Then do it again. This particular table is called Rule 110. [15]

![The eight cases of Rule 110, and below them thirty rows built from a single filled cell, forming a growing triangle of irregular patterns.](opn-4-rule110.svg "Rule 110 applied row after row. The pattern shows how the rule works; on its own it isn't running a useful program. Computed from the rule.")

The scientist Stephen Wolfram conjectured in 1985 that this tiny rule could do anything a computer can. Matthew Cook proved it, publishing in 2004. [14, 15] The proof needs an endlessly long row, set up with a particular repeating background and a carefully arranged starting pattern that serves as the program. [14, 15]

A system that can run any program in this sense is called universal, or Turing complete, after the mathematician Alan Turing.

The history has a quarrel in it. Cook developed the proof while assisting Wolfram with research for Wolfram's book *A New Kind of Science*. [14] Cook presented it at a conference before the book appeared, a legal dispute over a non-disclosure agreement followed, and Wolfram's company blocked publication for several years. [15]

A better-known example uses a flat grid. In the Game of Life, devised by the British mathematician John Conway in 1970, each cell is alive or dead. A live cell survives with two or three live neighbors, and a dead cell with exactly three comes alive. All other cells end up dead. Martin Gardner introduced it to a wide public in his Scientific American column that October. [16]

Some patterns in Life travel. The one below, called a glider, rebuilds itself one square diagonally along every four steps.

![A grid with a five-cell shape that changes form step by step and moves diagonally down and to the right.](opn-4-life.svg "A glider moving across the grid. Nothing tells it to move; the motion comes from the rules. Computed from the rules.")

Life is universal too, and people have built working computer designs and self-copying patterns inside it. [16]

This gives the simulation idea a fair point. Computing doesn't require chips or engineers; very simple rules are enough. A universe with simple rules could contain computers, and computers could run simulated worlds.

It doesn't follow that such a universe is itself running a program in any useful sense. Universal means it could run any program if set up correctly. Being able to isn't the same as doing it. A randomly filled Life grid is following the rules without anyone's program in it.

## A question no program can answer

A similar thing turns up in quantum physics. A quantum material can only have certain energies, a bit like rungs on a ladder. The bottom rung is its lowest energy. The distance to the next is called the spectral gap. Whether that gap stays open or closes as the material gets larger and larger affects how it behaves. [12]

In 2015 Toby Cubitt, David Perez-Garcia and Michael Wolf studied mathematical models of materials: an endless flat grid of quantum parts, each interacting with its neighbors by the same rule. They built the rules so that the material in effect carries out a computer program, and whether there's a gap depends on whether that program ever stops. [11]

Turing had shown that no method can always tell whether a program will eventually stop. So no method can always tell whether these materials have a gap. [11] Mathematicians call such a question undecidable. Cubitt put it this way in a university announcement:

> "a general method to determine whether matter described by quantum mechanics has a spectral gap, or not, cannot exist." [12]

In 2018 Johannes Bausch, Cubitt, Angelo Lucia and Perez-Garcia showed the same for one-dimensional chains. Some of their chains behave as though gapped at every length up to an uncomputably large one, and then switch. [13]

![A short chain and a much longer chain both show a gap above the lowest energy. A chain past a certain size has levels crowded together with no gap.](opn-4-gap.svg "What one of the specially built chains does: it looks gapped until it is long enough, then isn't. A schematic, not to scale.")

The result is about a general method for a whole family of idealized models. Cubitt notes that particular cases can still be solvable. [12] The authors also say their work is "still a long way from proving" that specific famous open problems are unanswerable. [11] It doesn't make physics broken or unknowable, and it's a statement about mathematical models more than about what a lab will measure. Such results also raise the question of [whether physics could be simulated at all](agn-5-undecidable-physics.md).

For our question it's a puzzle in both directions. It shows computation hiding inside physics. It isn't a shortcut, and nothing about it saves anyone work.

## Would cutting corners even be enough?

Handling information takes energy, and physics sets limits on how little. In 2025 the astrophysicist Franco Vazza used that link to estimate the cost of three simulations: the whole visible universe, the Earth alone, and a low-detail Earth that only gets right what our instruments can probe. [18]

Vazza concluded that the energy or power needed is in every case "entirely incompatible with physics, or (literally) astronomically large", even for the low-detail version. A universe with the same physics as ours couldn't do it, and only one with very different physics could. [18]

This is one author's estimate, and it rests on assumptions about how such a simulation would work. It also says nothing firm about a host universe with different laws, which we have no way to study. What it does show is that "they could cut corners" isn't free: the cuts would have to be deep enough to pay for themselves.

## What would count as a sign

No result can rule out "we're simulated" in general, because a clever enough simulator can be imagined to hide anything. Narrower versions can be tested, the ones that say what gets saved and what that would look like.

The clearest existing proposal is Beane's: check whether the highest-energy cosmic rays show the pattern of a cubic grid. [17] It tests one kind of grid, built one way. A grid much finer than the current limit, or one that isn't cubic, could escape.

Two other checks follow from the game comparison, though neither is a proposal from the studies here. One could look for physical effects that grow with distance from some fixed point, as a game's rounding errors do. Or one could try to catch a material switching behavior at a certain size, as the constructed chains do, although finding that would tell us about physics more than about a simulator.

A convincing sign would be a repeatable effect that follows a grid direction, a scale or a tick according to a definite formula, and that ordinary physics doesn't explain. Nothing like that has turned up. Physicists and philosophers have suggested [other possible tests](phy-12-tests.md).

The studies, oldest first. None is a replication of another.

| Who | Year | What they did | What they found |
|---|---|---|---|
| Lorenz [7] | 1961 | Restarted a weather simulation from a rounded number | A completely different forecast |
| Cook [14] | 2004 | Mathematical proof about Rule 110 | With the right setup it can run any program |
| Beane, Davoudi and Savage [17] | 2012 | Asked what a grid-based simulated universe would show, and compared with data | Any such grid must be very fine; proposed a cosmic-ray sign |
| Boekholt and Portegies Zwart [9] | 2014 | Compared usual and very high precision simulations of three stars | At least half of individual runs diverged; batch statistics held up under conditions |
| Cubitt, Perez-Garcia and Wolf [11] | 2015 | Mathematical proof about flat grids of quantum parts | No general method can decide if there's a gap |
| Bausch and others [13] | 2018 | Extended the proof to chains | The same holds in one dimension |
| Paxton and others [10] | 2021 | Ran climate and fluid models with fewer digits | Long-run statistics could be kept |
| Vazza [18] | 2025 | Estimated the energy cost of simulating the universe or Earth | Not possible for a host with physics like ours |

## What it adds up to

The game side is plain, documented engineering: games simplify what's far away, skip what's hidden, step through time and round their numbers. [1, 2, 3, 4]

Physics offers real echoes. Chaos magnifies tiny errors, and in well-behaved cases a rounded calculation still tracks a true path. [6, 8] Very simple rules can compute anything, and some questions about model materials can't be settled by any program. [11, 14, 16]

None of those is evidence that our world is being simplified. They show that approximation can work and that computation is easy to come by. Neither tells you that anyone is doing the computing. Where a game would leave a clue, such as a grid, a favored center or missing detail, nothing has been found, although a careful enough simulator could have avoided leaving it.

So the link to the simulation hypothesis is weak. A version that names a grid can be tested, and so far the data only say that such a grid must be very fine. A version that lets the simulator hide every shortcut can't be tested at all, and being possible doesn't make it likely.

Still open: whether the cosmic-ray pattern is there for some grid, and whether nature satisfies the conditions that would let rounding pass unnoticed. A related question, whether a world could be [cheap enough to simulate](opn-5-learned-worlds.md) at all, depends on answers nobody has yet.

## Sources

Most of the research papers were read in part, and their proofs and energy calculations haven't been checked independently here. The history of Lorenz's discovery, and the accounts of culling, level of detail, the shadowing lemma, Rule 110 and the Game of Life, come from Wikipedia and should be treated as secondary.
