---
id: phy-3
title: Do Bell tests rule out local realism, and does that point to a simulation?
covers: [phy-3]
updated: 2026-12-23
phenomenon: {rating: Established, reason: "Loophole-free tests since 2015 keep violating Bell inequalities, and the 2022 Nobel Prize went to three pioneers of this line of experiments. What the violation says about reality is still argued."}
link: {rating: Weak, reason: "A simulator could produce these correlations from one shared state, but so can ordinary quantum theory. The idea makes no prediction that physics doesn't already make."}
art: {file: phy-3-hero.svg, alt: "A source in the middle links two labs far apart. In each lab a box is asked one of two questions and answers yes or no.", caption: "The setup in outline. Two distant labs each ask a particle a question chosen at random and write down the yes or no that comes out. A simplified diagram."}
sources:
  1: {title: "Bell's Theorem", who: Stanford Encyclopedia of Philosophy (rev. 2024), url: "https://plato.stanford.edu/entries/bell-theorem/", read: part}
  2: {title: "A strong loophole-free test of local realism", who: "Lynden Shalm and others", year: 2015, url: "https://arxiv.org/pdf/1511.03189", read: part}
  3: {title: "Experimental loophole-free violation of a Bell inequality using entangled electron spins separated by 1.3 km", who: "Bas Hensen and others", year: 2015, url: "https://arxiv.org/pdf/1508.05949", read: part}
  4: {title: "Significant-loophole-free test of Bell's theorem with entangled photons", who: "Marissa Giustina and others", year: 2015, url: "https://arxiv.org/pdf/1511.03190", read: part}
  5: {title: "Challenging local realism with human choices", who: The BIG Bell Test Collaboration, year: 2018, url: "https://arxiv.org/pdf/1805.04431", read: part}
  6: {title: "Press release: The Nobel Prize in Physics 2022", who: The Royal Swedish Academy of Sciences, year: 2022, url: "https://www.nobelprize.org/prizes/physics/2022/press-release/", read: full}
  7: {title: "Cosmic Bell Test: Measurement Settings from Milky Way Stars", who: "Johannes Handsteiner and others", year: 2017, url: "https://arxiv.org/abs/1611.06985", read: abstract}
  8: {title: "Cosmic Bell Test using Random Measurement Settings from High-Redshift Quasars", who: "Dominik Rauch and others", year: 2018, url: "https://arxiv.org/abs/1808.05966", read: abstract}
  9: {title: "Rethinking Superdeterminism", who: "Sabine Hossenfelder and Tim Palmer", year: 2020, url: "https://arxiv.org/pdf/1912.06462", read: part}
  10: {title: "The Cellular Automaton Interpretation of Quantum Mechanics", who: Gerard 't Hooft, year: 2016, url: "https://arxiv.org/pdf/1405.1548", read: part}
  11: {title: "Bohmian Mechanics", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/qm-bohm/", read: part}
  12: {title: "Many-Worlds Interpretation of Quantum Mechanics", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/qm-manyworlds/", read: part}
  13: {title: "Quantum-Bayesian and Pragmatist Views of Quantum Theory", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/quantum-bayesian/", read: part}
  14: {title: "A Snapshot of Foundational Attitudes Toward Quantum Mechanics", who: "Maximilian Schlosshauer, Johannes Kofler and Anton Zeilinger", year: 2013, url: "https://arxiv.org/pdf/1301.1069", read: part}
  15: {title: "The Communication Cost of Simulating Bell Correlations", who: "Ben Toner and Dave Bacon", year: 2003, url: "https://arxiv.org/pdf/quant-ph/0304076", read: part}
  16: {title: "The classical price tag of entangled qubits", who: Armin Tavakoli (Quantum Views), year: 2023, url: "https://quantum-journal.org/views/qv-2023-10-24-76/", read: full}
  17: {title: "Loophole-free Bell tests with randomly chosen subsets of measurement settings", who: "Jaskaran Singh and Adán Cabello", year: 2023, url: "https://arxiv.org/pdf/2309.00442", read: part}
  18: {title: "On testing the simulation theory", who: "Tom Campbell, Houman Owhadi, Joe Sauvageau and David Watkinson", year: 2017, url: "https://arxiv.org/pdf/1703.00058", read: part}
  19: {title: "Postselection-loophole-free Bell test under strict spacetime constraints", who: "Kannan Vijayadharan and others", year: 2026, url: "https://arxiv.org/pdf/2608.28190", read: part}
  20: {title: "Loophole-free Bell-inequality violation between atomic states in cavity-QED systems mediated by hybrid atom-light entanglement", who: "Pei-Zhe Li and others", year: 2025, url: "https://arxiv.org/abs/2512.10378", read: abstract}
---
## Hook

Two labs more than a kilometer apart can each ask a particle a random question, and the answers line up more often than any plan agreed in advance would allow. [3]

This has been measured, and the work behind it led to a Nobel Prize. [3, 6] It's often summed up as "the universe isn't locally real", and sometimes as proof that distant particles are read from one shared memory, the way two objects in a video game might be.

To judge either claim you only need to follow one simple guessing game, and then see what the scientists did with it.

## Two particles that act as a pair

Start with a single electron. It has a property called spin, and you can measure its spin along whatever direction you choose. Each time, the answer is one of just two values, which we can call "yes" and "no". The direction you choose works like the question you ask.

Quantum theory says that two particles can be prepared so that their states are tied together. This is called entanglement: finding out something about one tells you something about the other. Each side, looked at alone, gets answers that look like coin tosses, but the two lists of coin tosses are linked. [15] By custom the person at one end is called Alice and the person at the other is called Bob.

A measurement here doesn't need a person watching. It's any physical interaction that leaves a record, in this case a detector and a computer logging the answer. The [double-slit experiment](phy-1-double-slit.md) shows why that distinction matters.

So far nothing is strange. Linked random results are easy to arrange with ordinary objects, and that is the first explanation to try.

## The sealed envelope explanation

Imagine a stranger who writes "yes" on two slips of paper, or "no" on both, seals them in envelopes and mails one to Alice and one to Bob. Each opens a random-looking answer, and the two always agree. Nothing passed between them. The answer was fixed before the envelopes left.

![A source writes the same answer into two envelopes. They travel in opposite directions and are opened, showing matching answers.](phy-3-envelopes.svg "The everyday explanation for matching results: the answers were written before the two sides separated. A simplified diagram.")

Physicists would call this a local explanation with hidden answers. "Local" means that nothing done at one end can affect the other faster than light. The answers are "hidden" because they're extra facts the particles carry that quantum theory doesn't mention. You'll often see the pair of ideas called "local realism", where realism roughly means the answers exist before anyone asks. [1, 4]

When both sides always ask the same question, envelopes explain everything. In the 1960s the physicist John Bell found that they stop working once each side can choose between different questions. [1, 6]

## A game that envelopes can't win

Here is Bell's idea as a game. It follows the form of the test that John Clauser, Michael Horne, Abner Shimony and Richard Holt worked out in 1969, called CHSH after their initials. [1, 3]

Each round, Alice is given question 0 or question 1 by a random chooser, and so is Bob, separately. Each answers yes or no without knowing the other's question. They win the round if their answers match, with one exception: when both got question 1, they win only if their answers differ. [3]

They may plan together beforehand as much as they like. So each fills an envelope with two answers, one for each question. Suppose both write "yes" for both questions, and then watch the four possible rounds.

![Alice and Bob both plan to answer yes to every question. The four question pairs are checked one by one. Three are won and the fourth, where both get question 1, is lost.](phy-3-game.svg "One pre-written plan checked against all four question pairs. It wins three and loses one. No choice of plan does better.")

You can try other plans, but one round will always fail. To win the first three, Alice's answer to 0 must match Bob's answers to 0 and to 1, and Alice's answer to 1 must match Bob's answer to 0. That chain forces all four answers to be the same, so Alice's and Bob's answers to question 1 can't differ, which is what the fourth round needs. Since the four rounds come up equally often, the best possible plan wins 3 times in 4, or 75%.

Rolling dice doesn't help. A plan chosen by chance is just a mix of fixed plans, and a mix can't beat the best one. Bell and others showed that the limit holds even for local theories in which each particle answers by chance rather than from a written list. [1]

Quantum theory says entangled particles can do better. If Alice and Bob each hold one particle of an entangled pair, and each question means "measure along this particular direction", they can win about 85% of rounds. [3] Neither sends the other anything. Each just measures and reports what comes out.

That gap between 75% and 85% is what an experiment can check.

### The same limit as a score

Research papers usually report a number called S in place of a win rate. It's the same information on a different scale: S equals eight times the fraction of rounds won, minus four, when all four question pairs come up equally often. [3] A 75% win rate gives S = 2, the limit for any local plan. The quantum best is 2 × √2, about 2.83. [3] A statement that limits a score like this is called a Bell inequality, and going past the limit is called violating it.

![A scale of the score S from 2 to 2.83, with matching win rates of 75% to 85%. Marks show the local limit at 2, the 2015 Delft result at 2.42, the 2026 Padua result at 2.58 and the quantum maximum at 2.83.](phy-3-scale.svg "The score in two forms. Local plans stop at 2 (75% of rounds). Quantum theory allows up to about 2.83 (85%). The two marked results used this score.")

## What the Delft team built

In 2015 a team in Delft, in the Netherlands, led by Bas Hensen and Ronald Hanson, played this game with electrons. Each side had a single electron held in a tiny piece of diamond, cooled to about 4 degrees above absolute zero, in labs 1.3 km apart. [3]

The two electrons never met. Each one sent out a particle of light (a photon) tied to its own spin, and the two photons traveled to a third station in between. When the detectors there saw a particular combination of clicks, the two distant electrons had become entangled, and a round could count. [3]

![Two labs, A and B, with a middle station C. A photon travels from each lab to the middle. When the two arrive, the electrons in A and B become linked.](phy-3-delft-1-link.svg "Step 1. A photon from each electron travels to the middle station. A successful pair of clicks there signals that the two electrons are entangled. Not to scale.")

Next came the questions. At each lab a fast random number generator picked one of two measuring directions, and the electron was read out right away. [3]

The timing is the clever part. Light needs about 4.27 millionths of a second to cross from one lab to the other. Each side chose its question and finished recording its answer in less time than that. So even a signal moving at light speed couldn't tell one electron which question the other had been asked before it had to answer. [3]

![The same two labs. A circle spreads out from lab A at the speed of light, showing how far news of its question has traveled. Lab B records its answer before the circle reaches it.](phy-3-delft-2-race.svg "Step 2. Each side picks a random question and records an answer before any signal from the other side could arrive. A simplified diagram, shown in slow motion.")

The team collected 245 rounds. A local plan should win about 184 of them at most on average, and they won 196, which is 80%. As a score that is S = 2.42, give or take 0.20. [3]

![Three bars showing rounds won out of 245: the local limit at about 184, the Delft result at 196 and the quantum maximum at about 209.](phy-3-delft-3-tally.svg "Step 3. The count. Delft won 196 of 245 rounds, above the 75% limit for local plans and below the quantum best of about 85%.")

Could a lucky local plan have done that? The team calculated that the chance of a local model producing a result at least this strong was at most 0.039, about 1 in 26. [3] That figure is called a p-value, and smaller is stronger. One in 26 is only moderately strong evidence, because 245 rounds is a small sample.

## Closing the escape routes

A result above 75% can still be challenged if the experiment left the particles a way to cheat. Physicists call these ways loopholes, and two of the main ones had each been closed separately before 2015. [3]

The first is a message. If the two sides are close together or slow to answer, a signal could carry news of one question to the other side. Distance and speed shut it, as in the Delft timing. [2, 3]

The second is missed rounds. Detectors for light often miss photons. If a particle could "decline to answer" awkward questions, the rounds that got counted might look better than the full set. Delft avoided this by reading an answer in every round that the middle station had announced ready. [3]

Delft closed both at once. [3] Two other teams did so the same year with pairs of photons and very efficient detectors, using a version of Bell's inequality suited to that kind of equipment. [1, 2, 4]

A team led by Marissa Giustina in Vienna put its two measuring stations about 58 meters apart. It reported that the chance of local realism producing its data was no more than 3.74 × 10<sup>-31</sup>, a number with 30 zeros after the decimal point. [4]

A team led by Lynden Shalm at the US National Institute of Standards and Technology (NIST) got p-values as small as 5.9 × 10<sup>-9</sup>, or 2.3 × 10<sup>-7</sup> after allowing for how predictable its random choices might have been. [2] The paper concludes:

> "We therefore reject the hypothesis that local realism governs our experiment." [2]

These experiments are called "loophole-free". The NIST authors are careful about what that means: a few assumptions remain that no experiment could ever remove. [2]

A 2026 test in Padua, not one of the 2015 three, sent photons through optical fiber to stations only 49 meters apart and reported S = 2.583 ± 0.002, more than 265 standard deviations above the limit. A standard deviation is a unit for the size of ordinary random scatter, so 265 of them is an enormous margin. It closed the message loophole and two others, but not the one about missed photons. [19]

## Who picks the questions?

One escape route is different from the rest. The game assumes the questions have nothing to do with the particles. If whatever prepared the particles also steered the random choosers, the envelopes could be written to suit the questions, and 75% would stop being a limit. [1] This is called the freedom-of-choice loophole.

Experimenters can't shut it completely, but they can push any such arrangement into stranger territory. [2]

In one approach, people choose. On November 30, 2016 about 100,000 volunteers played an online video game that rewarded unpredictable typing. It produced 97,347,490 choices of 0 or 1, which were sent to 12 labs on five continents running 13 Bell experiments. The team reported that the results "strongly contradict local realism". [5]

The point was that no random number machine had to be trusted. The team stated the logic with a condition: if human will is free, and nothing travels faster than light, then some events in these experiments are random in a way nothing could have predicted. [5] To rule out hidden signals they relied on running many separate experiments, not on distance, so they add to the 2015 tests rather than repeat them. [5]

In the other approach, the sky chooses. A team used the color of light arriving from stars in our galaxy to set the questions. Any common cause would then have had to act at least about 600 years before the experiment. [7] A later version used quasars, very bright distant galaxy cores, and pushed that back at least 7.8 billion years. It reported a violation of 9.3 standard deviations, assuming among other things that the quasar light hadn't been tampered with on the way. [8]

## What has to give

The win rate is settled well enough. What it says about the world is not, and the first thing to clear away is the idea that the particles are phoning each other.

Alice can't use her particle to tell Bob anything. Whatever she chooses to measure, Bob's own answers look like fair coin tosses. The pattern appears only when the two records are brought together by ordinary means, which can't go faster than light. [1, 15]

![Alice's and Bob's records each look like random strings of yes and no. When the two are laid side by side, most rounds turn out to be wins.](phy-3-compare.svg "Neither record shows anything on its own. The link appears only when the two are compared. Illustrative data: 8 wins in 10 rounds.")

So "entangled particles send messages instantly" is wrong. Whether there is some influence that can't be used for messages is a separate question, and it's one of the things in dispute. [1]

Bell's proof rests on a short list of assumptions, and the experiments say at least one of them fails. [1] The Stanford Encyclopedia of Philosophy calls the "local realism" way of putting it true but misleading, because it suggests you can keep locality just by giving up pre-written answers. You can't: as long as the proof's side assumptions hold, what fails is the local explanation itself, including versions that run on chance. [1]

![Four ways out of Bell's theorem: allow faster-than-light influence, give up single outcomes, deny that the questions are independent of the particles, or change what quantum theory is taken to describe.](phy-3-exits.svg "Four ways out. Experiments so far don't pick between them.")

The first way out is to drop locality. Bohmian mechanics is a theory in which particles always have definite positions, guided in a way that lets distant events affect each other at once. It gives a hidden-variable account of quantum results, and it has to be nonlocal to do it. [11] Even so, it doesn't let anyone send a faster-than-light message. [1]

This corrects a common sentence, including one in the Nobel announcement, which says the results mean quantum mechanics "cannot be replaced by a theory that uses hidden variables". [6] What Bell ruled out is local hidden variables. Bohm's theory survives. [11]

The second way out is to drop the idea that each measurement has one result. In the many-worlds view every result happens, in separate branches, so Bell's argument can't get started, because it needs a single outcome. [1, 12] Whether this view is fully local is being argued again: some authors in a 2026 essay collection say Bell's argument does apply or that something nonlocal remains, and others disagree. [12]

The third way out concerns what the theory describes. QBism holds that a quantum state describes one person's expectations about what they will experience, not the particle itself. Its supporters use that view to reject any influence between distant places, since no one is ever in both places at once. [13]

The fourth is to deny that the questions were independent of the particles. In superdeterminism, a shared past ties together the particles and the choosers, so local physics with fixed outcomes survives. [1, 9] A related idea, called retrocausality, lets the later choice of question affect the particles back when they were made. [1]

Sabine Hossenfelder and Tim Palmer argue that superdeterminism is usually dismissed too quickly. They say the starlight and quasar tests only rule out that the correlations were caused locally by events in the distant past. About the human-choice test they write that "one cannot prove freedom of choice by assuming freedom of choice." [9] The Nobel-winning physicist Gerard 't Hooft has proposed that beneath quantum theory lies a cellular automaton, a grid of cells updated by fixed rules, and argues that the usual objections to superdeterminism can be overcome, at least in principle. [10]

Many physicists reject superdeterminism outright. [9] A classic reason goes back to 1976, when Shimony, Horne and Clauser wrote that a hidden common cause can be imagined behind any experiment, and that skepticism of that kind "will essentially dismiss all results of scientific experimentation". [1] That is a reason about method, not a proof. Bell himself wrote that "these reasonable ideas about physical randomizers" might be wrong. Bell would listen to such a theory, but would not try to build one. [1]

Physicists haven't agreed. At a 2011 conference on the foundations of quantum mechanics, 33 people answered a poll, most of them physicists, and could tick more than one answer. On what the Bell results show, 64% chose "local realism is untenable", 36% chose "some notion of nonlocality" and 12% chose "action-at-a-distance". None of the listed answers was superdeterminism. It's a small, old sample from one meeting. [14]

## Where the simulation idea comes in

The [simulation hypothesis](phl-1-bostrom-multiverse.md) is the idea that our world, including us, is a computer simulation run by someone else. Bell results invite it for an easy-to-picture reason. In a computer, two objects far apart on the screen can be two entries in the same memory.

Tom Campbell and three co-authors make this case in a paper mainly about other experiments. They write that "notions of locality and distance defined within the simulation do not constrain the action space of the system performing the simulation". In plain words, updating two particles a meter apart or a light-year apart is the same amount of work for the computer. [18]

As a way out of Bell's theorem this is coherent. The simulation would be local on screen and not local underneath, which puts it on the first exit, next to Bohm. [18]

It also wouldn't be expensive for a single pair. In 2003 Ben Toner and Dave Bacon showed that the results for the most fully entangled pair can be copied exactly by hidden answers plus one bit (a single 0 or 1) sent from one side to the other. [15] That bit has to travel faster than light, which is allowed for a simulator's inner workings but not for anyone inside. [16] Less fully entangled pairs of the same kind can also be copied: a slightly longer message always works, one bit is enough for many of them, and computer searches give strong evidence that it's enough for the rest. [16]

Communication isn't the same as computing effort. A computer can reproduce the CHSH game's results without any high cost, so long as it isn't restricted to local rules. [17] For some much more elaborate Bell experiments, though, the resources a classical imitation needs can be made as large as you like by adding more possible questions. [17] Whether a computer could handle a whole universe is a [separate and harder question](agn-2-can-a-computer-simulate-physics.md).

## Why these tests can't tell us if we're simulated

The strongest point for the link is that Bell's theorem leaves room for it. A simulator that keeps one joint record for an entangled pair could produce exactly what the labs see.

The trouble is that ordinary quantum theory already predicts the same numbers, without saying anything about a computer. A simulator that matches the theory has only matched the theory, so the match can't count in its favor. Cheapness doesn't help either. An imitation being easy to build shows that it's possible, not that anyone built it.

To be tested, a version of the idea would need to say what it does differently. It might say what exactly is stored for each pair, what counts as a measurement that forces an update, and where the shared record would run short, so that correlations weakened beyond some distance or number of particles. The simulation case above specifies none of that, and the Bell tests give no hint of any such weakening at the distances tried.

A related test has been proposed, but for superdeterminism, not for simulation. Hossenfelder and Palmer suggest repeating measurements on particles prepared as identically as possible, using small, cold devices. If superdeterminism is right, the results should show patterns over time where quantum theory expects pure chance. The authors say how large the effect would be can't be worked out without a specific theory. [9]

Seeing such patterns would be big news about quantum theory. It still wouldn't show that a computer was behind them. A deterministic grid like 't Hooft's sounds like software, but a world that follows rules needs no one running it. [10]

## What's settled and what isn't

Three things are on firm ground. Entangled particles win the Bell game more often than any local plan can, in loophole-free experiments with electrons and with photons. [2, 3, 4] Quantum theory predicts this. [3] And the effect can't be used to send messages. [1]

What gives way is open, including whether quantum outcomes are [fixed in advance or created when measured](opn-8-contextuality-and-free-will.md). It could be locality, single outcomes, the independence of the questions, or our view of what quantum theory describes. "The universe isn't locally real" is a fair short version only if you read it as "no local explanation of the usual kind works", not as proof that nothing exists until you look. [1]

Experiments continue. A 2023 paper shows that some loophole-free tests can get by with a random sample of the possible questions, though in its example that still leaves too many to be practical. [17] A 2025 study models how a loophole-free test could be run between atoms tens of kilometers apart, though it describes a design, not a completed experiment. [20]

For the simulation hypothesis the link is weak. A simulator with a shared record is one possible story about why the correlations occur, alongside several others, and nothing measured so far favors it. That could change if someone wrote down a simulation that predicts a different result from quantum theory. Proposals that do try to [test the simulation idea](phy-12-tests.md) look elsewhere.

| Year | Who | What they did | What they found | Original or follow-up |
|---|---|---|---|---|
| 2003 | Toner and Bacon [15] | Theory: how to copy the quantum results for one kind of entangled pair | One bit of communication is enough | Original theory, extended in later work [16] |
| 2011 poll, published 2013 | Schlosshauer and others [14] | Asked 33 people at a conference on quantum foundations | 64% chose "local realism is untenable" | A single poll |
| 2015 | Hensen and others [3] | Electrons in diamond, 1.3 km apart | 196 of 245 rounds won, S = 2.42 ± 0.20 | Original loophole-free test |
| 2015 | Shalm and others [2] | Photon pairs, fast random choices | Local realism rejected | Separate loophole-free test, same year |
| 2015 | Giustina and others [4] | Photon pairs, very efficient detectors | Local realism rejected, very strongly | Separate loophole-free test, same year |
| 2017 | Handsteiner and others [7] | Questions set by starlight | Violation | Original starlight test |
| 2018 | BIG Bell Test [5] | Questions typed by about 100,000 people, 13 experiments | Results contradict local realism | Original crowd test |
| 2018 | Rauch and others [8] | Questions set by quasar light | Violation | Follow-up to the starlight test |
| 2026 | Vijayadharan and others [19] | Photons in fiber, 49 meters apart | S = 2.583 ± 0.002 | New test, detection loophole left open |

## Sources

Most of these papers were read in part, and the starlight, quasar and 2025 design papers only as short summaries. The 2026 Padua paper and the 2025 design study are recent and were read as preprints.
