---
id: opn-5
title: Could a universe be cheap enough to simulate?
covers: [opn-5, agn-1]
updated: 2026-12-21
phenomenon: {rating: Established, reason: "AI models trained only on sequences or video do build internal world models and run as interactive worlds for a minute or two, and they fail in measured ways. The cost estimate for a full-detail universe is solid physics, but whether that is the right thing to price is disputed."}
link: {rating: Weak, reason: "Learned, render-on-demand worlds take the sting out of the 'too expensive' objection, but they show only that a cheap fake can exist, not that ours is one. Nothing here is more likely in a simulation than outside one."}
art: {file: opn-5.svg, alt: "A wide field of faint hollow violet dots filling the whole picture, with a yellow dot on the left. A yellow cone runs from it to a yellow-outlined rectangle on the right where the dots are solid", caption: "Full detail everywhere (hollow dots) against detail only inside what an observer looks at (solid dots, yellow frame). Drawn to show the idea, not to scale."}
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
  19: {title: "Physical Laws without Physics Loss? Probing Learned Dynamics in Video World Models through Forced Response", who: arXiv authors, year: 2026, url: "https://arxiv.org/abs/2611.25626", read: abstract}
  20: {title: "From States to Dynamics: Detecting Rule Violations in OthelloGPT", who: "David Cao, Sai Hindupur and Demba Ba", year: 2026, url: "https://arxiv.org/abs/2611.29715", read: abstract}
  21: {title: "Understanding the Emergence of Seemingly Useless Features in Next-Token Predictors", who: "Mark Rofin, Jalal Naghiyev and Michael Hahn", year: 2026, url: "https://arxiv.org/abs/2603.14087", read: abstract}
  22: {title: "PersistentMem: Continual 3D Memory for Long-Horizon Video World Models", who: "Jiaxing Yu and others", year: 2026, url: "https://arxiv.org/abs/2612.16990", read: abstract}
  23: {title: "COMET: Compositional Memory for Temporally Consistent World Models", who: "Jing Gao and others", year: 2026, url: "https://arxiv.org/abs/2612.28018", read: abstract}
---
## Hook

Not if every atom has to be computed. An astrophysicist's 2025 estimate says even a low-resolution Earth is out of reach for a universe like ours. [1] But AI now builds small worlds that compute only what a viewer sees, and those need far less than that. [12, 14] They also drift after a minute or two and break physics in ways a careful look catches. [13, 15] Whether a universe could be cheap enough depends on how much of the cheat has to hold up.

## Verdict

The AI part is solid. A small model trained on Othello moves alone built an internal board it could be steered through. [9] Genie 3 let people walk through generated worlds at 24 frames per second, consistent for a few minutes. [12] Genie 4, reported in October 2026, doubles that to about two minutes. [13] The same work shows the limits: drifting detail, wrong physics, and maps that look right until you take a detour. [13, 15, 16]

The cost part is split. Vazza's arithmetic is standard physics and nobody in these sources disputes it for a full-detail run on hardware obeying our laws. [1, 3] What's disputed is whether that's the thing anyone needs to simulate. Bostrom says it isn't. [5, 6]

So the simulation link is Weak. Learned worlds show that a cheap, observer-only fake exists in principle, which removes one of the strongest "no way" arguments. They give no sign that ours is one, and none of the fakes so far would survive a physicist's scrutiny for long. [My reasoning.]

## The theory

Bostrom's 2003 argument never needed a universe run in full detail. It says "simulating the entire universe down to the quantum level is obviously infeasible" and that only enough is needed for the simulated people not to "notice any irregularities". [6] His own FAQ, updated in 2025, adds that details "could be filled in only when somebody is looking at them or performing relevant experiments", like a game engine that draws only what the player sees. [5]

Learned world models make that picture concrete. Train a network on recordings of a world and it can generate the next frame from the last few frames and the player's input. It doesn't store a planet. It produces what the camera would show. [12, 14] Stated fairly, the case is: if humans can already build short, playable fakes that most people can't tell from the real thing for a few seconds, a civilisation with vastly more compute might build one that lasts, and then the energy bill Vazza computes belongs to a different, much bigger project. [14]

## In plain words

Think of a film set. A street built for the camera is a front with scaffolding behind it. It costs a fraction of a real street, and from the camera's angle it's indistinguishable.

The picture holds for the main point: you pay for what's filmed. It breaks in three places. A set is built by people who know what a real street looks like, and a learned model needs recordings of one. Film crews also shoot from a few angles, while a world's inhabitants walk behind the set, take it apart and measure the bricks. And the film is cut together, so mistakes get fixed after the fact. A live world can't be re-cut. [My reasoning.]

## Evidence for

This panel holds the best case that an observer-only, learned world could be cheap enough.

### Vazza's own paper leaves the door open

Vazza says "only universes with very different physical properties can produce some version of this Universe as a simulation", and the abstract's final claim is limited to a universe "sharing the same properties". [1] His own footnote concedes that a skilled simulator could add "fake data to constantly keep astrophysicists and cosmologists busy" for modest extra cost. [1] He adds that a version simulating only one person's brain "does not pose obvious constraints on computing". [1]

### Bostrom said so first, and still says so

The 2003 paper puts the budget on what observers can check. Distant objects get "highly compressed representations", and the inside of the Earth "can be safely omitted". [6] The 2025 FAQ answers Vazza directly: "Critiques based on the assumption that a simulation would have to be fully comprehensive (e.g. Vazza (2025)) thus miss the point." [5] The Frontiers commentary on Vazza's paper makes the same case and says it addresses "the conceptual scope of what resource-based refutations target", not the numbers. [3]

### AI models do pick up a model of the world from a stream of events

Li and colleagues trained a GPT-style network only on Othello moves. It was never told the rules, and it still predicted legal moves with an error rate of 0.01% when trained on synthetic games. [9] The authors found an "emergent nonlinear internal representation of the board state" and showed that editing it changed what the network played next. [9] A follow-up found the board is stored linearly once it is written as "mine" versus "the opponent's" rather than black versus white, which allowed control by simple vector arithmetic. [10] A 2026 preprint asks why such features appear at all, since they look redundant for predicting the next token, and uses the Othello model as one of its test cases. [21]

DreamerV3 learns a model of its environment and "improves its behavior by imagining future scenarios". It collected diamonds in Minecraft from scratch with no human data. [11] The model sits inside the agent in that case. It isn't a world anyone walks through, but it is a learned model carrying real planning work.

### Learned worlds are playable and cheap per frame

GameNGen, a diffusion model trained on DOOM, runs at 20 frames per second on one TPU, and human raters were "only slightly better than random chance" at telling short clips from the real game. [14] Genie 3 generates navigable worlds from a text prompt at 24 frames per second, with consistency "for a few minutes at a resolution of 720p". [12] Genie 4 adds audio and mid-run edits to weather and camera. [13]

### What the numbers look like when only observers are served (my arithmetic)

Vazza's cheapest case, a low-resolution Earth, holds 1.65 × 10^51 bits and needs about 10^31 operations on every bit to cover one second. [1] That's roughly 1.65 × 10^82 bit-operations for one simulated second (my multiplication of his two figures).

A viewer's display at Genie 3's settings is 1280 × 720 pixels at 24 frames per second. Assuming 24 bits per pixel uncompressed, that's about 5.3 × 10^8 bits per second. [12; my arithmetic and assumption] For eight billion viewers at once (my round figure) that's about 4 × 10^18 bits per second. The gap is about 10^63.

That comparison is a floor on what has to be produced, not a compute cost. I found no published compute figure for Genie 3 in the post I read, and the real cost of a world consistent among billions of viewers is the unknown. [12; My reasoning.] Still, 63 orders of magnitude is a large margin for the argument to spend.

## Evidence against

This panel holds the best case that a learned, observer-only world doesn't make the cost objection go away.

### The AI worlds drift and break physics

Genie 3's own post warns that "inaccuracies tend to accumulate over time" and lists a few minutes of interaction as a limit. [12] Genie 4's team says "details and objects can drift the longer a simulation runs". [13] A 2026 benchmark of 44 models found a recurring tension between how good frames look and how consistent the world is. Among 19 models tested at 30 and 60 seconds, action accuracy fell for 18 and the ability to recover a scene for 17. [17] Two December 2026 preprints propose memory mechanisms for exactly this problem, and one says earlier fixes lose effect as generation extends. [22, 23]

On physics, a 2026 benchmark opens with "a falling ball can look convincing even when it accelerates at the wrong rate". [18] A 2024 test trained video models on simple object motion governed by known laws. It found perfect results inside the training distribution but failure outside it, with models "mimicking the closest training example". [15] A more favourable 2026 study found a video model could reproduce a nonlinear swing it had barely seen, but noted the learned dynamics can fail when state estimation goes wrong. [19]

### A model that looks right can hold a wrong world

Vafa and colleagues trained models on New York taxi routes. The models made valid turns almost every time, but the street map recovered from inside them showed "impossible physical orientations and flyovers above other streets", and route planning broke when detours were added. [16] Their summary: the world models are "far less coherent than they appear". [16] A real physicist runs the equivalent of a detour for a living.

### The cheat needs a teacher

GameNGen was trained on recordings of an agent playing the real DOOM engine. [14] Genie-style models learn from existing footage. A learned model compresses a richer source that already exists. In a simulated universe the source would be either a full-detail run somewhere, or a real world to copy. Either way, Vazza's full-detail bill still gets paid, once, by someone. [My reasoning.]

### Consistency across observers and time is the real expense

Vazza's own reply to the observer-only idea is short: "a shared and consistent experience of reality requires a consistent simulated model of the world, which quickly escalates". [1] Edge and Brown call that an assertion, not an argument. [3, 4] I agree it isn't proved. It's also the point where the numbers above stop being a floor: every measurement anyone ever makes has to agree with every other, including a collider in Switzerland and a neutrino telescope at the South Pole that are only linked through the physics. Storing enough to keep all of them jointly consistent, forever, may cost far more than any single viewer's stream. [My reasoning.]

### The plain explanation

The AI results show that learned models are good at looking right on the cases they've seen. They say nothing about whether any universe is built that way. Physics may simply be what it looks like.

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Vazza [1] | 2025 | Holographic bound plus the minimum energy to flip a bit | Three cases: universe, Earth, low-resolution Earth | Even the cheapest case needs about 10^31 operations per bit per simulated second | One author. A commentary disputes the scope, not the arithmetic [3] |
| Li and others [9] | 2022 (ICLR 2023) | GPT trained on Othello moves, probes and interventions | 20 million synthetic games | Internal board state, usable to steer output | Extended by Nanda and others [10] |
| Nanda, Lee, Wattenberg [10] | 2023 | Linear probes on the same model | One model | Board stored as mine versus the opponent's | Builds on [9] |
| Hafner and others [11] | 2023 | DreamerV3 on over 150 tasks | One configuration | First to get Minecraft diamonds from scratch | Not checked |
| Valevski and others [14] | 2024 | Diffusion model trained on DOOM | 20 FPS on one TPU | Human raters near chance on short clips | Not checked |
| Kang and others [15] | 2024 | Video models on simulated object motion | Three generalisation settings | Perfect in-distribution, fails out of it | Not checked |
| Vafa and others [16] | 2024 | Sequence models on taxi routes, Othello, logic | Manhattan taxi data | Valid moves, incoherent maps, detours fail | Not checked |
| DeepMind [12, 13] | 2025, 2026 | Interactive world models | Not published in what I read | A few minutes of consistency, then about two | Company reports, not peer reviewed |
| WorldAtlas [17] | 2026 | Benchmark of world generators | 44 models and variants | Consistency drops from 30 to 60 seconds for most | Preprint |

The newest items are preprints I read as abstracts.

## What people get wrong

### "Science has proved we're not in a simulation"

Vazza's title says "nearly impossible", and his abstract limits the claim to a host with the same physics. [1] The conclusion says the question for hosts with different physics is "outside of what is scientifically testable, even in theory". [1]

### "Vazza's paper is wrong"

Nobody in the sources I opened disputes his arithmetic. The commentary says it doesn't assess "the numerical results or physical constraints themselves". [3] The dispute is over which simulation he priced. [3, 5]

### "Genie 3 shows the universe could be a generated world"

Genie 3 holds together for a few minutes, and the maker lists that as a limit. [12] It can't pass a physics lab, which is the test that matters here. [15, 18]

### "Othello-GPT learned the rules, so models understand the world"

The network does hold a board state. [9] The later NYC-map work shows that valid-looking output can sit on top of a wrong internal map. [16] A 2026 paper finds the Othello model follows the game's rules "to a large extent", not completely. [20]

### "A render-on-demand universe would be free"

It saves state and per-step work. It doesn't save the consistency cost or the cost of building the thing to copy. [My reasoning.]

## People and story

Nick Bostrom's 2003 paper priced the simulation as an experience, not a universe. [6] Seth Lloyd's 2001 paper put a ceiling on the real universe at no more than 10^120 operations on 10^90 bits. [7] In 2012 Beane, Davoudi and Savage asked what a grid-based simulation would show and bounded its spacing from the cosmic-ray cut-off. [8]

Kenneth Li's group trained Othello-GPT in 2022, and Neel Nanda's follow-up in 2023 showed the board was linear once recast. [9, 10] The first Genie came from DeepMind, and Genie 3 went to a small group of academics and creators in August 2025. [12] Franco Vazza's paper appeared in April 2025. [1]

In April 2026 Eliott Edge and Chad Ashton Brown published a commentary in the same journal. [3] They paid the publication fees from a public crowdfunding campaign, and a reviewer was Christian Wüthrich. [3] The commentary is short. It makes one point, about scope, and takes no side on the physics. [3] On Substack the same authors went further and called Vazza's refutation the wrong target. [4] My read of the turn: the argument moved from "is it computable?" to "what exactly is being computed?", and AI world models now supply the nearest working example. [My reasoning.]

## Existing media

I opened no books, films or videos for this page. Genie 3 has demo videos on its post, which I didn't watch. [12] I haven't looked for popular coverage of Vazza's paper beyond finding that it exists. The gap I'd expect is a plain-language piece that puts a world model's observer-only budget next to Vazza's numbers, and I didn't find one.

## What would prove it wrong

### Already tried

- Price the full-detail version. Vazza did, and it fails for a same-physics host. [1]
- Look for the grid. Beane and colleagues derived a bound on a cubic lattice spacing from the cosmic-ray cut-off and said a grid could show up as rotational asymmetry in the highest-energy rays. [8]
- Test whether learned models hold true physics. Out-of-distribution failures and wrong detours suggest they don't yet. [15, 16, 18]

### Not yet run

- Look for joint inconsistency between independent measurements of the same quantity that were never compared before, such as lab constants against distant spectra. A cheap lazy world might hold each one alone and slip on a combination. [My suggestion]
- Measure how a learned world's inconsistency grows with the number of independent viewers. Run the same scene for one, ten and a hundred viewers and count the contradictions. [My suggestion]
- Ask for a simple lower bound on the memory a world needs to stay consistent for a stated list of observations. I don't know of a published one. [My suggestion]

## Rabbit holes

- Vazza notes the cosmic web's statistical history may compress to about 10^16 bits, against 10^124 for the holographic count. [1] How far that kind of compression goes for finer scales is the key unknown.
- Lloyd's ceiling counts what the real universe has done in total. Vazza's argument is about the rate a host would need. They are different limits. [1, 7]
- The cost looks different from the other direction. Genie 4 runs a language model alongside the world model to plan and check frames, which hints at hybrids. [13] See [OPN-6](../topics/new-themes.md#opn-6) for the idea that the base layer is itself a network.
- A model that renders only what's seen resembles the game-engine tricks in [OPN-4](../topics/new-themes.md#opn-4), where quantum mechanics is the awkward case.
- See [AGN-2](../topics/case-against.md#agn-2) for Lloyd's capacity, [AGN-13](../topics/case-against.md#agn-13) for the consciousness objection that Bostrom's observer-only budget leans on, and [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md) for models behind agents.

## Content kit

### 60-second script

Could a universe be cheap enough to simulate?

In 2025 an astrophysicist priced it. Even a low-resolution Earth, he found, needs about ten to the thirty-one operations on every bit for each simulated second. [1]

But that assumes you compute everything. The philosopher who started this debate says you don't. [6] You only need what the people inside can check.

AI now does exactly that. A model trained on DOOM replays the game at 20 frames per second, and raters can barely tell short clips from the real thing. [14] Google's Genie 3 builds worlds you can walk through. [12]

Then the catch. They drift after a minute or two. [13] They break physics outside what they've seen. [15] And they were trained on a real world to begin with. [14]

So cheap fakes exist. Whether a fake could survive every physicist in the world, at once, for thirteen billion years, is the part nobody has priced.

### Slide outline

1. Title over a field of dots with one lit frame
2. Vazza's three cases and Table 1 [1]
3. The cost of the cheapest case: 10^31 operations per bit [1]
4. Bostrom's reply: render what is observed [5, 6]
5. Othello-GPT: a board nobody told it about [9]
6. The board is linear [10]
7. Dreamer and imagination [11]
8. GameNGen: DOOM from a diffusion model [14]
9. Genie 3, then Genie 4 [12, 13]
10. Where they fail: drift, physics, detours [13, 15, 16]
11. My 63-orders-of-magnitude comparison, and why it's only a floor [My reasoning]
12. What the cost objection looks like now

### Short quotes

> "Simulating the entire universe down to the quantum level is obviously infeasible, unless radically new physics is discovered." [6]

> "Critiques based on the assumption that a simulation would have to be fully comprehensive (e.g. Vazza (2025)) thus miss the point." [5]

> "Only universes with very different physical properties can produce some version of this Universe as a simulation." [1]

> "retaining consistency for a few minutes at a resolution of 720p" [12]

> "Details and objects can drift the longer a simulation runs" [13]

> "far less coherent than they appear" [16]

> "A falling ball can look convincing even when it accelerates at the wrong rate." [18]

### Visual ideas

- The top picture: hollow dots everywhere, solid dots only in a lit frame. Drawn for this project, so free to use.
- Two bars on a log scale, 10^82 against 10^19, labelled as my arithmetic. Needs drawing.
- A Manhattan map with impossible flyovers beside the real one, from Vafa's figure [16]. Needs drawing; the paper's figures belong to the authors.
- Genie and GameNGen frames belong to the companies and authors. Ask before reusing.

## Sources and gaps

What I couldn't open or settle:

- The Frontiers page for Vazza's paper is a PDF where several words run together, so I read it carefully but copied no quotes from the run-together passages. The table gives 3.0 × 10^59 erg for full-resolution Earth, and the text (equation 13) gives 2.55 × 10^59. I can't tell which the author intended. The conclusion is unaffected. [1]
- I read only the abstract of Vazza's arXiv version. [2]
- A TechSpot report on Project Genie's consistency and DeepMind's own Genie 4 page didn't open (a network error and a 404). The Genie 4 figures come from one TechCrunch article, which quotes the team. I couldn't compare them with DeepMind's own wording. [13]
- I read the Edge and Brown Substack post up to its closing sections and didn't reach the end. [4]
- I read the abstract of the Beane paper and not its body. The bound is as the abstract states it. [8]
- Bostrom's FAQ and 2003 paper I read in the sections on computation, not in full. [5, 6]
- The DreamerV3, Othello and GameNGen papers were read in part, mainly the abstracts, introductions and the sections quoted. [9, 10, 11, 14]
- Every 2026 preprint (items 17 to 23) is an abstract only, and none has been checked against the full paper.
- I found no published compute or energy figure for Genie 3 or Genie 4. The 63 orders of magnitude are my arithmetic on output rate, not on cost.
- I found no source that tests whether a lazy, shared-world simulation stays consistent for a large number of independent observers. That test is my suggestion.
- I didn't check GWM Worlds 2 from Runway or other newer world models, which TechCrunch mentions. [13]
