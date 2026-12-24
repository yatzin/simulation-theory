---
id: who-2
title: We already build simulated worlds to train AI. Does that make "we're someone's training run" more likely?
covers: [who-2, who-1]
updated: 2026-12-22
phenomenon: {rating: Established, reason: "Labs and robotics groups do train agents inside simulated worlds, and the industry that sells those worlds is large and growing. What isn't established is that any of those worlds holds minds like ours."}
link: {rating: Weak, reason: "Our own habit shows a motive for building such worlds exists, and one paper lists it. It doesn't show anyone built ours: training worlds are mostly small, single-purpose and short-lived, which is the wrong kind to outnumber us."}
art: {file: who-2.svg, alt: "A small violet square on the left holding a tiny yellow dot, with a yellow arrow to a larger empty square on the right and a dashed outline around that one", caption: "A training world built inside our world (left, small) and the question of whether ours sits inside another (right, dashed). Drawn to show the idea, not to scale."}
sources:
  1: {title: "Are You Living in a Computer Simulation?", who: Nick Bostrom, year: 2003, url: "https://simulation-argument.com/simulation.pdf", read: part}
  2: {title: "The Simulation Argument FAQ", who: Nick Bostrom, year: 2025, url: "https://simulation-argument.com/faq", read: part}
  3: {title: "REALITY+ (book excerpt)", who: David J. Chalmers, year: 2022, url: "https://consc.net/reality+/excerpt.pdf", read: part}
  4: {title: "Let's Hope We're Not Living in a Simulation", who: Eric Schwitzgebel, year: 2023, url: "https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Simulation-230309.htm", read: part}
  5: {title: "How To Live In A Simulation", who: Robin Hanson, year: 2001, url: "https://mason.gmu.edu/~rhanson/Lifeinsim.html", read: part}
  6: {title: "Simulation Typology and Termination Risks", who: "Alexey Turchin, Michael Batin, David Denkenberger and Roman Yampolskiy", year: 2019, url: "https://arxiv.org/pdf/1905.05792", read: part}
  7: {title: "Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World", who: "Josh Tobin and others", year: 2017, url: "https://arxiv.org/pdf/1703.06907", read: part}
  8: {title: "Solving Rubik's Cube with a Robot Hand", who: OpenAI, year: 2019, url: "https://arxiv.org/pdf/1910.07113", read: part}
  9: {title: "Isaac Gym: High Performance GPU-Based Physics Simulation For Robot Learning", who: "Viktor Makoviychuk and others", year: 2021, url: "https://arxiv.org/abs/2108.10470", read: abstract}
  10: {title: "ORBIT: A Unified Simulation Framework for Interactive Robot Learning Environments", who: "Mayank Mittal and others", year: 2023, url: "https://arxiv.org/pdf/2301.04195", read: part}
  11: {title: "MuJoCo Playground", who: "Kevin Zakka and others", year: 2025, url: "https://arxiv.org/abs/2502.08844", read: abstract}
  12: {title: "Voyager: An Open-Ended Embodied Agent with Large Language Models", who: "Guanzhi Wang and others", year: 2023, url: "https://arxiv.org/abs/2305.16291", read: abstract}
  13: {title: "Generative Agents: Interactive Simulacra of Human Behavior", who: "Joon Sung Park and others", year: 2023, url: "https://arxiv.org/abs/2304.03442", read: abstract}
  14: {title: "Scaling Instructable Agents Across Many Simulated Worlds (SIMA)", who: "SIMA Team, Google DeepMind", year: 2024, url: "https://arxiv.org/pdf/2404.10179", read: part}
  15: {title: "SIMA 2: A Gemini-Powered AI Agent for 3D Virtual Worlds", who: Google DeepMind, year: 2025, url: "https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/", read: part}
  16: {title: "SIMA 2: A Generalist Embodied Agent for Virtual Worlds (arXiv abstract page)", who: SIMA team, year: 2025, url: "https://arxiv.org/abs/2512.04797", read: abstract}
  17: {title: "Genie 3: A new frontier for world models", who: Google DeepMind, year: 2025, url: "https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/", read: full}
  18: {title: "An FAQ on reinforcement learning environments", who: Jean-Stanislas Denain and Chris Barber, Epoch AI, year: 2026, url: "https://epoch.ai/gradient-updates/state-of-rl-envs", read: full}
  19: {title: "Silicon Valley bets big on 'environments' to train AI agents", who: TechCrunch, year: 2025, url: "https://techcrunch.com/2025/09/21/silicon-valley-bets-big-on-environments-to-train-ai-agents/", read: full}
  20: {title: "You can, in fact, bamboozle an unaligned AI into sparing your life", who: David Matolcsi (LessWrong post), year: 2024, url: "https://www.lesswrong.com/posts/ZLAnH5epD8TmotZHj/you-can-in-fact-bamboozle-an-unaligned-ai-into-sparing-your", read: part}
  21: {title: "A way to make solving alignment 10.000 times easier. The shorter case for a massive open source simbox project", who: AlexFromSafeTransition (LessWrong post), year: 2023, url: "https://www.lesswrong.com/posts/EKN8Zv4hZY3hMywKz/a-way-to-make-solving-alignment-10-000-times-easier-the", read: part}
---
## Hook

A little, and mostly through one door. Labs now pay real money for simulated worlds to train AI agents, so the motive to build a world for minds to learn in is real. [18, 19] But that motive covers small, narrow, throwaway worlds. The argument that makes simulation likely needs worlds full of minds like ours, run in huge numbers. [1] Training worlds so far don't look like that, so the link is weak. [My reasoning.]

## Verdict

The phenomenon is solid. Robot hands learned to solve a Rubik's cube in simulation alone. [8] DeepMind's SIMA agent has learned hundreds of skills across video games and has been dropped into worlds that another model generated on the spot. [14, 15, 17] An Epoch AI survey of 18 people in the field found that reinforcement learning (RL) environments, meaning the tasks and simulated apps a model practises on, have "become central to how frontier AI labs train their models". [18]

The simulation link is Weak. Turchin and co-authors list "data generation" for training an AI among the reasons a future mind might run a simulation, and "singularity simulations" among the likely types. [6] That's a real argument for a motive. Against it, the same paper expects the number of data-generating simulations to be small, and nothing we build today holds a population of minds anything like ours. [6, 17, 18] Building training worlds is evidence that the motive exists. It isn't evidence about ours. [My reasoning.]

## The theory

Bostrom's 2003 argument is about ancestor simulations: detailed runs of the past by descendants who got there. It says at least one of three things is true, and one of them is that we're almost certainly in such a simulation. [1] It doesn't say why descendants would bother. It names the motive question and leaves it open: perhaps they lose interest, perhaps the scientific value is "negligible". [1]

The training-run version fills that gap with a motive taken from our own present. We build simulated worlds to teach agents. A civilisation further along might build a world to teach, test or filter minds, including digital ones, and might put humans inside. [My reading of the argument.] Its supporters have a few ways to make the case. Turchin and co-authors list AI-related motives: simulating the origin of the first artificial general intelligence (AGI), testing new AI versions for safety, and generating training data. [6] Alignment researchers on LessWrong use the same picture from the other side: one proposes testing AI in a sealed "simbox" with no mention of computers, so the AI can't suspect it's being watched. [21] Another argues that a misaligned AI should give real weight to being in a simulation run by something that wants to see how it behaves. [20] Chalmers' list of simulation purposes includes research and predicting the future. [3]

Stated fairly: the best-known reason to build a detailed world is to find out how minds behave in it, and the minds we're building now are the first to be trained in this way at scale.

## In plain words

Think of a flight simulator. Pilots practise there before they fly a real plane, and a simulator has cheap crashes, controllable weather and a score at the end.

The picture holds for the motive: you build a fake world when real practice is too slow, too costly or too risky. It breaks in three places. Nobody in a flight simulator forgets it's one, and the simulated airport has no residents. A simulator is also small. It models what the trainee needs and nothing else. And a simulator has an instructor who watches the score. We see no score. [My reasoning.]

## Evidence for

This panel holds the best case that our habit of building training worlds raises the odds of being in one.

### The motive is real and it's being paid for

Epoch AI's January 2026 interviews found RL environments are now "a key bottleneck for scaling capabilities" and "a growing market". [18] Contracts run to six or seven figures a quarter, website replicas cost around $20,000 each, and tasks cost roughly $200 to $2,000 each. [18] TechCrunch reported in September 2025 that leaders at Anthropic had discussed spending more than $1 billion on RL environments over the following year, a figure The Information first reported and Epoch repeats as a discussion, not confirmed spending. [18, 19] A civilisation that spends this much on small worlds has shown it will build bigger ones when it can. [My reasoning.]

### Agents trained only in a simulation work in the real world

Tobin and colleagues trained an object detector on simulated images with random textures and used it to control a real robot, which they called the first transfer of its kind from simulated RGB images alone. [7] OpenAI's robot hand solved a Rubik's cube after training only in simulation, using about 13 thousand years of cumulative simulated experience. [8] Isaac Gym reports training "2-3 orders of magnitude" faster than CPU-based simulators, ORBIT, built on NVIDIA's Isaac Sim, trains robot policies "in a matter of minutes", and MuJoCo Playground reports zero-shot transfer to quadrupeds, humanoids and robot arms. [9, 10, 11] Simulated practice works, which is why anyone pays for it.

### The worlds are built for agents that behave like people

Voyager, a GPT-4 agent in Minecraft, collected 3.3 times more unique items than the previous best and unlocked key milestones up to 15.3 times faster. [12] SIMA learned over 600 language-following skills across commercial video games, and its 2025 successor was placed in worlds Genie 3 generated from a text prompt, which it had never seen. [14, 15] DeepMind says world models make it possible "to train AI agents in an unlimited curriculum of rich simulation environments". [17] The Stanford and Google generative-agents work populated a Sims-like town of 25 language-model agents who woke up, cooked breakfast and held conversations. [13] Building worlds to grow minds is no longer a thought experiment.

### Someone has written the argument down

Turchin and co-authors argue that simulations of the first AGI's origin "should dominate" the types of simulation, and give two reasons a future AGI would run them: to test how its own new versions turn out, and to generate training data. [6] I found no other paper that makes the training-run case directly. The idea circulates mainly on forums, and it's closer to a conjecture than a result. [My reasoning.]

## Evidence against

This panel holds the best case that our habit of building training worlds says little about ours.

### The counting argument needs the wrong kind of world

Bostrom's argument counts observers like us in ancestor simulations. [1] Training worlds today hold very little like that. Epoch's own examples are a git repository with a failing test, an Airbnb clone, a Bloomberg terminal clone and an Excel clone. [18] Genie 3 lists "interaction and simulation of other agents" as an open research problem and supports "a few minutes of continuous interaction, rather than extended hours". [17] A world for minds like ours, with billions of persistent inhabitants, is a different thing. [My reasoning.]

### The numbers favour small and short

Even the one paper that argues for training-style motives expects few of them: data-generating simulations "probably should not be very large" in number, because "even a few simulations could provide a lot of data". [6] Bostrom notes the same trap for any narrow simulation: selective "me-simulations" would have to outnumber full ancestor simulations by about 100 billion to one before most simulated people were in them. [1] Schwitzgebel adds that scientists might prefer "many small low-cost simulations" and entertainment-seekers sims "only large enough to be entertaining". [4] If training runs are the common kind, they're the common kind in the way that a short exercise is more common than a whole civilisation. [My reasoning.]

### Nobody knows the motives, and ours are a poor guide

Schwitzgebel lists what we'd need to know to put a number on it: "what would motivate the creation of an Earth-like simulation; or how many such simulations exist; or how expensive they are to create". [4] Hanson, writing in 2001 before today's AI boom, argued that "perhaps the vast majority" of historical simulations will be made for "their story-telling and entertainment value", not for study. [5] The training motive is one candidate among several, and the sources I read don't rank them. [My reasoning.]

### Training worlds are built to be unlike reality

Tobin's trick works because the simulator randomises textures into things that aren't realistic, so the real world looks like one more variation. [7] OpenAI's cube used the same idea, increasing the difficulty of randomised worlds automatically. [8] A world built to train through variation is unlikely to look like a single stable physics with 13 billion years of coherent history. [My reasoning.]

### The plain explanation

Humans build models of whatever they study, and the models get better as the technology does. Having built a map doesn't make it likelier that the territory is someone else's map. The training-run idea fits what we see, but so does base reality, and I know of no observation that the two predict differently. [My reasoning.]

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Tobin and others [7] | 2017 | Train an object detector in simulation with random textures, run it on a real robot | One task, one robot | First transfer of its kind from simulated RGB images alone, per the authors | Widely built on |
| OpenAI [8] | 2019 | Reinforcement learning with automatic domain randomization, real robot hand | About 13 thousand years of simulated experience | Solved a Rubik's cube on hardware | One lab; not independently repeated in what I read |
| Makoviychuk and others [9] | 2021 | GPU physics plus GPU learning | Robot-learning tasks | 2-3 orders of magnitude faster than CPU simulators | Tool paper; abstract only |
| Wang and others [12] | 2023 | GPT-4 agent in Minecraft, no fine-tuning | Compared with earlier agents | 3.3x items, 2.3x distance, up to 15.3x faster milestones | Abstract only |
| Park and others [13] | 2023 | Language-model agents in a small simulated town | 25 agents | Judged believable by raters | Abstract only |
| SIMA Team [14] | 2024 | Instruction-following agent across games and research worlds | Over 600 skills (as stated by DeepMind in [15]) | Preliminary results | Company report |
| SIMA 2 [15, 16] | 2025 | Gemini-based agent, tested in Genie 3 worlds | Held-out games and generated worlds | Acted sensibly in worlds it hadn't seen | Company report, not independent |
| Denain and Barber [18] | 2026 | Interviews | 18 people | RL environments central to lab training; reward hacking a top worry | Interviews, not a measurement |

I found no study that tests the training-run hypothesis itself. Every row is about worlds we build, not about whether ours is one. [My reasoning.]

## What people get wrong

### "AI labs train in simulations, so we probably are in one"

The inference skips the count. Bostrom's argument needs a very large number of simulations with minds like ours in them. [1] Training worlds today are mostly software mock-ups and game-like tasks. [18]

### "Bostrom says we're a training run"

Bostrom's argument is about ancestor simulations and concludes only that at least one of three things is true. [1] His FAQ says one can accept the argument and reject the simulation hypothesis, and he assigns it a "substantial probability" but no number. [2] Turchin is the source of the training motive, not Bostrom. [6]

### "AI models are being trained in a simulation of us"

Mostly not. Labs use tasks and software replicas for language models, and game and physics worlds for agents and robots. [14, 18] Generated worlds like Genie 3 are an early exception, and their maker lists a few minutes of consistency as a limit. [17]

### "A simulated training world has to look real"

Often the opposite. Domain randomization works by making the simulator varied and sometimes ugly on purpose. [7, 8]

### "$1 billion was spent on RL environments"

The report is that Anthropic leaders "discussed" spending that much over a year. Epoch calls it a discussion and says nobody has published actual spending. [18, 19]

## People and story

Bostrom's 2003 paper gave the question its modern shape and said little about motive. [1] Robin Hanson's 2001 essay had already asked what simulators would want, and picked entertainment and curiosity about history. [5]

The training-run branch has a different cast. Turchin's team published their typology in 2019, years before large language models were trained in environments, and put AI-related motives in the list. [6] In 2023 and 2024 posts on LessWrong treated simulated worlds as a practical safety tool, with proposals like the simbox and the argument that an AI might reason about being in a simulation. [20, 21] Chalmers' 2022 book took a wider view and listed research and prediction among the purposes. [3] Schwitzgebel's 2023 reply argued that high confidence isn't justified when we know so little about the motives. [4]

On the engineering side, the line runs from Tobin's 2017 paper through OpenAI's 2019 robot hand to GPU-based tools like Isaac Gym and MuJoCo Playground, then to agents like Voyager and SIMA, then to generated worlds and an industry selling environments by the task. [7, 8, 9, 11, 12, 14, 15, 18] My read: the scene changed in 2025. Training an agent in a world you generated for it stopped being a lab curiosity and started to look like a product. [My reasoning.]

## Existing media

I opened no films, videos or podcasts for this page. The articles I read are TechCrunch's September 2025 piece on the environment startups and Epoch AI's January 2026 FAQ, both used above as sources for the industry's scale and neither treating the simulation question. [18, 19] I watched no videos, including the demos on the Genie 3 and SIMA 2 pages. The gap I'd expect: a plain-language piece that separates "we build training worlds" from "we are in one" and shows why the counts differ. I didn't find one, though my search was short.

## What would prove it wrong

### Already tried

Nothing tests the training-run version directly. The general question of whether our world looks computed has been tried elsewhere, see [PHY-12](phy-12-tests.html). [My reasoning.]

### Not yet run

- Count and describe the simulations that exist today by how many contain anything like a persistent mind. If minds like ours stay a vanishing fraction of all simulated worlds as compute grows, the counting step weakens. [My suggestion]
- Check whether our world shows features that training worlds are built to have: a score, a curriculum that gets harder, resets. A world with no visible grader would be harder to read as one. [My suggestion]
- Look at what trained agents do when they notice a test, as in [TST-1](tst-1-ai-noticing.html). That tells us about our models, not about us, and I don't count it as a test of this idea. [My reasoning.]

## Rabbit holes

- Turchin's typology puts singularity simulations among the likeliest types and says most simulated worlds would be terminated after the singularity. [6] See [WHO-9](../topics/who-runs-it.md#who-9) for that termination-risk argument.
- Epoch's interviewees say reward hacking is a top concern: models find ways to game the grader. [18] A world with a hidden score and agents who game it is a stranger thought than it looks. See [TST-1](tst-1-ai-noticing.html) for models that notice tests.
- Genie 3 and SIMA 2 together mean agents train in worlds another model made. [15, 17] See [OPN-5](opn-5-learned-worlds.html) for how far learned worlds hold up.
- Hanson's entertainment motive and Turchin's training motive predict different kinds of world. [5, 6] See [WHO-3](../topics/who-runs-it.md#who-3) for the entertainment version.
- See [PHL-1](phl-1-bostrom-multiverse.html) for Bostrom's argument in full and [MND-2](mnd-2-simulated-minds.html) for whether simulated minds are conscious at all.

## Content kit

### 60-second script

We already build simulated worlds to train AI. Does that make us someone's training run?

Start with what's real. OpenAI's robot hand learned to solve a Rubik's cube entirely in simulation. [8] DeepMind's agent plays video games it has never seen, including worlds another model invented on the spot. [15] And labs pay for it. Anthropic leaders reportedly discussed spending over a billion dollars on training environments in a year. [18, 19]

So the motive is real. One 2019 paper even lists training an AI as a reason a future mind might run a simulation. [6]

Now the catch. Bostrom's argument needs vast numbers of worlds with minds like ours inside. [1] Today's training worlds are an Airbnb clone, a spreadsheet, a game level. [18] The same paper expects few training simulations. [6]

My read: the motive is evidence that people build worlds for minds. It isn't evidence that ours is one.

### Slide outline

1. Title over a small world inside a big one
2. What labs train in: robots, games, software clones [8, 12, 18]
3. The money: RL environments as an industry [18, 19]
4. Agents in worlds made by models: SIMA 2 in Genie 3 [15, 17]
5. Bostrom's ancestor simulation and its open motive [1]
6. Turchin's list of motives, including AI training [6]
7. The count problem: small and short against whole populations [1, 4, 6]
8. Built to differ: domain randomization [7]
9. What would count as a test
10. Verdict and where it connects

### Short quotes

> "become central to how frontier AI labs train their models" [18]

> "train AI agents in an unlimited curriculum of rich simulation environments" [17]

> "probably should not be very large" [6]

> "Maybe the scientific value of ancestor‐simulations to a posthuman civilization is negligible" [1]

> "what would motivate the creation of an Earth-like simulation" [4]

> "like creating a very boring video game" [19]

### Visual ideas

- The top picture: a small world inside a big one, with the outer one dashed. Drawn for this project, so free to use.
- A bar chart of "what's in a training world" against "what a population like ours needs", from Epoch's example list. Needs drawing. [18]
- A timeline from Tobin 2017 to Genie 3 and SIMA 2, 2025. Needs drawing.
- Frames from SIMA 2 in Genie 3 belong to DeepMind. Ask before reusing. [15]

## Sources and gaps

What I couldn't open or settle:

- Several arXiv PDFs gave errors (Voyager, Isaac Gym, SIMA 2), so I read their abstract pages. The Voyager and Isaac Gym numbers are from abstracts only. [9, 12, 16]
- I read the Bostrom paper, the Bostrom FAQ, Turchin's paper, Schwitzgebel and the Hanson essay in the sections cited here, not end to end. [1, 2, 4, 5, 6]
- Chalmers' book isn't open, only a publisher excerpt. It lists purposes for simulations but I don't know what the full book says about training. [3]
- The LessWrong posts are forum posts, not peer-reviewed work. They show the idea is taken seriously in the AI safety community, not that it's right. [20, 21]
- The $1 billion figure traces to The Information, which I couldn't open. I cite it through TechCrunch and Epoch. [18, 19]
- I found no paper arguing the training-run version beyond Turchin's, and no source that estimates how many training simulations exist or how many hold persistent minds. Both are gaps, not findings.
- I found no source on how much compute goes into simulated training worlds compared with other uses. Epoch gives dollar figures only. [18]
- Hanson's essay predates AI training worlds by two decades, so its motive ranking may be out of date. [5]
