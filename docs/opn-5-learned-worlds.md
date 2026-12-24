---
id: opn-5
title: Could a universe be cheap enough to simulate?
covers: [opn-5, agn-1]
updated: 2026-12-23
phenomenon: {rating: Established, reason: "AI models trained on game moves or recorded play can build internal maps and imitate games, the best interactive worlds stay consistent for only a few minutes, and they fail in measured ways. The cost estimate for a full-detail universe is peer-reviewed physics, but whether that is the right thing to price is disputed."}
link: {rating: Weak, reason: "Rendering only what people observe would avoid the biggest cost estimates, and AI-built worlds show that short, imperfect fakes can be made without storing a whole world. Neither shows that ours is one, and nothing here is more likely in a simulation than outside one."}
art: {file: opn-5.svg, alt: "A wide field of faint hollow violet dots filling the whole picture, with a yellow dot on the left. A yellow cone runs from it to a yellow-outlined rectangle on the right where the dots are solid", caption: "Full detail everywhere (hollow dots) against detail only inside what an observer looks at (solid dots, yellow frame). A simplified diagram, not to scale."}
sources:
  1: {title: "Astrophysical constraints on the simulation hypothesis for this Universe: why it is (nearly) impossible that we live in a simulation", who: Franco Vazza, year: 2025, url: "https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1561873/pdf", read: full}
  2: {title: "The same paper, arXiv preprint (abstract page)", who: Franco Vazza, year: 2025, url: "https://arxiv.org/abs/2504.08461", read: abstract}
  3: {title: "Commentary: Astrophysical constraints on the simulation hypothesis for this Universe", who: "Eliott Edge and Chad Ashton Brown", year: 2026, url: "https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2026.1808725/full", read: full}
  4: {title: "Physicists Keep Refuting the Wrong Simulation Hypothesis (Substack post)", who: "Eliott Edge and Chad Ashton Brown", year: 2026, url: "https://simulism.substack.com/p/physicists-keep-refuting-the-wrong", read: part}
  5: {title: "The Simulation Argument FAQ", who: Nick Bostrom, year: 2025, url: "https://simulation-argument.com/faq", read: part}
  6: {title: "Are You Living in a Computer Simulation?", who: Nick Bostrom, year: 2003, url: "https://simulation-argument.com/simulation.pdf", read: part}
  7: {title: "Computational capacity of the universe", who: Seth Lloyd, year: 2001, url: "https://arxiv.org/pdf/quant-ph/0110141", read: part}
  8: {title: "Constraints on the Universe as a Numerical Simulation", who: "Silas Beane, Zohreh Davoudi and Martin Savage", year: 2012, url: "https://arxiv.org/pdf/1210.1847", read: abstract}
  9: {title: "Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task", who: "Kenneth Li and others", year: 2022, url: "https://arxiv.org/pdf/2210.13382", read: part}
  10: {title: "Emergent Linear Representations in World Models of Self-Supervised Sequence Models", who: "Neel Nanda, Andrew Lee and Martin Wattenberg", year: 2023, url: "https://arxiv.org/pdf/2309.00941", read: part}
  11: {title: "Mastering Diverse Domains through World Models (DreamerV3)", who: "Danijar Hafner and others", year: 2023, url: "https://arxiv.org/pdf/2301.04104", read: part}
  12: {title: "Genie 3: A new frontier for world models", who: "Jack Parker-Holder and Shlomi Fruchter, Google DeepMind", year: 2025, url: "https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/", read: full}
  13: {title: "Google's Genie 4 world model adds audio, more realistic worlds, and real-time steering (news report)", who: "Rebecca Bellan, TechCrunch", year: 2026, url: "https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/", read: full}
  14: {title: "Diffusion Models Are Real-Time Game Engines (GameNGen)", who: "Dani Valevski and others", year: 2024, url: "https://arxiv.org/pdf/2408.14837", read: part}
  15: {title: "How Far is Video Generation from World Model: A Physical Law Perspective", who: "Bingyi Kang and others", year: 2024, url: "https://arxiv.org/pdf/2411.02385", read: part}
  16: {title: "Evaluating the World Model Implicit in a Generative Model", who: "Keyon Vafa and others", year: 2024, url: "https://arxiv.org/pdf/2406.03689", read: part}
  17: {title: "WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence", who: "Juanxi Tian and others", year: 2026, url: "https://arxiv.org/abs/2612.29238", read: abstract}
  18: {title: "PhysQ2QBench: Trustworthy Evaluation of Physical Consistency in Video Generation from Qualitative to Quantitative", who: "Yakun Cui and others", year: 2026, url: "https://arxiv.org/abs/2611.40807", read: abstract}
  19: {title: "Physical Laws without Physics Loss? Probing Learned Dynamics in Video World Models through Forced Response", who: "Yutao Li, Chen Wang, Wangmeng Zuo and Hui Li", year: 2026, url: "https://arxiv.org/abs/2611.25626", read: abstract}
  20: {title: "From States to Dynamics: Detecting Rule Violations in OthelloGPT", who: "David Cao, Sai Hindupur and Demba Ba", year: 2026, url: "https://arxiv.org/abs/2611.29715", read: abstract}
  21: {title: "Understanding the Emergence of Seemingly Useless Features in Next-Token Predictors", who: "Mark Rofin, Jalal Naghiyev and Michael Hahn", year: 2026, url: "https://arxiv.org/abs/2603.14087", read: abstract}
  22: {title: "PersistentMem: Continual 3D Memory for Long-Horizon Video World Models", who: "Jiaxing Yu and others", year: 2026, url: "https://arxiv.org/abs/2612.16990", read: abstract}
  23: {title: "COMET: Compositional Memory for Temporally Consistent World Models", who: "Jing Gao and others", year: 2026, url: "https://arxiv.org/abs/2612.28018", read: abstract}
---
## Hook

Simulating our universe atom by atom looks impossible, so anyone who thinks we live in a computer simulation has to explain how it could be done cheaply. An astrophysicist's 2025 estimate says that even a coarse copy of Earth is out of reach for a computer in a universe like ours. [1]

There may be a shortcut. A simulation might only need to produce what the people inside it actually see, and AI systems now build small, playable worlds roughly that way, one picture at a time. [12, 14] Those worlds also forget things and get physics wrong. [13, 15] How cheap a universe could be depends on how good the fake has to be.

## What a computer has to pay

A simulation is a program that keeps track of a world and updates it step by step. To do that it needs two things: memory to hold the current state of the world, and work to move that state forward.

Memory is counted in bits, and one bit is a single yes-or-no value. Work is counted in operations, such as flipping a bit from 0 to 1. The numbers involved here get so large that they're written as powers of ten: 10⁵¹ means a 1 followed by 51 zeros.

Neither is free. A computer is a physical object, and physics sets a minimum energy for flipping or erasing a bit, as well as a top speed at which it can be done. [1] So you can ask of any proposed simulation how much memory, energy and time it would need, and compare that with what a universe has to offer.

The finer the detail, the bigger the bill. Halve the size of the smallest thing your program tracks and there are several times more things to store. The time steps usually have to shrink too, so there are more of them to compute.

## The price of computing everything

In April 2025 the astrophysicist Franco Vazza ran that calculation for our own universe in the journal *Frontiers in Physics*. [1, 2] He used a principle from black hole physics, called the [holographic principle](phy-6-holographic-principle.md), which caps how much information a region of space can hold. [1] He then assumed the simulating computer lives in a universe with the same physics as ours, and gave it every advantage, up to using a black hole as the fastest possible processor. [1]

He priced three versions, shown here from the most ambitious to the least.

![Three rows comparing Vazza's cases. The whole visible universe at finest detail needs 3.5 times ten to the 124 bits, and storing it takes far more energy than the universe holds. Earth alone at finest detail needs 9.8 times ten to the 74 bits, and starting it takes a star cluster's mass turned into energy. Earth at coarser detail needs 1.65 times ten to the 51 bits; storage is within reach but one second takes millions of years.](opn-5-prices.svg "Vazza's three cases. Each is smaller or coarser than the one above, and each still fails. A summary of one author's estimates.")

The first case is the whole visible universe, down to the smallest length that known physics can describe. Just holding it in memory would take vastly more energy than the universe contains. [1]

The second case shrinks the job to planet Earth at the same fine detail. Merely setting it up would take the energy you'd get by converting an entire star cluster, hundreds of thousands of Suns, completely into energy. [1] A similar amount would be spent again at every time step. [1]

The third case is the interesting one, because it makes the detail as coarse as Vazza thinks anyone could get away with. The limit comes from neutrinos, ghostly particles that can pass right through the planet and that physicists detect with very high energies. [1] In quantum physics, higher energy goes with finer detail, so a world that produces those neutrinos correctly has to be tracked at about 10⁻²¹ centimeters. [1] That's still trillions of times smaller than an atom.

Storing this coarser Earth turns out to be affordable for an advanced civilization. [1] Running it is the problem. Each simulated second needs about 10³¹ operations on every single bit, and even the black hole computer would take between roughly 14 million and 100 million years to get through it. [1] Splitting the job among many processors doesn't help, because they share the same energy and each one runs more slowly. [1]

Vazza also tried being much more generous, with time steps as long as the shortest interval people had directly measured in a lab. The simulation was still far slower than real time, and it needed power on the scale of the most violent events astronomers see, such as colliding clusters of galaxies. [1]

Couldn't the data be compressed? Vazza's own earlier work found that the large-scale history of the "cosmic web", the pattern that galaxies form, can be summarized in about 10¹⁶ bits. [1] He argues that this trick describes broad patterns only, and that an error-free simulation with detail on every scale couldn't shrink its budget by much. [1]

His verdict is that this universe can't be simulated by one that shares its physics, however advanced the technology becomes. [1, 2] He leaves room for hosts unlike ours. If the simulating universe has different values for basic constants, such as the strength of gravity, his computer trials found combinations that would make the coarse Earth possible. [1] And if it runs on entirely different laws or dimensions, the question seems to him "outside of what is scientifically testable, even in theory". [1]

## Simulating only what someone sees

Vazza's three cases all assume that the world is computed whether or not anyone is looking. The best-known version of the simulation idea never assumed that.

It comes from the philosopher Nick Bostrom, whose 2003 paper argued that [at least one of three surprising things is true](phl-1-bostrom-multiverse.md), one of them being that we're almost certainly in a simulation. [6] Bostrom didn't claim to know which. On cost, the paper was blunt: "Simulating the entire universe down to the quantum level is obviously infeasible, unless radically new physics is discovered." [6]

What Bostrom proposed instead was to simulate human experience. The program only has to make sure the simulated people "don’t notice any irregularities". [6] The fine structure deep inside the Earth can be left out, distant stars and galaxies can be stored in a highly compressed form, and microscopic detail can be filled in when someone is about to look. [6] Here an "observer" means a person inside the simulation. That's different from the meaning in [quantum physics](phy-1-double-slit.md), where any physical record counts.

A film set gives the flavor. A street built for the camera is mostly house fronts, and it costs far less than a real street. The comparison only goes so far, because the people in this set can walk behind the walls, take a brick to a laboratory and measure it.

Bostrom's answer is that detail gets supplied when they do. His FAQ, updated in 2025, compares it to video games that draw only what a player can see, and adds that a very capable simulator could invent details as needed and patch up inconsistencies. [5] One thing would need tracking all the time: computers built by the simulated people, because those deliberately depend on tiny hidden events and their results can be checked. [6]

Filling in on demand has one condition, shown in the three steps below: whatever has been seen must still be there when someone looks again.

![Three steps. First a viewer looks left and the left side is drawn in detail, with a square in it. Then the viewer looks right, the left side is no longer drawn, and a note records that a square is on the left. Finally the viewer looks back and the same square is in the same place.](opn-5-view.svg "Detail is produced where someone looks, and a note of what was seen is kept. A simplified diagram of the idea.")

On this account the main expense is brains. Bostrom guessed that simulating the whole of human mental history would take roughly 10³³ to 10³⁶ operations. [6] That's an estimate for all of history, and it's dozens of orders of magnitude below what Vazza needs for a single second of his coarse Earth. (An order of magnitude is a factor of ten.)

The two men are pricing different things, and Bostrom says so: "Critiques based on the assumption that a simulation would have to be fully comprehensive (e.g. Vazza (2025)) thus miss the point." [5] In April 2026 Eliott Edge and Chad Ashton Brown made the same case in a short commentary in Vazza's journal. [3] They didn't dispute the numbers. Their point was that the strongest conclusions apply to a shared, planet-wide, physics-respecting world, which is more than Bostrom's idea requires. [3] In a blog post they added that the three conclusions "are likely correct". [4]

Vazza had partly seen this coming. He conceded that a simulation of just one person's brain, with everything else a detailed hallucination, "does not pose obvious constraints on computing". [1] He thought that stops working once many people have to share one world. [1]

Whether a world can be produced on demand is partly a practical question, and AI research has started to build small examples.

## Can a machine learn a world just by watching it?

The first example is a board game. In Othello, two players take turns placing discs on a grid, and a move is legal only if it traps some of the opponent's discs, which then flip color.

In 2022 Kenneth Li and colleagues trained a network, a smaller relative of the ones behind chatbots, on nothing but lists of moves. [9] It saw strings of square names and learned to predict the next one. It was never shown a board or told the rules. [9]

![A left-to-right diagram. A list of move names goes into a trained network. Inside, researchers found a map of the board. Out comes the next legal move.](opn-5-othello.svg "The network was given only move lists, yet researchers could read a board out of its internal signals. A simplified diagram.")

Trained on 20 million computer-generated games, it picked an illegal move only 0.01% of the time. [9] Trained on a much smaller set of real tournament games it did worse, at 5.17%. [9]

The more surprising finding was inside. By examining the network's internal signals, the researchers could work out which disc sat on which square. [9] When they altered those signals, as if flipping a disc in the network's head, its next move changed to match the altered board. [9] So it wasn't only reciting familiar sequences. It had built something that stands in for the board, which researchers call a **world model**.

A 2023 follow-up by Neel Nanda, Andrew Lee and Martin Wattenberg found that this board is stored in a very simple form, as "mine" or "yours" instead of black or white, and that simple arithmetic on the signals could steer it. [10] Why a network should build a board at all, when its only task is the next move, is still being studied. [21]

World models can also be put to work. In 2023 a system called DreamerV3 learned a model of its surroundings and practiced inside it, by "imagining future scenarios". [11] It became the first program to collect diamonds in the video game Minecraft starting from nothing, with no examples from human players. [11] Its model served the program itself, though. No person could step into it.

## Worlds you can walk through

The next step is a model whose guesses are the world you see. You show a network a great deal of recorded play, until it can take the last few pictures plus your button press and produce the next picture. Then you feed that picture back in and ask again.

![A loop. The last few frames and the player's button press go into a trained network, which guesses the next frame. That guess becomes part of the next input. Highlights move around the loop step by step.](opn-5-loop.svg "How a learned world runs. There is no stored map of the level, only recent pictures and a network trained to continue them. A simplified diagram.")

In 2024 Dani Valevski and colleagues did this with the classic shooting game DOOM. A computer program played the real game, the sessions were recorded, and a network learned from the recordings. [14] The result, called GameNGen, is playable at 20 pictures per second on a single AI chip. [14]

Ten people were then shown short clips of the real game and the imitation side by side. They picked the real one 58 to 60 percent of the time, where pure guessing would give 50. [14]

It has an odd memory. The network can only look back a little over three seconds, yet much of the game's logic holds up for far longer, partly because things like the ammunition count are visible on screen. [14] Its makers call the short memory an important limitation. [14]

In August 2025 Google DeepMind announced Genie 3, which builds a world from a written description. [12] You can move around in it at 24 pictures per second, and it stays consistent for a few minutes, remembering what it showed up to about a minute earlier. [12] It was released only to a small group of academics and creators. [12]

Its successor, Genie 4, appeared in research preview in October 2026. It adds sound and allows freer changes while you're inside, such as new weather or new characters. [13] A news report says it can keep a scene consistent for up to two minutes, double the limit of Genie 3. [13] That doesn't match neatly with Google's "few minutes" for the older model, so treat both figures as rough.

In none of these does the computer first build a planet. It produces what the screen needs next. That is the shortcut Bostrom described, in a very small form.

## Where the learned worlds go wrong

The first problem is drift. Because each picture is built on earlier guesses, small errors pile up. [12] A news report on Genie 4 says its team acknowledges that "details and objects can drift the longer a simulation runs". [13]

A December 2026 study compared many world-generating systems, 44 models and variants in all, and found that good-looking pictures often came with weak control or impossible motion. [17] Of 19 models tested at both 30 and 60 seconds, 18 got worse at doing what the controls asked and 17 got worse at recovering a scene they had shown before. [17] Researchers are trying to give these models better memory, and one group notes that earlier fixes lose their effect as the run gets longer. [22, 23]

The second problem is physics. In 2024 Bingyi Kang and colleagues trained video models on simple moving shapes that obey known laws of motion. [15] On situations like the training videos, the predictions were essentially perfect. On situations outside that range, they failed. [15]

The models appeared to copy the closest example they had seen, and weren't applying a rule. [15] In one case, a model trained on blue balls and red squares was shown a moving blue ball, and the ball turned into a blue square. [15]

The errors can be hard to spot by eye. As the authors of a 2026 physics test put it, "a falling ball can look convincing even when it accelerates at the wrong rate". [18]

The evidence isn't all one way. Another 2026 study found that a video model could reproduce the motion of a shaken, swinging object, including a subtle effect that barely appeared in its training data. [19] The same authors warn that the learned physics can fail to show up when the model misjudges the object's current state. [19]

The third problem is subtler: a model can behave correctly and still have the wrong world inside. In 2024 Keyon Vafa and colleagues trained networks on turn-by-turn records of New York taxi rides. [16] Almost every turn the networks suggested was a real, allowed turn. [16]

The researchers then reconstructed the street map each network was implicitly using. It bore little resemblance to Manhattan, with streets pointing in impossible directions and flyovers that don't exist. [16] When detours forced the networks off familiar routes, their route planning broke down. [16] The authors concluded that such world models are "far less coherent than they appear". [16]

The Othello network gets a similar caution. A 2026 study found that it follows the game's rules "to a large extent", which is less than completely. [20]

## What a cheap fake still has to pay for

Today's flaws might shrink with better technology. Two costs are harder to wave away, and the first appears as soon as there's more than one viewer.

Suppose you and a friend look at the same door at different times. If each view is invented fresh, one of you may see it open and the other closed with nobody having touched it. To avoid that, the simulator has to record the door's state and use the record for both of you.

![Two panels. On the left, pictures made separately show viewer A an open door and viewer B a closed one. On the right, both read one saved record and both see the door open.](opn-5-shared.svg "Two viewers of one world have to agree, which means something has to be saved. A simplified diagram.")

Vazza's objection is that "a shared and consistent experience of reality requires a consistent simulated model of the world", which quickly grows toward a detailed model of the whole planet once physics experiments are involved. [1] Edge and Brown reply that this isn't an argument, only an assertion. [4] As they see it, the world only has to hang together where and when somebody checks it. [4]

Vazza hasn't proved the growth, and Edge and Brown haven't shown how small the record could stay. Every measurement anyone makes has to agree with every related one, including measurements made years apart by people who've never met. How much memory that takes hasn't been calculated in any of this work.

The AI systems don't settle it. Google lists realistic interaction between several independent characters in a shared world as an unsolved research problem for Genie 3. [12] Its memory reaching back about a minute is a long way from a record that has to last for centuries. [12]

The second cost is the source. A learned world has to learn from something. GameNGen learned DOOM from the real DOOM, a program that people had already written. [14] A simulator using this method would need its own source, either a world to copy or rules that generate one. The AI results don't say where that would come from, or what it would cost.

## Could any of this be tested?

For the full-detail version, Vazza's calculation is itself the test, and that version fails for a host with our physics. [1]

Another test looks for a grid. Some simulations carve space into a lattice of points, like pixels in three dimensions. In 2012 Silas Beane, Zohreh Davoudi and Martin Savage worked out that such a grid could leave a mark on cosmic rays, fast particles from space. [8] The most energetic ones would favor some directions over others, and their energies already limit how coarse any such grid can be. [8] It tests one particular design, and finding no grid wouldn't rule out other designs.

An on-demand simulation is much harder to catch. Bostrom pointed out that a simulator who noticed someone spotting a flaw could edit that person's brain, or rewind a few seconds and run the scene again. [6] A simulator with that power can survive any test, and an idea that fits every possible result gets no support from any of them.

A version without that escape hatch could in principle be probed. The three ideas below are reasoning from what's above, and none of the work cited here has run them.

- Compare precise measurements that have never been checked against each other. A world filled in piece by piece might get each right alone and slip on the combination.
- Run one AI-built world for one, ten and a hundred viewers and count the contradictions. That would show how the cost of agreement grows, at least for this kind of machine.
- Work out the smallest memory that could keep a stated list of observations consistent.

Other proposals are covered in [whether we could test the idea at all](phy-12-tests.md).

## The studies side by side

| Year | Who | What they did | What they found | Checked by others? |
|---|---|---|---|---|
| 2001 | Seth Lloyd [7] | Estimated all the computing our universe could have done | At most 10¹²⁰ operations on 10⁹⁰ bits stored in matter | Theoretical estimate |
| 2012 | Beane, Davoudi, Savage [8] | Asked what a grid-based simulation would show | A grid could skew the directions of top-energy cosmic rays | Theoretical proposal |
| 2022 | Li and others [9] | Trained a network on Othello moves | It built an internal board | Original experiment |
| 2023 | Nanda, Lee, Wattenberg [10] | Re-examined the Othello network | The board is stored in a simple form | Follow-up, not a repeat |
| 2023 | Hafner and others [11] | Built DreamerV3, which practices inside its own model | Collected Minecraft diamonds from nothing | No repeat cited |
| 2024 | Valevski and others [14] | Recreated DOOM with a network | Short clips were hard to tell from the game | No repeat cited |
| 2024 | Kang and others [15] | Tested video models on laws of motion | Failed outside familiar situations | No repeat cited |
| 2024 | Vafa and others [16] | Tested models trained on taxi routes | Valid turns, badly wrong map | No repeat cited |
| 2025 | Vazza [1] | Priced three simulations | All three out of reach for a same-physics host | Scope disputed, numbers not [3] |
| 2025 | Google DeepMind [12] | Announced Genie 3 | Consistent for a few minutes | Company announcement |
| 2026 | Google DeepMind, as reported [13] | Announced Genie 4 | Consistent for up to two minutes | News report of company claims |
| 2026 | Yutao Li and others [19] | Tested learned motion of shaken objects | Good results, including a rarely seen effect | Recent, no repeat cited |
| 2026 | Tian and others (WorldAtlas) [17] | Compared many world generators | Most tested got less reliable from 30 to 60 seconds | Recent, no repeat cited |

## How cheap could a universe be?

For a world that is computed whether or not anyone is looking, one careful estimate gives a clear answer: a computer obeying our physics couldn't run even a coarse Earth at a useful speed. [1] That conclusion says nothing about a host with different laws.

For a world produced only as people observe it, nobody knows. Bostrom's estimate suggests that it could be enormously cheaper, but it rests on guesses about brains and assumes the filling-in can be done without anyone noticing. [6]

AI world models show that part of the trick works on a small scale. A network can learn a stand-in for a world from recordings and produce it one view at a time. So "a simulation would have to compute every atom" isn't a safe objection.

What they haven't shown is the hard part. Current learned worlds drift, stumble on unfamiliar physics and can hide badly wrong maps behind good behavior. None of the work here has made one that stays consistent for many independent observers over long periods.

The link to the simulation hypothesis is weak. A cheaper way to fake a world makes the idea harder to dismiss on cost, but it isn't evidence that anyone has done it. Nothing in these results would look different if our world were simply what it appears to be.

## Sources

Most papers were read only in part, and the 2026 research papers, items 17 to 23, only as summaries. The Genie 4 details come from a single news report.
