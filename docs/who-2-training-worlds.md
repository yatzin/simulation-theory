---
id: who-2
title: We already build simulated worlds to train AI. Does that make "we're someone's training run" more likely?
covers: [who-2, who-1]
updated: 2026-12-23
phenomenon: {rating: Established, reason: "Labs and robotics groups do train agents inside simulated worlds, and a growing market sells such worlds to AI labs. What isn't established is that any of those worlds holds minds like ours."}
link: {rating: Weak, reason: "Our own habit shows that a motive for building such worlds exists, and one paper lists it. It doesn't show anyone built ours: the training worlds the sources describe are tasks, software copies and game worlds, with nothing like a population of minds such as ours."}
art: {file: who-2-hero.svg, alt: "Three boxes one inside another: a practice world we build, inside our world, inside a dashed box that asks whether our world is someone else's practice world", caption: "We build practice worlds (inner box). The question is whether our own world is one, built by someone else (dashed, because it is only a possibility). A diagram of the idea, not to scale."}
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
  12: {title: "Voyager: An Open-Ended Embodied Agent with Large Language Models", who: "Guanzhi Wang and others", year: 2023, url: "https://arxiv.org/html/2305.16291v2", read: part}
  13: {title: "Generative Agents: Interactive Simulacra of Human Behavior", who: "Joon Sung Park and others", year: 2023, url: "https://arxiv.org/pdf/2304.03442", read: part}
  14: {title: "Scaling Instructable Agents Across Many Simulated Worlds (SIMA)", who: "SIMA Team, Google DeepMind", year: 2024, url: "https://arxiv.org/pdf/2404.10179", read: part}
  15: {title: "SIMA 2: A Gemini-Powered AI Agent for 3D Virtual Worlds", who: Google DeepMind, year: 2025, url: "https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/", read: part}
  16: {title: "SIMA 2: A Generalist Embodied Agent for Virtual Worlds", who: "SIMA team, Google DeepMind", year: 2025, url: "https://arxiv.org/html/2512.04797v1", read: part}
  17: {title: "Genie 3: A new frontier for world models", who: Google DeepMind, year: 2025, url: "https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/", read: full}
  18: {title: "An FAQ on reinforcement learning environments", who: "Jean-Stanislas Denain and Chris Barber, Epoch AI", year: 2026, url: "https://epoch.ai/gradient-updates/state-of-rl-envs", read: full}
  19: {title: "Silicon Valley bets big on 'environments' to train AI agents", who: TechCrunch, year: 2025, url: "https://techcrunch.com/2025/09/21/silicon-valley-bets-big-on-environments-to-train-ai-agents/", read: full}
  20: {title: "You can, in fact, bamboozle an unaligned AI into sparing your life", who: David Matolcsi (LessWrong post), year: 2024, url: "https://www.lesswrong.com/posts/ZLAnH5epD8TmotZHj/you-can-in-fact-bamboozle-an-unaligned-ai-into-sparing-your", read: part}
  21: {title: "A way to make solving alignment 10.000 times easier. The shorter case for a massive open source simbox project", who: AlexFromSafeTransition (LessWrong post), year: 2023, url: "https://www.lesswrong.com/posts/EKN8Zv4hZY3hMywKz/a-way-to-make-solving-alignment-10-000-times-easier-the", read: part}
---
## Hook

AI companies now pay for pretend worlds where their software can practice, and that habit puts a new spin on an old question. [18, 19] If we build practice worlds for artificial minds, could someone have built one for us?

The first half of that thought is solid. We really do this, with robots, with game-playing programs and with the systems behind chatbots. Getting from there to "our world is a training run" takes several more steps, and they are much shakier.

## What a training world is

Suppose you want an AI model to get good at fixing broken computer programs. You can give it a copy of a real project in which one of the automatic tests fails. The model reads the files, changes some code and runs the tests. A program then checks whether they pass and gives the attempt a score. [18]

The scores are used to adjust the model's internal numbers, so that whatever led to success becomes more likely next time. This method is called reinforcement learning. The setup the model works inside, with its files, tools and buttons, is called a reinforcement learning environment. [18]

Here is one round of practice from start to finish.

![Four boxes in a cycle: a task is set, the model acts inside a practice world, a grader scores the attempt, and the model is adjusted, after which the cycle starts again.](who-2-loop.svg "One round of practice. The scores from many such rounds gradually change how the model behaves. A simplified diagram.")

An environment can also be a copy of a website or a program. Examples include a stand-in for Airbnb where the task is to find the cheapest two-bedroom listing, a fake financial data terminal, and a spreadsheet program where the task is to build a summary table. [18] TechCrunch quotes one founder, from a recent interview, saying that building them is "like creating a very boring video game". [19]

There's real money in them. In January 2026 the research group Epoch AI published interviews with 18 people at environment companies and AI labs. The interviewees described contracts often worth six or seven figures per quarter, and single tasks costing roughly $200 to $2,000. [18] The authors concluded that these environments "have become central to how frontier AI labs train their models". [18] This rests on a small set of interviews with people in the trade, not on audited figures.

You may have seen a claim that the AI company Anthropic spent $1 billion on environments. The report behind it is narrower. In September 2025 the news site The Information said Anthropic's leaders had discussed spending more than that over the following year. [18, 19] A discussion isn't a purchase.

## Why practice in a fake world works

Robots show most clearly why anyone bothers. A real robot is slow and breakable, while a simulated one can fail millions of times at little cost. The worry is that whatever it learns in the simulation will fall apart in a real room.

In 2017 Josh Tobin and colleagues tried an unusual fix. They wanted a program that could find a particular object on a table from a camera image, and they trained it only on computer-drawn pictures. Instead of making the pictures realistic, they gave the table and objects random colors and patterns, and moved the lights and camera around. [7]

With enough variety, the real world can look to the program like just one more variation. [7] The finished detector located real objects to within about 1.5 centimeters, and a robot using it picked up the target in 38 of 40 tries. The authors believed it was the first time a network trained only on simulated color images had been successfully used to control a real robot. [7] The trick is called domain randomization.

The pictures below show the idea: many odd-looking practice scenes, then the real table.

![Three simulated tables with different random colors and patterns, followed by a plain real table with the same object on it.](who-2-randomize.svg "Domain randomization: the program practices on many strange versions of a scene, so that the real one is nothing special. A simplified diagram, not the study's images.")

In 2019 a team at OpenAI, which shared two authors with Tobin's paper, pushed this further with a five-fingered robot hand and a Rubik's cube. The hand's control network learned entirely in simulation, gathering about 13,000 years of simulated experience. The physics of the simulation kept being varied, and the range widened automatically as the network improved. [7, 8]

The result was real but limited. Ordinary puzzle-solving software worked out which turns to make, and the network's job was to carry them out with the hand. Using a cube with built-in sensors, the best version managed a full solve in 2 of 10 trials and got halfway in 6 of 10. Relying on cameras alone, it never finished. [8]

Faster simulators made this kind of practice much cheaper. A 2021 paper on NVIDIA's Isaac Gym reports training 100 to 1,000 times faster than with an older style of setup, by running the simulated physics on graphics chips. [9] A 2023 framework called ORBIT, which shares several authors with that paper and runs on an NVIDIA simulator, reports training robot control programs "in a matter of minutes". [10] In 2025 the authors of another toolkit, MuJoCo Playground, reported that robot dogs, humanoids, hands and arms could use what they learned in simulation with no further training. [11] All three are the builders' own reports about their tools.

So a training world doesn't have to look real. It has to prepare the learner for what comes next, and sometimes that's done best by being strange on purpose.

## Worlds that look more like ours

Some recent projects put software agents, programs that act on their own toward goals, into places that resemble a world you could live in.

A 2023 system called Voyager played the video game Minecraft. It asked the language model GPT-4 to write short pieces of game-controlling code, saved the ones that worked and set itself new goals. It didn't change GPT-4's internal numbers at all. Its authors report that it collected 3.3 times as many different items as earlier AI agents, in comparisons that rest on only a few runs of each. [12]

The same year, Joon Sung Park and colleagues made a small town, a bit like the game The Sims, with 25 characters each driven by a language model (a version of ChatGPT). The characters woke up, cooked breakfast and held conversations over two days of game time. When one was given the idea of throwing a Valentine's Day party, invitations spread on their own. [13]

The town was a test of believable behavior, not a training run. The researchers recruited 100 people to rank how believable the characters' answers to interview questions were, comparing versions of the system. The characters sometimes forgot things or embellished their memories, and simulating those two days cost thousands of dollars in model fees and took several days. [13] Nothing in the study shows that anyone in the town experienced anything.

Google DeepMind has a line of work closer to training. Its SIMA agent, described in 2024, watched the screen and pressed virtual keys the way a player does, and learned to follow instructions in ordinary language in commercial games and research worlds. [14] The company later said it had picked up over 600 skills, such as "climb the ladder". [15]

DeepMind also built Genie 3, which creates an explorable world from a written description as you move through it. The company says such generators make it possible "to train AI agents in an unlimited curriculum of rich simulation environments". [17] It also lists limits: the worlds hold together for a few minutes, not hours, and modeling several independent characters interacting is still an open problem. [17]

In late 2025 DeepMind reported SIMA 2, built on its Gemini model. [15, 16] It did better than the first SIMA in two games kept out of its training, though it was far from perfect there. Placed in Genie 3 worlds, it could orient itself and follow instructions, an observation the paper offers as examples rather than measured scores. The team also showed early signs that the agent could improve by practicing with tasks and scores supplied by Gemini. [16] SIMA, SIMA 2 and Genie 3 all come from one company reporting on its own work.

One misreading is worth heading off. These agents aren't living in a copy of our society. Language models mostly practice on tasks and software copies, and agents like SIMA practice in games. [14, 18] Generated worlds are an early and short-lived exception. [17]

## Where the simulation argument comes in

The simulation hypothesis is the idea that our world, including us, is a computer simulation run by someone else. Its best-known support is the philosopher Nick Bostrom's simulation argument of 2003. Bostrom imagines very advanced future humans running many detailed simulations of their own past, full of minds like ours.

The argument says that at least one of three things is true. Almost no civilizations like ours survive to become that advanced; or almost none that do run many such simulations; or we are almost certainly living in one. [1] The third comes from ruling out the other two. If many civilizations get that far and run many such simulations, simulated people would vastly outnumber original ones.

Bostrom doesn't claim to know which of the three is true. Bostrom's later FAQ says you can accept the argument and reject the simulation hypothesis, and gives the hypothesis a "substantial probability" without naming a number. [2] [The full argument](phl-1-bostrom-multiverse.md) has its own page.

The argument leaves one question mostly open: why would anyone run these simulations? The 2003 paper allows that advanced beings might lose interest, or find that the scientific value of simulating ancestors is "negligible". [1] Training worlds suggest an answer taken from our own present. Perhaps someone wants to teach, test or filter minds, and we're among them.

## The case that we could be a training run

The clearest written case comes from a 2019 paper by Alexey Turchin, Michael Batin, David Denkenberger and Roman Yampolskiy. It sorts possible simulations by purpose. Among the purposes are several involving artificial general intelligence, or AGI, meaning AI that can do the broad range of things people can. [6]

A future AI might replay how the first AGI came about, check whether new versions of itself are safe, or generate data to train them. The authors think that simulations of the first AGI's origin belong to the kinds that "should dominate", alongside cheaper one-person simulations and simulations that bring back past people. [6] They also argue that if you find yourself living shortly before powerful AI, close to the people who may shape it, that counts as evidence you're in such a simulation. [6] This is reasoning about imagined future builders, not a measurement of anything, and it leans on already believing that such simulations get run.

Other writers list similar motives. David Chalmers, in the 2022 book *Reality+*, mentions simulations set up for research or to predict the future. [3]

Writers on LessWrong, an online forum where AI safety is discussed, have turned the picture around and asked how simulations could be used on AI. A 2023 post proposes testing a new AI inside a sealed world, a "simbox", that never mentions computers, so the AI is less likely to suspect that it's being simulated and watched. [21]

A 2024 post by David Matolcsi goes further. It proposes that a future humanity with a safely built superintelligent AI should run a large number of simulations of societies on the verge of building AI, and reward any simulated AI that spares its people. A dangerous AI today, the post argues, would then have to take seriously that it might be inside one. [20] Others had already disputed this kind of argument, and the post is a reply to them. [20]

Put fairly, the case is this. We build worlds to find out how minds behave. A more advanced civilization would have the same reason and far more power. Some people can already describe why it might simulate a moment exactly like ours.

That case is a chain of steps, and they don't all have the same strength.

![A chain of four steps. We build training worlds: observed. An advanced civilization might too: possible. It runs huge numbers holding minds like ours: not shown. So we are probably in one: does not follow yet.](who-2-chain.svg "The training-run argument step by step. The first step is something we can observe. The third is the one the conclusion depends on, and nothing shows it.")

## Counting the worlds

A motive isn't enough. Bostrom's reasoning works by counting: you're probably simulated if most minds with experiences like yours are simulated. [1] For the training-run version, training worlds would need to hold most of those minds.

Today's don't come close. A broken code project, a fake booking site and a fake spreadsheet have no inhabitants. [18] Genie 3 lasts minutes and struggles with multiple characters. [17] The Sims-like town had 25, none shown to be conscious. [13] Whether software could be conscious at all is [a separate, open question](mnd-2-simulated-minds.md).

The difference in kind looks like this.

![On the left, several small boxes each holding one software agent and one task. On the right, one large world filled with a great many inhabitants, outlined with a dashed line.](who-2-count.svg "What we build (left) and what the counting argument needs (right): enormous numbers of minds like ours. A simplified diagram, not to scale.")

A future builder could do far more than we can, of course. But the case then stops resting on what we do and starts resting on guesses about what they'd do. Turchin's team shows how wide those guesses run. For generating training data, they write that the number of simulations "probably should not be very large", since a few could supply plenty. For making a dangerous AI unsure whether it's simulated, they suggest it might need to be "perhaps trillions". [6]

Narrow simulations face a further problem. Bostrom considers ones that fully simulate a single mind and fake everyone else. There would need to be about 100 billion times as many of those as full ancestor simulations before most simulated people were in them. [1]

The philosopher Eric Schwitzgebel makes the point from our own habits: "Rarely do we simulate worlds with billions of individually modeled inhabitants." Scientists simulating us might prefer many small, cheap runs they can compare, and people seeking entertainment might build only as much as it takes to be entertaining. [4] If that's right, our habit points toward small worlds, and it isn't obvious that yours is one of those.

## Why our motives are a poor guide

Training is also only one reason among many. Writing in 2001, before today's AI, the economist Robin Hanson expected some historical simulations to be made for study, but suggested that "perhaps the vast majority" would be made for story and entertainment. [5] Turchin's list includes entertainment too. [6] Nothing here ranks these motives on evidence, and [game or experiment](who-3-game-or-experiment.md) remains a matter of guesswork.

Schwitzgebel spells out one position a person could reasonably take, which is that we have no way to judge: "We have no idea what would motivate the creation of an Earth-like simulation; or how many such simulations exist; or how expensive they are to create". [4] Schwitzgebel's point is that this much ignorance leaves no room for confidence that a simulated world would be large and lasting. [4]

Our training worlds also tend to differ from the world around you. The robot simulators deliberately change their colors, lighting or physics from one attempt to the next. [7, 8] Your world seems to keep one set of physical laws and a history reaching back billions of years. That doesn't rule out a training run, since some other builder might want exactly that. It does mean the resemblance isn't something you can see.

There's also a plain explanation of what we observe. People build models of whatever they want to study or practice on, and the models get better as technology does. Drawing maps doesn't make it likelier that the land you stand on is someone else's map.

## The studies at a glance

The work on training worlds lines up like this, oldest first. The last column says who is vouching for each result.

| Year | Study | What they did | What they found | Who reports it |
|---|---|---|---|---|
| 2017 | Tobin and others [7] | Trained an object finder on randomized computer-drawn scenes | A real robot picked up the target in 38 of 40 tries | The builders |
| 2019 | OpenAI [8] | Trained a robot hand in varied simulation, then tried it on a real cube | With a sensor cube, full solve in 2 of 10 trials | The builders |
| 2021 | Isaac Gym [9] | Ran physics and learning on graphics chips | Training 100 to 1,000 times faster | The builders |
| 2023 | ORBIT [10] | Built a robot-learning framework on an NVIDIA simulator | Training in minutes | The builders, some of them also on Isaac Gym |
| 2023 | Voyager [12] | Had GPT-4 write code to play Minecraft | 3.3 times as many kinds of item as earlier agents | The builders |
| 2023 | Park and others [13] | Ran a town of 25 language-model characters | Behavior that was lifelike in places, with memory errors | The builders, with 100 outside raters |
| 2024 | SIMA [14, 15] | Trained an agent to follow instructions in games | Over 600 skills | Google DeepMind |
| 2025 | MuJoCo Playground [11] | Built a toolkit for training robots in simulation | Skills carried over to real robots | The builders |
| 2025 | SIMA 2 [15, 16] | Built an agent on Gemini and tried it in unfamiliar worlds | Better than SIMA on games it hadn't trained on | Google DeepMind |
| 2026 | Denain and Barber [18] | Interviewed 18 people in the environment trade | Environments are central to AI training | Interviews, not a measurement |

## Could this be tested?

No test of the training-run idea has been run in any of the work above. Every study there is about worlds we build, not about whether ours is one of them.

You could reason about what to look for. Training worlds often have a grader, tasks that get harder and fresh restarts, so visible signs of those in nature would be odd and interesting. Their absence would tell you little, though. A builder can keep the grader out of sight, and the learner needn't notice a restart. An idea that survives every possible observation makes no prediction.

Physicists have proposed [tests of whether our world is computed](phy-12-tests.md), but those look for traces of the computing, not for a purpose behind it. There's also research on whether [AI models can tell when they're being tested](tst-1-ai-noticing.md). That tells us about those models, not about our universe.

## What we can conclude

People do build simulated worlds so that software can learn in them, and some of that learning carries over to real robots. [7, 8, 18] That much is established, and it shows that wanting to train an artificial learner is a real reason to build a world.

It doesn't show that our world was built for that reason, or built at all. "AI labs train in simulations, so we're probably in one" skips the hardest step, which is showing that training worlds with minds like ours would vastly outnumber the original ones. Today's worlds are too small and simple to stand in for them, and claims about tomorrow's are guesses.

The idea can't be ruled out. It remains a conjecture, put forward in a 2019 paper and discussed on forums, with no test that could tell it apart from ordinary reality. [6, 20] As a link to the simulation hypothesis it's weak: our own behavior makes one motive easy to imagine, and it gives you no way to tell whether anyone acted on it.

## Sources

Many sources were read only in the parts relevant here, and two of the robot-tool papers only in their summaries. Most of the AI results are reported by the teams that built the systems, without independent repetition cited here. The two LessWrong items are forum posts, not peer-reviewed research.
