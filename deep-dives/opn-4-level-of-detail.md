---
id: opn-4
title: Do games cut corners to save computing, and does physics show the same shortcuts?
covers: [opn-4, agn-9, opn-14]
updated: 2026-12-22
phenomenon: {rating: Established, reason: "Level of detail, culling, fixed time steps, float limits, chaos, shadowing and the universality proofs are all documented. That physics contains any such shortcut is not."}
link: {rating: Weak, reason: "Games and physics share some maths, and physics can host computers. No shortcut of the game kind has been found in physics, and the one direct test of a grid came back empty."}
art: {file: opn-4.svg, alt: "Two panels. On the left a viewer with a cone: a detailed circle close up, a simpler hexagon further out, a small square far away, and two dashed circles outside the cone. On the right three wavy lines start together and drift apart.", caption: "Left: what a game engine does, full detail near the camera and nothing outside it. Right: what chaos does to a rounded calculation, the run drifts from the exact one but a true path stays close. Both are sketches."}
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

Game makers save computing by drawing far things crudely, skipping what the camera can't see, stepping physics in fixed ticks, and living with rounding errors. Physics has a few look-alikes: chaos amplifies rounding errors, and some simple rule sets turn out to be full computers. But no shortcut of the game kind has been found in the laws of nature, and the one tell-tale tested directly (a grid in space) hasn't shown up.

## Verdict

The game side is plain engineering and well documented. [1, 2, 3, 4] The chaos side is established maths: tiny errors grow, and for some systems a rounded run still follows a true one. [6, 8] The "accidental computer" side is proven: Rule 110 and the Game of Life can run any program, and a quantum-lattice question has been proved undecidable. [11, 14, 16]

My read on the simulation link: weak. Each of these ideas shows that computation is cheap to find and that approximations work. None shows that our physics is approximated. The one place where a game-style cut would show, a visible grid, has only produced limits. [17]

## The theory

Supporters of the idea say it like this. Any world run on a finite machine has to economise. It would draw detail only where an observer is looking (level of detail and culling), advance in fixed steps, and carry rounding error. If we found such fingerprints in physics, that would be a reason to suspect a machine. [3, 4, 2]

Three observations from real physics feed the idea. Quantum mechanics has "undetailed until measured" language that sounds like lazy rendering (see [PHY-1](phy-1-double-slit.md)). Chaos means that a computer with limited digits can't follow the exact path of a weather system or a planet's orbit, yet the result still looks like a plausible world. [7, 8] And very simple rules can contain full computers, so a universe built from simple rules could contain machines that simulate other worlds. [14, 15, 16]

## In plain words

Think of a video game with a huge map. The mountain far away is a flat cardboard shape, the building behind you isn't drawn at all, and the game checks physics sixty times a second whatever you're doing. All of it is invisible as long as you play normally. Walk to the mountain and the cardboard is swapped for rock.

The analogy breaks in a few places. A game cuts corners by working out what you see and then reducing it. Physics, as far as anyone has measured, doesn't reduce anything: interference patterns need the full detail of every path to come out right. A game also has an origin point and a camera, and its errors grow with distance from the origin. The universe has no marked centre, and no precision loss that grows with distance has been seen.

## Evidence for

### Games really do cut corners, and for the stated reason

Level of detail lowers a model's complexity as it moves away from the viewer, or by other measures of importance. The reduced quality "is often unnoticed because of the small effect on object appearance when distant or moving fast." [3] Culling throws away what can't be seen at all, such as objects outside the camera's view volume. [4] These are real, standard techniques whose purpose is to save work. That's the base of the analogy, and nobody disputes it.

### Fixed ticks and limited precision are real constraints

Fiedler's classic article on physics loops describes running the simulation in fixed steps, such as one sixtieth of a second, because the physics behaves differently depending on the step size. If the machine falls behind, one option is to clamp the number of steps and then "the simulation will appear to slow down under heavy load." [2] The Godot engine's documentation says floating-point precision "is the greatest when the value is close to 0.0" and falls as a player moves away from the origin, which makes objects "vibrate" far from the centre. [1] An old Minecraft bug, the Far Lands, came from floating-point and integer overflow errors that grew with distance from the world's centre. [5]

### Chaos means finite precision always matters

In a chaotic system, nearby starting points move apart exponentially. [6] Lorenz found this in 1961 when he restarted a weather run from a printout of 0.506 instead of 0.506127 and got a completely different forecast. [7] A study of three-body star systems compared ordinary double-precision runs with an arbitrary-precision code and found that "on average at least half of the conventional simulations diverge from the converged solution." [9] So finite digits really do change individual outcomes in chaotic physics.

### A rounded run can still be a real run

The shadowing lemma says that near a hyperbolic invariant set, a numerically computed path with rounding errors stays close to some true path with slightly different starting conditions. [8] My reading: that makes a finite-precision simulation of chaos a valid world, just not the one you meant. A rounded-off weather model can also give good long-run statistics. In a 2021 test, climate models run at far lower precision than the usual double precision gave small errors, and the authors found that "small rounding errors in the short-term forecast do not accumulate in time so as to disrupt the long-time statistics of the system." [10] That's the strongest point for "approximation needn't be visible".

### Simple rules can be computers

Matthew Cook proved that Rule 110, a one-line cellular automaton, is capable of universal computation, which Stephen Wolfram had conjectured in 1985. [14, 15] Conway's Game of Life is also Turing complete, and people have built programmable computers and self-copying patterns inside it. [16] So a universe with simple local rules could hold computers, and I'd count that as a fair point for the idea that "simulation" is not exotic.

### Physics has uncomputable questions

Cubitt, Perez-Garcia and Wolf proved that for some quantum spin-lattice models, nobody can write a program that decides whether the system has a spectral gap, the energy step above the lowest state. [11] The UCL release puts it as: "a general method to determine whether matter described by quantum mechanics has a spectral gap, or not, cannot exist." [12] A later paper showed the same for one-dimensional chains, where the system can behave one way up to an uncomputably large size and then switch. [13]

## Evidence against

### No shortcut of the game kind has been found

My summary of the sources: games leave signatures (distance-dependent precision loss, pop-in, a tick), and physics shows none. Beane's team asked what a cubic-lattice simulation would look like and put the lattice spacing at no larger than about 10<sup>-11</sup> GeV<sup>-1</sup> (so inverse spacing above about 10<sup>11</sup> GeV) from the high-energy end of the cosmic-ray spectrum. [17] The tell-tale they suggested, a lack of rotational symmetry in the highest-energy cosmic rays, is a limit, not a detection. For the tick and the speed cap, see [PHY-4](phy-4-speed-of-light.md).

### Level of detail is lossy, quantum mechanics isn't

An engine's cheaper version throws information away. A quantum system that hasn't been measured carries full interference information, so it isn't a cheap sketch of the measured outcome. This is the standard counterpoint and the topic entry's own. [PHY-1](phy-1-double-slit.md) covers what "observation" means in quantum physics, and it isn't a person looking.

### A game's errors depend on the origin

Godot's limits come from distance to the origin. [1] The universe has no origin, and engines patch it by hand with double precision or by shifting the origin. [1] Nothing like either has been seen in physics.

### Computing power isn't being a computer

Turing completeness says a system can run any program if set up right. It doesn't say the system is running one. Life and Rule 110 are universal only when someone sets up the starting pattern. [14, 16] That's my reasoning, and the topic entry says the same.

### The undecidability result is about idealised lattices

The Hamiltonian theorem is about a general method for a family of lattice models, built through a specific construction, in the limit of infinite size. [11] The authors say their results are "still a long way from proving" that specific famous conjectures can't be answered. [11] Cubitt adds that particular cases can be solvable even when the general problem is undecidable. [12] It says what mathematics can prove about idealised models, not what a lab sees.

### Shadowing has limits

The statement is for hyperbolic sets, and Wikipedia adds that "some shadowing trajectories may not always be physically realizable." [8] Whether the real universe satisfies the conditions over its whole history isn't established. My reading: so "rounding noise would look like ordinary noise" is a plausible idea and not a result.

### Cost arguments cut the other way

A 2025 paper by Franco Vazza uses the link between information and energy to argue that the energy needed to simulate the visible universe, Earth, or even a low-resolution Earth is "entirely incompatible with physics, or (literally) astronomically large" if the host universe has the same physics as ours. [18] The paper concludes that only a host with very different physics could do it. I read only part of it, and it's one author's estimate that assumes a particular kind of simulation. It does show that "cutting corners" cuts both ways: corner-cutting only helps if the cuts are deep enough.

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Lorenz, as told in [7] | 1961 | Weather model restarted from a rounded printout | One model run | Rounding 0.506127 to 0.506 gave a completely different forecast | Became the founding example of chaos |
| Boekholt and Portegies Zwart [9] | 2014 | Three-body star systems, double precision against arbitrary precision | An ensemble of runs (count not recorded) | At least half of the ordinary runs diverge from the converged solution, though the ensemble statistics held up | Single group |
| Paxton and others [10] | 2021 | Lorenz system, shallow water and a simplified climate model at low precision | Three models | Single precision more than enough, half often enough, long-run statistics kept | Same group continued the work (search summary only) |
| Cook [14] | 2004 | Proof that Rule 110 is universal | Mathematical proof | Rule 110 can run any program | Described as proven in [15] |
| Cubitt, Perez-Garcia and Wolf [11, 12] | 2015 | Proof for 2D lattice Hamiltonians | Mathematical proof | No algorithm decides whether the gap exists | Extended to 1D by Bausch and others [13] |
| Beane, Davoudi and Savage [17] | 2012 | Compare a cubic-lattice universe with data | Cosmic-ray spectrum, muon g-2, other numbers | Inverse lattice spacing above about 10<sup>11</sup> GeV | Not repeated that I found |
| Vazza [18] | 2025 | Energy cost of simulating the universe or Earth | Three scenarios | Costs are impossible for a host with our physics | One paper, no reply seen |

The shadowing lemma itself is from Hammel, Yorke and Grebogi in 1988. I know it from Wikipedia's summary and didn't open the paper. [8]

### Newer than the topic entry

- Vazza's 2025 paper is the most direct recent attempt to put numbers on the cost of simulating a universe. [18]
- Godot's current docs (4.8) still say double-precision builds or origin shifting are the fixes for large worlds. [1]
- I found no 2025-26 paper in the sources I opened that searched real physics data for a game-style signature such as distance-dependent precision loss.

## What people get wrong

### "The universe only renders when someone looks"

Level of detail depends on where a camera is. Quantum measurement is an interaction with equipment, and the topic entry calls the conscious-viewer version a misreading. The "undetailed until measured" idea also conflicts with interference, which needs the full detail. See [PHY-1](phy-1-double-slit.md) for what the experiments show.

### "Turing complete means it's running a program"

Turing complete means it could run any program with the right starting pattern and enough room. [14, 16] Most arrangements in Life and Rule 110 do nothing that looks like a program. That reading is mine, built from how the sources define universality.

### "Chaos means a simulation could never be accurate"

Chaos defeats prediction of one exact path. [6, 7] It doesn't make a rounded run wrong in kind: shadowing says the rounded path stays near a true one in the right conditions. [8] The two ideas answer different questions.

### "Undecidable means physics is broken or unknowable"

The proof says no single program can settle the question for every model in a family. [11] Cubitt's own comment is that individual cases may still be solvable. [12]

### "Floating-point trouble is a game-only problem"

Scientific simulations meet it too. N-body astronomers use arbitrary-precision code to check ordinary double-precision runs, and found them diverging. [9] Climate modellers test how few digits they can get away with. [10]

## People and story

Edward Lorenz's accidental discovery is the standard tale: he typed in a rounded number to save time and found two months of simulated weather had become something else. [7] Hammel, Yorke and Grebogi then argued in 1988 that numerical orbits of chaotic systems still represent true ones. [8]

John Conway devised the Game of Life in 1970, and Martin Gardner described it in his Scientific American column. [16] Cook's Rule 110 proof has a feud attached: he presented it at a conference before Wolfram's book appeared, and a legal dispute over a non-disclosure agreement followed. [15] Matthew Cook says in his paper that he developed the proof while assisting Wolfram on research for *A New Kind of Science*. [14]

Glenn Fiedler wrote "Fix Your Timestep!" in 2004 as a practical guide for game programmers, and it's still the standard reference for fixed-step physics loops. [2] I haven't checked how widely it's cited, so "standard" is my impression. Toby Cubitt, with David Perez-Garcia and Michael Wolf, published the spectral-gap result in Nature in 2015. [12]

## Existing media

I haven't watched or listened to any video for this page.

- Fiedler's article is a good plain-language read on why games use fixed ticks. [2]
- The UCL press release on the spectral-gap result is the easiest way into it. [12]
- Godot's documentation page is a clear explanation of float precision for non-programmers. [1]

Overdone: "we're in a simulation because games work this way". Not covered in anything I found: what the game comparison would predict that physics could contradict, and how little chaos has to do with whether anything is simulated.

## What would prove it wrong

No result can rule out "we're simulated" in general. These could rule out narrow versions.

### Already tried

- A cubic grid with a spacing reachable by cosmic-ray data. The data put the spacing very small. [17]
- A same-physics host that has enough energy. Vazza's estimates say no, if they hold. [18]

### Could still be done

- Look at the arrival directions of the highest-energy cosmic rays for the lattice pattern Beane's team described. [17]
- Look for physical effects that grow with distance from any fixed point. My suggestion, and nobody I read proposes a dataset for it.
- Test whether a real, physically measurable system ever shows the size-dependent switch the undecidability proofs describe. [13]

### Could any of them say yes?

My reasoning: a yes would be a repeatable effect that tracks a coordinate, a scale or a tick, with a formula. Nothing like that has turned up, and engineers can patch such effects out. A host could hide any of them, so "no" never settles anything.

## Rabbit holes

- Does "unobserved means undetailed" survive quantum interference: [Could we see light behave as if it were rendered on observation?](phy-1-double-slit.md)
- The top speed as a tick rate: [Is the speed of light a computer's speed limit?](phy-4-speed-of-light.md)
- The wider "universe as computation" family: [Is the universe made of information or computation?](phy-10-digital-physics.md)
- A general guide to testing for a simulator: [Could we test whether we're in a simulation?](phy-12-tests.md)
- Learned world models that stay consistent for only a few minutes behave a bit like a level-of-detail world: [Can AI learn a world?](opn-5-learned-worlds.md)
- The original entries: [OPN-4](../topics/new-themes.md#opn-4), [OPN-14](../topics/new-themes.md#opn-14) and [AGN-9](../topics/case-against.md#agn-9).
- For hypothesis A: a world that only needs detail near its organisms would be cheap to run. That's my idea, and nobody I read has argued it.

## Content kit

### 60-second script

Video games cheat to save computing. Faraway mountains are flat cardboard. Things behind you aren't drawn. The physics runs on a fixed tick. And far from the map's centre the numbers get sloppy and objects start to shake.

Does physics cheat the same way? We looked for the fingerprints. A grid in space would show up in the highest-energy cosmic rays. It hasn't. Chaos does make rounding errors blow up, but a rounded run can still follow a true one. And yes, tiny rule sets like Rule 110 are real computers. That proves computing is cheap, not that we're being computed.

The honest score: the game tricks are real, the maths is real, and no cheat has turned up in the universe. If you were building a world, which corner would you cut first?

### Slide outline

1. Title over the camera cone and the drifting lines
2. What games cut: detail, hidden objects, ticks
3. What goes wrong far from the origin
4. Chaos: Lorenz and the rounded number
5. Shadowing: a rounded run can still be real
6. Accidental computers: Rule 110 and Life
7. Undecidable physics
8. What a cheat in physics would look like
9. Popular errors
10. Close: which corner would you cut?

### Short quotes

> "is often unnoticed because of the small effect on object appearance when distant or moving fast." [3]

> "Precision is the greatest when the value is close to 0.0" [1]

> "the simulation will appear to slow down under heavy load" [2]

> "on average at least half of the conventional simulations diverge from the converged solution" [9]

> "a general method to determine whether matter described by quantum mechanics has a spectral gap, or not, cannot exist" [12]

### Visual ideas

- The two-panel picture at the top, redrawn from the sketch.
- A game scene with three zones: full detail, coarse, not drawn. Needs drawing.
- Two lines starting 0.506 and 0.506127 apart and then splitting. Needs drawing; the Lorenz system is standard maths.
- Rule 110 and Life patterns are easy to render yourself. Check Wikipedia image licences before reusing theirs.

## Sources and gaps

What I couldn't find, open or settle:

- I didn't open Lorenz's 1963 paper (the journal page returned nothing readable), the Hammel, Yorke and Grebogi paper (403), or Feynman's "Simulating Physics with Computers" (the publisher blocked the request).
- The Chandramoorthy and Wang paper on non-physical shadowing and a 2022 follow-up on stochastic rounding did not open, so claims about them aren't made.
- I read Cook's paper and Cubitt's papers only in part, and didn't check the proofs.
- I didn't read Vazza's full energy calculations or any response to them.
- Wikipedia is the source for Lorenz's 1961 story, the shadowing lemma's wording, culling, level of detail, Life and Rule 110 history. Treat those as secondary.
- Beane's paper was read in part, and I haven't checked whether anyone has run the proposed cosmic-ray test.
- I haven't watched any video.
