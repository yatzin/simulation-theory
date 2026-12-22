---
id: phy-3
title: Do Bell tests show the universe isn't "locally real"?
covers: [phy-3]
updated: 2026-12-22
phenomenon: {rating: Established, reason: "Loophole-free tests since 2015 keep violating Bell inequalities, and the 2022 Nobel Prize went to the people who built the tests. What the violation says about reality is still argued."}
link: {rating: Weak, reason: "A simulator could produce these correlations from one shared state, but so can ordinary quantum theory. The idea makes no prediction that physics doesn't already make."}
art: {file: phy-3.svg, alt: "A horizontal scale from 2 to 2.83. A marker at 2 is the limit for local realism. Markers at 2.42 and 2.58 are two experiments. A marker at 2.83 is the most quantum theory allows.", caption: "The CHSH score. Any local-realist theory scores 2 or less. Two experiments and the quantum maximum are marked. Drawn by me from numbers in the papers, and 2.83 is 2 times the square root of 2, which is my own arithmetic."}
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

Yes, with one big condition. Bell tests show that no theory where every particle carries its answers in advance and nothing travels faster than light can match what we measure. Something in that list has to go. Physics hasn't agreed on which. [1, 2, 4]

Nothing is sent faster than light in these tests, so the popular line that "entangled particles talk to each other instantly" is wrong. Whether the universe could be a computer reading both ends from one shared memory is a fair question, but the tests don't ask it. [1]

## Verdict

The experiments are solid. Since 2015 at least three teams have run Bell tests with the main loopholes shut, and all three saw the violation. One of them puts the odds of local realism producing its data at no more than 3.74 × 10<sup>-31</sup>. [2, 3, 4] The 2022 Nobel Prize in Physics went to Aspect, Clauser and Zeilinger for this line of work. [6]

What the result means is not settled. In a 2013 poll of 33 people at a conference on the foundations of quantum mechanics, 64% said it shows "local realism is untenable" and 36% picked "some notion of nonlocality". People could tick more than one. [14]

For the simulation idea, my read is "Weak". A computer with one shared memory can reproduce the correlations. So can ordinary quantum theory, with no extra machinery. The simulation reading predicts nothing new here. [15, 18]

## The theory

### What Bell proved

Two particles are made together and sent far apart. Alice measures one and Bob measures the other. Each picks a setting for their measurement. Quantum theory says their results will be correlated in a way that depends on both settings.

In the 1960s John Bell asked whether the results could simply be fixed in advance, like two sealed envelopes written at the source. He proved that any such "local realist" story has a ceiling on how strongly the results can line up. Quantum theory predicts a score above that ceiling. [1, 6] The usual score is called CHSH. Local realism caps it at 2. [3]

The Stanford entry is careful about what "local realist" bundles together: a local-causality condition plus extra assumptions "usually thought of as mild side-assumptions". [1] Break any one and the proof fails.

### The loopholes, and how they were closed

An experiment that violates the ceiling can still be argued with. The main escape routes were these.

- Detection: if detectors miss most particles, the ones you do catch might be an unrepresentative sample.
- Locality: if the two sides are close enough, a slow signal could get from Alice to Bob before Bob measures.
- Freedom of choice: if the settings are not independent of the particles, the ceiling no longer holds.

In 2015 three groups closed the first two together. Hensen's team in Delft used electron spins 1.3 km apart and ran 245 trials, scoring S = 2.42 ± 0.20. Their probability for local realism producing that was p = 0.039, which is only moderately strong. [3] Shalm and colleagues at NIST used photons and reached p-values as small as 5.9 × 10<sup>-9</sup>. [2] Giustina's team in Vienna reached a p-value of at most 3.74 × 10<sup>-31</sup>, an 11.5 standard deviation effect. [4]

Shalm's abstract ends: "We therefore reject the hypothesis that local realism governs our experiment." [2]

### The freedom-of-choice tests

The third loophole is the odd one. In the BIG Bell Test of 30 November 2016, about 100,000 people played an online game that produced 97,347,490 binary choices. Those were sent to 12 labs on five continents, where 13 experiments used them to pick measurement settings. All of them saw correlations that "strongly contradict local realism". [5]

Earlier "cosmic Bell tests" drew the settings from light emitted by distant stars, and later by quasars whose light left billions of years ago. The quasar version reports a violation of 9.3 standard deviations, under stated assumptions. I read only the abstracts of both. [7, 8]

### What gives way

Bell's result is a menu, not a verdict. At least one of these must go.

- Locality: some influence links the two ends, though it can't carry a message.
- Unique outcomes: every outcome happens, in different branches (many worlds).
- Independence of settings and particles: the settings and the particles share a hidden past (superdeterminism).
- A different view of what quantum theory is about at all (QBism).

The Stanford entry says that accepting the violation "requires rejection of the conjunction" of the assumptions behind the proof. [1]

## In plain words

Two people each get a sealed envelope from the same stranger, and open it far apart. Whenever they happen to open the same question, the answers agree. That's easy to explain: the stranger wrote matching answers beforehand.

Now suppose each person is free to choose which of three questions to ask, and the answers match more often than any pre-written set of envelopes could allow. That's the Bell result. Pre-written answers don't work.

The picture breaks in two places. Nobody can use the match to send a message, because each side on its own sees only a coin toss. And the envelope story assumes the stranger doesn't know which questions you'll pick. That one assumption is where superdeterminism pushes back.

## Evidence for

The case, as supporters of the shared-state reading would put it, has three parts. The first is about the physics and the other two are about the simulation link.

### The violation is real and the loopholes are shut

Every serious test since 2015 agrees. The three 2015 experiments used different particles (electron spins and photons) in different labs, and each saw a violation. [2, 3, 4] A 2026 test in Padua with time-bin photons reports S = 2.583 ± 0.002, "over 265 standard deviations" above the local-realist bound, with the locality, freedom-of-choice and postselection loopholes closed at a separation of only 49 m. [19] The BIG Bell Test then fed in human choices at scale. [5]

This supports "the universe isn't locally real". It doesn't touch the simulation question.

### One shared state would explain the match without strain

Campbell and co-authors argue for the simulation reading. Their line is that "notions of locality and distance defined within the simulation do not constrain the action space of the system performing the simulation". [18] A machine updating a spin here and a spin a light-year away does the same work either way.

That's the supporters' strongest framing. Distance is a feature of the picture, and the update rule doesn't care about it. The Stanford entry says Bell's result requires giving up a local-causality condition, or one of its side-assumptions. [1] A shared back end gives up locality in the engine and keeps it on screen. That sentence is my paraphrase, not the paper's.

### Faking Bell correlations is cheap

Toner and Bacon showed in 2003 that exact simulation of the standard case is possible using "local hidden variables augmented by just one bit of classical communication". [15] A 2023 review says the cost "is finite", because you only need to reproduce the statistics, not the whole state space, and that follow-up work brought non-maximally entangled states close to one bit too. [16] So a simulator wouldn't pay much to fake this.

A separate point from the same line of work: the cost of faking Bell correlations by communication is a different quantity from computing time. [17]

## Evidence against

### No message goes through, so nothing "travels"

The correlations show up only when Alice's and Bob's records are put side by side. Each side alone sees random results. The Stanford entry notes that de Broglie-Bohm theory breaks one of the Bell conditions "but does not permit superluminal signalling". [1] If nothing moves, there's no hidden speed limit to explain with a back end.

### Bell leaves several exits open, and the simulation is only one

Bohmian mechanics takes the exit through locality. The Stanford entry says Bell "showed that any hidden-variables formulation of quantum mechanics must be nonlocal, as, indeed, Bohmian mechanics is". [11]

Many worlds takes the exit through unique outcomes. The Stanford entry says Bell’s argument "cannot get off the ground in the MWI framework" because the theorem needs a single outcome, though it adds that this is being argued again in a 2026 essay collection. [12]

QBism takes the exit through what physics is about. The Stanford entry says QBists "use their view of measurement-as-experience to reject any such non-local influences". [13]

Superdeterminism takes the exit through the settings. Hossenfelder and Palmer say the cosmic tests, and others like them, can only rule out that the correlations were caused locally by events in the distant past. On the human-choice test they write: "one cannot prove freedom of choice by assuming freedom of choice." [9] That's a point against reading the BIG Bell Test as the last word, and it comes from a believer in superdeterminism.

### A simulation adds nothing the physics lacks

My reasoning, not a sourced claim. Quantum theory already gives the correlations, to the digit, with no hidden machinery. A simulator that reproduces them has done no more than match the theory. The simulation story would count as support only if it predicted something else, such as a limit on how far the correlations reach, and no one has said what that would be.

### The cost argument cuts both ways

A cheap fake is also what you'd get from many other routes, so the low cost of Toner and Bacon's protocol says nothing in favour of a simulator. [15] And the one bit they need is a bit of superluminal signalling, which a simulation would have to allow between the two ends. That is my reading of their setup. [15, 16]

### The skeptic's own warning about the test

The Shimony-Horne-Clauser reply to the superdeterminism worry, quoted in the Stanford entry, is that this kind of skepticism "will essentially dismiss all results of scientific experimentation". [1] That's the standard reason most physicists don't take superdeterminism up. It isn't a proof.

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Hensen and others [3] | 2015 | Electron spins in diamond, 1.3 km apart | 245 trials | S = 2.42 ± 0.20, p = 0.039 | Yes, by [2] and [4] with photons |
| Shalm and others [2] | 2015 | Entangled photons, fast random settings | Not recorded here | p-values as small as 5.9 × 10<sup>-9</sup> | Yes, by [4] |
| Giustina and others [4] | 2015 | Entangled photons, superconducting detectors | Not recorded here | p at most 3.74 × 10<sup>-31</sup>, 11.5 standard deviations | Yes, by [2] |
| Handsteiner and others [7] | 2017 | Settings drawn from Milky Way stars | Abstract only | Violation, with settings chosen far in the past | Followed by [8] |
| Rauch and others [8] | 2018 | Settings from the wavelength of quasar light | Abstract only | Violation of 9.3 standard deviations, under stated assumptions | Same group as [7] |
| BIG Bell Test [5] | 2018 | Human-chosen settings sent to 12 labs | About 100,000 people, 97,347,490 choices | Correlations "strongly contradict local realism" | Many labs at once |
| Vijayadharan and others [19] | 2026 | Time-bin photons in fibre, 49 m apart | One setup | S = 2.583 ± 0.002, three loopholes closed | One group so far |
| Toner and Bacon [15] | 2003 | Theory: simulate the singlet case | Not an experiment | One bit of communication is enough | Extended by [16] |
| Schlosshauer and others [14] | 2013 | Poll on foundations of quantum mechanics | 33 people | 64% "local realism is untenable" | Not repeated that I found |

Nothing in the table tests a simulation. It lists the physics a simulation would have to reproduce.

## What people get wrong

### "Entangled particles send signals faster than light"

They don't. The Stanford entry makes the distinction between breaking a locality condition and allowing signalling, and Bohmian mechanics is its example of a theory that does the first and not the second. [1] You can't use the correlation to send a message.

### "Bell proved there are no hidden variables"

The 2022 Nobel press release says Clauser's results mean quantum mechanics "cannot be replaced by a theory that uses hidden variables". [6] That sentence skips a word. Bell ruled out local hidden variables. Bohm's theory is a hidden-variable theory and it survives, at the price of non-locality. [11]

### "Physicists agree the universe is non-local"

The 2013 poll doesn't show that. 64% chose "local realism is untenable", but only 36% chose "some notion of nonlocality", and 12% chose "action-at-a-distance". The poll was 33 people, mostly physicists, and had no superdeterminism option that I saw. [14]

### "Human free will closes the last loophole"

It narrows it. The BIG Bell Test used human choices because physical random number generators could in principle be predicted. [5] Hossenfelder and Palmer reply that no experiment can tell you which assumption in the proof failed. [9]

### "Many worlds means no non-locality, so the case is closed"

The Stanford entry says that claim is again under dispute in a 2026 essay collection. Some authors argue many worlds does have a form of non-locality. Others say local descriptions can't be changed by remote actions. [12]

## People and story

John Bell published his result in 1964. The Nobel press release credits Clauser with turning it into a practical experiment, Aspect with switching the settings after the pair had left the source, and Zeilinger with using entangled states to build the field now called quantum information. [6]

Bell himself left a door open. In a passage quoted in the Stanford entry, he wrote "Of course it might be that these reasonable ideas about physical randomizers are just wrong". [1] That is the opening superdeterminism uses.

Gerard 't Hooft, a Nobel laureate, has argued that a deterministic, classical cellular automaton could underlie quantum mechanics. His book says "the usual objections voiced against the notion of 'superdeterminism' can be overcome, at least in principle". [10] A cellular automaton is a grid of cells updated by rules, which is the closest anyone in the physics literature comes to a simulation picture of this topic. I haven't seen 't Hooft call it a simulation.

Sabine Hossenfelder and Tim Palmer's 2020 paper makes the case for superdeterminism most directly. They say it "is typically discarded swiftly" and that Bell tests can't settle the matter. [9]

Tom Campbell and co-authors added the simulation angle in 2017, in a paper whose main claim is an unrelated proposed test. The Bell section is a short paragraph. [18]

## Existing media

I haven't watched or read any of this. The list is from memory and I haven't checked it against the videos or books.

- John Bell's collected papers, *Speakable and Unspeakable in Quantum Mechanics*, is the primary source for the whole story.
- Popular books on the history of the Bell result, including Adam Becker's *What Is Real?* and George Musser's *Spooky Action at a Distance*. I believe both cover the Aspect and Clauser experiments, but I haven't checked.
- The 2022 Nobel announcement and lectures. I read the press release only. [6]
- Many YouTube explainers on Bell's theorem and "spooky action". I believe most stop at "the particles are connected" and skip the three exits.
- Sabine Hossenfelder has made videos arguing for superdeterminism. I haven't watched them. I read her 2020 paper with Palmer instead. [9]

Overdone: "Einstein was proved wrong, so the universe is spooky". Not covered in anything I came across: the loophole list and why the freedom-of-choice one is the odd one out. [1, 5]

## What would prove it wrong

The claim "the universe is not locally real" can be shown wrong only by a loophole nobody has shut. The claim "a simulator's shared state explains it" has no test of its own.

### Already tried

- Detection and locality loopholes, closed together in 2015 by three teams. [2, 3, 4]
- Settings from distant stars and quasars, which rule out a local cause for the correlations in the recent past. [7, 8, 9]
- Settings from about 100,000 humans, which rule out some hidden links between the experimenter's choice and the particles. [5]
- A 2026 test that closes the locality, freedom-of-choice and postselection loopholes at 49 m. [19]

### Could still be done

- Hossenfelder and Palmer propose repeating measurements on states prepared as identically as possible, with small, cold devices. If superdeterminism is true, outcomes should show time-correlations instead of following the Born rule. They say the size of the effect can't be predicted without a particular theory. [9]
- Longer-distance device-independent tests. A December 2025 proposal for atomic states in cavities is a design study, and I read only the abstract. [20]
- Tests built to need fewer settings. A 2023 paper shows some loophole-free tests can use a random subset of the settings. [17]

### Could any of them say yes?

Not to a simulation. Any result in any of these tests would be explained by quantum theory or one of its rivals, without a simulator. That's my reading. The only way the simulation idea gets a test is if someone writes down what a simulator would do differently, for example a distance beyond which the correlation shrinks. No such proposal turned up. [18]

## Rabbit holes

- Is "one bit of communication" a cost a simulator would pay, or just an accounting trick? Toner and Bacon's protocol needs signalling that physics forbids. [15, 16]
- 't Hooft's cellular automaton is a deterministic, computer-like model that accepts superdeterminism. Does a simulation in the usual sense have to be superdeterministic? That's my question, and I didn't find a paper that answers it. [10]
- The many-worlds locality debate, which the Stanford entry says is live again in 2026. [12]
- Related pages: [Does looking at something change it?](phy-1-double-slit.md) and [Could we test whether we're in a simulation?](phy-12-tests.md).
- For your hypotheses: a "few main LLMs behind everything" back end would give non-local coordination for free. Physics gives no help in telling that from plain quantum theory. That reading is mine. See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md).

## Content kit

### 60-second script

Do Bell tests show the universe isn't "locally real"?

Imagine two sealed envelopes with matching answers written at the source. Bell proved that if that's how the world works, there's a ceiling on how well distant measurements can agree. [1]

In 2015 three labs measured past the ceiling with the loopholes shut. One got a probability of 3.74 times ten to the minus 31. [4] In 2018 about 100,000 people picked the settings with a video game. [5]

So something goes. Maybe locality, maybe unique outcomes, maybe the settings were never free. Physicists still disagree. In a 2013 poll of 33, 64% said local realism is untenable. [14]

Does that mean a simulation? It doesn't. Nothing is sent faster than light. And plain quantum theory already makes the same prediction, with no simulator needed.

What would a simulation need to do differently?

### Slide outline

1. Title and the CHSH scale picture
2. Two sealed envelopes
3. Bell's ceiling of 2
4. The three loopholes
5. 2015: three labs, one result
6. 2018: 100,000 players choose the settings
7. 2022 Nobel
8. Four exits: Bohm, many worlds, superdeterminism, QBism
9. The simulation link, for and against
10. What nobody has tested

### Short quotes

> "We therefore reject the hypothesis that local realism governs our experiment." [2]

> "strongly contradict local realism" [5]

> "one cannot prove freedom of choice by assuming freedom of choice." [9]

> "local hidden variables augmented by just one bit of classical communication" [15]

> "notions of locality and distance defined within the simulation do not constrain the action space of the system performing the simulation" [18]

### Visual ideas

- The CHSH scale at the top: 2 for local realism, the experiments, and the quantum maximum. I drew it from numbers in the papers, so there's no licence to check.
- Two sealed envelopes, drawn. Needs drawing.
- A menu with four exits (Bohm, many worlds, superdeterminism, QBism), drawn. Needs drawing.
- Photos and figures from the papers belong to their authors.

## Sources and gaps

What I couldn't find, open or settle:

- The direct PDF of the Rauch quasar paper failed to open (a PDF read error). I used the arXiv abstract page only, so its p-value and details are unchecked. [8]
- I read only parts of most papers: the abstracts, introductions, and the sections I cite. I didn't check the statistics. In the source list, `part` means exactly that.
- I didn't read Bell's 1964 paper, the Aspect or Clauser experiments, or the 2022 Nobel scientific background. The Nobel press release is the only source on those. [6]
- I didn't find a source that draws the "shared state" link in a refereed paper beyond Campbell and co-authors. A paper's main claim there is a different test, and I read only the Bell paragraph. [18]
- I didn't find a large, recent poll of physicists. The 2013 poll had 33 people and no superdeterminism option that I saw. [14]
- The 2026 Padua paper and the December 2025 proposal are recent preprints. The first I read in part, the second in abstract only. I didn't check whether either has been peer-reviewed. [19, 20]
- Newer experimental work from 2024 to 2026 beyond those two, including any test aimed at superdeterminism, I did not find in my searches.
- The media list is from memory and unwatched.
