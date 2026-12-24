---
id: opn-3
title: Do unknowable tiny programs and "least action" physics say anything about a computed world?
covers: [opn-3, opn-7]
updated: 2026-12-22
phenomenon: {rating: Established, reason: "Both are settled mathematics: the busy beaver numbers grow faster than any computable function, and action principles give the same equations as the usual local rules."}
link: {rating: None, reason: "They describe idealised machines and a way of writing physics. Neither needs a simulation, and neither gives a test for one."}
art: {file: opn-3.svg, alt: "A line chart on a log scale. Dots for 1, 2, 3, 4 and 5 states read 1, 6, 21, 107 and 47,176,870 steps. The line climbs steeply to the fifth dot. An arrow at 6 states points off the top, labelled more than 2 up-up-up 5, unsettled.", caption: "The most steps an n-state machine can run before it halts, drawn on a log scale so the first five values fit. The 6-state value is still unknown."}
sources:
  1: {title: "Determination of the fifth Busy Beaver value", who: "The bbchallenge Collaboration, arXiv", year: 2025, url: "https://arxiv.org/abs/2509.12337", read: abstract}
  2: {title: "Busy beaver", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Busy_beaver", read: part}
  3: {title: "Chaitin's constant", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Chaitin%27s_constant", read: part}
  4: {title: "Action principles", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Stationary-action_principle", read: part}
  5: {title: "Hamilton's principle", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Hamilton%27s_principle", read: part}
  6: {title: "Path-integral formulation", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Path_integral_formulation", read: part}
  7: {title: "With Fifth Busy Beaver, Researchers Approach Computation's Limits", who: "Ben Brubaker, Quanta Magazine", year: 2024, url: "https://www.quantamagazine.org/amateur-mathematicians-find-fifth-busy-beaver-turing-machine-20240702/", read: part}
  8: {title: "BusyBeaver(6) is really quite large", who: "Scott Aaronson, Shtetl-Optimized", year: 2025, url: "https://scottaaronson.blog/?p=8972", read: part}
  9: {title: "Variational integrator", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Variational_integrator", read: part}
  10: {title: "Richard P. Feynman, Nobel Lecture", who: "NobelPrize.org", year: 1965, url: "https://www.nobelprize.org/prizes/physics/1965/feynman/lecture/", read: part}
---
## Hook

Because both are real maths, and both are about rules, not about our universe. A 5-rule machine can run for exactly 47,176,870 steps before it stops, and nobody can write down a formula for the next machine up. [1] Physics can be written as "the path taken is the one where one quantity stops changing". [4] Neither fact needs a designer, and neither can show we're in a simulation.

## Verdict

Established, with a catch. The busy beaver numbers and the action principle are both solid results. The simulation link is None, because they say what rules can do in general and nothing about who or what runs ours. [1, 5]

The busy beaver function is proved uncomputable: it "grew faster than any computable function". [2] That's a limit on any program that tries to predict other programs. It says nothing about whether physics is such a program.

Action principles are equivalent to the ordinary equations of motion. [5] A reader who hears "nature optimises something" and thinks "solver" is reading a convenient way of writing into the world. In quantum theory the "search" comes from interference, with no look-ahead. [4, 6]

My read: the useful lesson is narrow. If the world were computed by short rules, we shouldn't expect to be able to predict everything about it. That follows from the maths and holds whether or not anyone is running it. It doesn't help decide whether anyone is.

## The theory

Start with two facts about simple rules. They come from different fields and are rarely put side by side, so I do that here.

The first is about tiny programs. In 1962 Tibor Radó defined the busy beaver game: of all Turing machines (a bare-bones model of a computer) with n states that eventually halt, which runs the longest? [2] The answer for n states is written S(n). Radó proved S can't be computed by any program, because it outgrows every computable function. [2] The values known so far are 1, 6, 21 and 107 steps for 1 to 4 states. [2] In 2024 an online team of mostly unpaid contributors, the bbchallenge collaboration, showed S(5) = 47,176,870, with the proof checked by the Coq proof assistant. [1, 7] The 6-state value is already beyond any ordinary number: it is more than 2↑↑↑5, a tower of exponentials. [2, 8]

Chaitin's Omega is the same kind of limit in another form. Take a fixed way of writing programs, pick a program at random by flipping coins, and ask how likely it is to halt. That number is Omega. [3] No algorithm can compute its digits, and knowing the first N digits would settle the halting question for every program up to N bits long. [3]

The simulation reading is mine to state fairly, as supporters would. A short rule set can hide behaviour nobody can shortcut. So a universe with a compact "source code" could still contain facts that its inhabitants cannot compute. The halting limit would also apply to anyone trying to bound or detect a simulator from inside.

The second fact is about physics. An action principle starts from a function called the Lagrangian, adds it up along each possible path between two states, and says the path taken is the one where the total (the action) is stationary. [4, 5] "Stationary" means that nearby paths give almost the same total. Classical mechanics, general relativity and quantum field theory are all written this way. [4] The simulation reading: "pick the path that optimises one quantity" sounds like a solver running, and a rule over whole paths sounds more like a computation than a local push. Variational methods are also how some simulation software is built. [9]

## In plain words

For the busy beaver, picture a game of "who can write the longest-running program, if it must stop". With 1 to 4 rules, people can check every possible program and the winner runs for 107 steps. With 5 rules, it took an online crowd about two years, and a verified proof, to check 181,385,789 of them. [1, 7] With 6 rules, the best known program runs for more steps than 10 to the power of 10 to the power of 10, with the tower ten million levels high, and the later bound is larger still. [8] Adding one rule doesn't add a little difficulty. It changes the kind of problem.

For least action, picture a ball rolling through a hilly field from A to B. You can describe where it goes in two ways. One says "at each instant the slope pushes it a bit". The other says "of all routes from A to B, it takes the one where the energy accounting balances out". Both give the same route. The second is a summary of the first, like giving a road trip as a list of turns or as a map.

The pictures break in different places. The busy beaver picture hides a point: halting is undecidable in general, but individual machines get settled all the time, and S(5) is now known. The limit is about one method that works for every machine, not about any single one. The ball picture suggests the ball "tries" routes in advance. It doesn't. The sum over routes is a feature of how we write the maths, and in the quantum version the routes really are all included, then cancel by interference. [4, 6]

## Evidence for

This is the best case that these two facts say something about a computed world, strongest first. It isn't proof of one.

### Five rules were enough to need a proof by crowd

Five states is a rule set that fits on an index card. Settling it meant enumerating 181,385,789 machines and deciding, for each, whether it halts. [1] The team calls it the first Busy Beaver value to be formally verified, and the first new one in over 40 years. [1] Short rules can already outrun human and machine shortcuts.

### Six rules look like an open maths problem

In July 2024 two contributors found a 6-rule machine, "Antihydra", whose halting question resembles the Collatz conjecture, a famous unsolved problem. [7] Aaronson said it's "conceivable that this is the last busy beaver number that we will ever know". [7] If so, a rule set of six entries already holds a fact that today's mathematics can't settle.

### Omega turns the limit into a statement about knowledge

Knowing the first N digits of Omega would settle the halting problem for all programs up to N bits, which would also settle questions like Goldbach's conjecture. [3] For any fixed formal system there is a point past which no further digit of Omega can be proved. [3] That's a hard limit on what can be known from inside a system, from rules short enough to write down.

### Computers already simulate physics through the action

A variational integrator is simulation software built by approximating the action over short time steps and asking for it to be stationary. [9] So action principles are a working method for running physics on a computer, not only a way of writing equations.

### The action principle covers nearly everything

Action principles are the basis for Feynman's version of quantum mechanics, general relativity and quantum field theory. [4] One compact idea behind so much physics is what you'd expect from a short source code. That's my reading, not a claim in the source.

## Evidence against

### Neither fact is about physics

The busy beaver game uses an idealised machine with an unbounded tape. [2] Nothing in the sources says our universe has a halting structure, or that any measurement reduces to a halting question. Omega is defined from a chosen way of writing programs, and different choices give different values. [3] That's my reading of the definitions, and it's the main reason the link is None.

### The limit is about general methods, not single machines

No algorithm decides halting for every machine. But the 5-state case was settled by deciding each of the 181,385,789 machines, and the 3-state case was settled in 1965. [1, 2] "Unknowable" here means no single method works for all, not that each case is hidden.

### It would hold with or without a simulator

If physics is computable at all, the same limits apply to it, simulated or not. My reasoning: a limit that holds on both sides of the question can't separate them. It fits "a world run by rules", which includes a plain, unsimulated one.

### The action principle is just another way of writing the same equations

Hamilton's principle "is equivalent to and allows for the derivation of the differential equations of motion". [5] The Newtonian and action-principle forms are equivalent, and either can solve the same problems. [4] So the "optimiser" description adds a convenient form, not an extra fact about nature.

### The "optimising" is not look-ahead

In quantum mechanics every possible path contributes, each with a phase set by its action. [4, 6] The classical path survives because neighbouring paths have similar phases and add up, while the rest cancel. [4] Dirac showed in 1933 that for large actions only paths near the stationary one matter. [6] No path gets picked in advance.

### "Least" is often wrong

The stationary point may be a minimum or a saddle point, but not a maximum. [4] On an elliptical orbit, two paths (one each way round) have equal action, so neither is the minimum. [4]

### Using it to run a simulation is a human choice

Variational integrators are built by people who discretise the action to get a stable, momentum-preserving scheme. [9] That shows the principle is useful to programmers. It doesn't show nature uses it that way.

## Existing studies

The entries below are results, not experiments. Nothing here tests whether the world is simulated.

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Radó [2] | 1962 | Proof that the busy beaver functions outgrow every computable function | Mathematical proof | S(n) and Σ(n) are uncomputable | Standard result |
| Lin and Radó [2] | 1965 | Ran all 3-state machines for up to 21 steps, then argued about the rest | 82,944 machines | S(3) = 21 | Standard result [2] |
| Marxen and Buntrock [2] | 1989 | Search for the best 5-state machine | Not given in the part I read | Found the 47,176,870-step machine, unproved as the winner | Proved in 2024 [1, 2] |
| bbchallenge collaboration [1, 7] | 2024 to 2025 | Enumerate and classify every 5-state machine, proof checked in Coq | 181,385,789 machines | S(5) = 47,176,870 | Formally verified |
| Yedidia and Aaronson [2] | 2016 | Built a Turing machine whose behaviour is unprovable in ZFC under stated assumptions | 7,910 states | First explicit bound on where BB becomes unprovable | Later work cut the size (745 states for the consistency of ZF) [2] |
| Kropitz, then mxdys [8] | 2022, 2025 | Searches for long-running 6-state machines | 6 states | BB(6) above 10↑↑15, then above 2↑↑↑5 [2, 8] | Bound, not a value |
| Chaitin [3] | Year not in the part I read | Defined Omega, the halting probability | Mathematical definition | Not computable; algorithmically random [3] | Standard result |
| Dirac, then Feynman [6] | 1933, later | Showed the classical path comes from the quantum amplitude | Mathematical derivation | Quantum action reproduces classical stationary action | Standard result |

Only the S(5) row is a recent, formally checked result.

## What people get wrong

The popular version on the left, and what the sources I opened say.

| The claim | What the source shows | Source |
|---|---|---|
| "Halting is undecidable, so no program's behaviour can ever be known." | There's no one method for all programs. Individual machines are decided all the time, and S(5) was settled by deciding every 5-state machine. | bbchallenge [1]; Wikipedia [2] |
| "BB(5) was found in 2025." | The 5-state winner was found in 1989 and proved in July 2024. The paper went on arXiv in September 2025 and was revised in March 2026. | Wikipedia [2]; Quanta [7]; arXiv [1] |
| "Omega is random, so the universe is random." | Omega is a specific number built from a halting probability and depends on how programs are written. It says nothing about physics. | Wikipedia [3] |
| "Nature takes the path of least action." | It takes a path where the action is stationary, which can be a saddle point. A planet's elliptical orbit has no single minimum. | Wikipedia [4] |
| "Nature tries every path and picks the best one." | In the classical theory nothing is tried. In the quantum theory all paths are added, and the classical one survives because the others cancel. | Wikipedia [4, 6] |
| "Least action shows nature has a purpose." | Action and force forms are equivalent, and the action form gives the same equations. | Wikipedia [4, 5] |
| "A simulation would need these limits, so they show we're in one." | I found no source that makes this claim. Both results hold whatever runs the rules. | [1, 5] |

## People and story

Tibor Radó introduced the busy beaver game in 1962, in a paper titled "On Non-Computable Functions". [2] Alan Turing had conceived the machines in 1936 as a way to model computation. [7] Over 40 years ago, more than 100 competitors met in Dortmund to find the fifth busy beaver and fell short. [7] Heiner Marxen and Jürgen Buntrock found the machine that turned out to be the winner in 1989, but nobody could prove it. [2]

The sequel was a graduate student's website. Tristan Stérin launched the Busy Beaver Challenge about two years before July 2024, and the community grew to more than 20 contributors, most without traditional academic credentials. [7] One of them, Shawn Ligocki, said of his own predictions: "It's kind of like the halting problem. You just never can quite tell what's going to happen." [7] The contributors known as mxdys and Racheline then found Antihydra, the 6-state machine that looks like the Collatz conjecture. [7] Later, mxdys pushed the BB(6) bound to a tower of exponentials, with a proof in Coq. [8]

Scott Aaronson, a quantum computing researcher, is the voice that keeps turning up: Quanta quotes him on the last busy beaver, his 2025 blog post tracks BB(6), and with Yedidia he built the 7,910-state machine in 2016. [2, 7, 8] Quanta notes that Aaronson sits on its advisory board. [7]

For Omega the name is Gregory Chaitin, whose construction gives the halting probability its name. [3]

On the physics side, Dirac pointed out in 1933 that quantum evolution goes over to the stationary-action rule in the classical limit, and Feynman then turned that hint into a full rule: add up e to the power of iS/ħ over all paths. [6] Feynman had also written electrodynamics as an action principle in his early work, and said so in his Nobel lecture. [10] I haven't read the primary papers by Dirac, Feynman or Chaitin.

## Existing media

I haven't watched or listened to any video or podcast on these topics, and the two pieces below are articles I read in part. They are not evidence.

The Quanta Magazine feature by Ben Brubaker (July 2024) is the best plain-English account of the S(5) result and the people behind it. [7] Scott Aaronson's June 2025 blog post covers the BB(6) bounds, with a lot of tetration and some jokes. [8]

Overdone, in my view: "BB(6) is bigger than the atoms in the universe" as a punchline. It's true, but it hides the point, which is that a handful of rules is already past what anyone can verify. For least action, the common move is a one-line "nature takes the easiest path" that the physics sources say is wrong. [4] What I couldn't find is a piece that sets the two facts side by side and asks what each does and doesn't say about a computed world. I haven't searched video sites.

## What would prove it wrong

### Already tried

- Decide every 5-state machine. All 181,385,789 were classified and the answer was checked in Coq. [1]
- Check whether the action form adds anything to mechanics. It gives the same equations. [4, 5]
- Check how the quantum version works. Paths are summed and the classical one survives by interference. [4, 6]

### Not yet run

- Name a physical measurement that can be reduced to a halting question and then do it. Nobody in my sources has. [My suggestion; the idea comes from the OPN-3 entry in `topics/`.]
- Settle the 6-state machines, starting with Antihydra. If a proof appears, it would have to break the Collatz-style barrier Quanta describes. [7] That would sharpen what "short rules hide unknowable facts" means, but it still wouldn't be a test for a simulation.
- Find a version of "least action as a solver" that predicts something ordinary mechanics doesn't. I found none, and the equivalence in [5] suggests there can't be one in classical physics. [My reasoning.]
- Look for a measured limit that depends on how physics would be computed, for example a precision or step size. That belongs to the sibling pages below, not this one.

## Rabbit holes

- If the universe runs on short rules, which facts about it would be undecidable, and which would be settled? See [AGN-5](agn-5-undecidable-physics.md) for work on physics and uncomputability, and [AGN-4](agn-4-godel-proof.md) for the 2025 argument that Gödel-style limits rule out a simulation.
- [PHY-10](phy-10-digital-physics.md) covers the "world as information" tradition, where rules and computation are the base layer. The two facts here are the maths that tradition has to live with.
- 745 states is the size of a machine whose halting is equivalent to the consistency of ZF set theory. [2] That's the same shape as Gödel's incompleteness result, in machine form. The machine for the Riemann hypothesis is smaller, at 120 states. [2]
- Omega depends on the chosen programming language, so it isn't one number but a family. [3] I don't know whether anyone has asked which family member, if any, a physical process could realise.
- There's a "Super Omega" that can't be approached even by a program that never halts. [3] I haven't looked into what it means.
- The OPN-7 entry in `topics/` says compute-saving designs often use variational methods. I only found support for the narrow claim that variational integrators exist. [9]
- Feynman's electrodynamics without fields, written as an action over the paths of charges, is a case where the action form changed the physics people could imagine. [10] I read only the part of the lecture that mentions it.

## Content kit

### 60-second script

Take a program with five rules. It stops after exactly 47,176,870 steps. It took an online crowd about two years and 181 million checks to prove that's the longest. [1, 7]

Add a sixth rule and the answer is more than ten to the power of ten to the power of ten, with the tower ten million high. [8] Nobody knows the number.

That's a proved limit. No program can compute these values. [2] A short rule set can hide facts nobody can shortcut.

Now physics. Nature takes the path where one quantity, the action, stops changing. [4] It sounds like a solver searching. It isn't: it's the same equations written another way. [5]

So do these point to a simulation? No. They'd hold in a plain universe too. They're about rules, not about who runs them.

### Slide outline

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

### Short quotes

Each is matched against its source by the page checker.

> "grew faster than any computable function" [2]

> "the first Busy Beaver value ever to be formally verified" [1]

> "conceivable that this is the last busy beaver number that we will ever know" [7]

> "there is no algorithm to compute its digits" [3]

> "equivalent to and allows for the derivation of the differential equations of motion" [5]

> "Newtonian and action-principle forms are equivalent" [4]

> "may be a minimum or a saddle point" [4]

### Visual ideas

- The busy beaver chart at the top. Drawn for this project, so it's free to use.
- A 3-state machine running, step by step, for 21 steps. Needs drawing; the rules are in [2].
- A ball with many dashed paths and one solid one, fading as they cancel. Needs drawing; uses [4, 6].
- A "ladder" of machine sizes: 5 states settled, 6 open, 745 for ZF consistency. Needs drawing; uses [2, 7].
- Wikipedia's machine diagrams and journal figures belong to their authors. Check licences before reuse.

## Sources and gaps

What I couldn't open or settle:

- I read the bbchallenge paper as an abstract only. Its method and the 181,385,789 count come from that abstract. I haven't read the proof.
- The Wikipedia busy beaver, Chaitin and action-principle pages were read in part, and they are secondary. I didn't open Radó's 1962 paper, Chaitin's papers, Dirac's 1933 paper or Feynman's 1948 paper.
- The Feynman Lectures chapter on least action (feynmanlectures.caltech.edu) returned a 403, so I didn't use it. The Nobel lecture was read in part.
- The Aaronson post was read in part, and I read none of its 165 comments beyond the first few. His BB(6) bounds are as he reports them.
- Date of the S(5) result: Quanta says the team declared victory on 2 July 2024, and the arXiv paper was submitted in September 2025. I treat 2024 as the result and 2025 as the paper.
- I found no source linking either fact to the simulation question. The simulation reading is mine.
- I opened no film, video or podcast.
