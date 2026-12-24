---
id: opn-8
title: Are quantum outcomes fixed in advance, or created when we measure?
covers: [opn-8, opn-11]
updated: 2026-12-22
phenomenon: {rating: Contested, reason: "The theorems and experiments are Established: no simple pre-set values, and random bits certified by loophole-free Bell tests. What that means for 'created at measurement' depends on assumptions and on which reading of quantum theory you pick."}
link: {rating: Weak, reason: "A simulator could produce outcomes on demand and supply the randomness, but ordinary quantum theory says the same with no simulator, and no finite test can tell a seeded generator from true randomness."}
art: {file: opn-8.svg, alt: "On the left, three perpendicular lines from one point, labelled 1, 0 and 1. On the right, a swirl of 33 dots. The captions say any three perpendicular directions give 1, 0, 1 and that no fixed list of 0s and 1s fits all 33 directions.", caption: "The Kochen-Specker puzzle. For a spin-1 particle, the squared spin along any three perpendicular directions comes out as 1, 0, 1 in some order. A fixed 0 or 1 for each of Peres's 33 directions can't obey that rule everywhere. Drawn by me; the dot positions are decoration, not the real directions."}
sources:
  1: {title: "The Kochen-Specker Theorem", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/kochen-specker/", read: part}
  2: {title: "The Strong Free Will Theorem", who: "John Conway and Simon Kochen, Notices of the AMS (arXiv copy)", year: 2008, url: "https://arxiv.org/pdf/0807.3286", read: full}
  3: {title: "What Does the Free Will Theorem Actually Prove?", who: "Sheldon Goldstein, Daniel Tausk, Roderich Tumulka and Nino Zanghi", year: 2009, url: "https://arxiv.org/pdf/0905.4641", read: full}
  4: {title: "Free will theorem", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Free_will_theorem", read: part}
  5: {title: "An Introduction to QBism with an Application to the Locality of Quantum Mechanics", who: "Christopher Fuchs, N. David Mermin and Ruediger Schack", year: 2013, url: "https://arxiv.org/pdf/1311.5253", read: part}
  6: {title: "Quantum-Bayesian and Pragmatist Views of Quantum Theory", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/quantum-bayesian/", read: part}
  7: {title: "Certified randomness in quantum physics", who: "Antonio Acin and Lluis Masanes", year: 2017, url: "https://arxiv.org/pdf/1708.00265", read: part}
  8: {title: "Random Numbers Certified by Bell's Theorem (abstract page)", who: "Stefano Pironio and others", year: 2010, url: "https://arxiv.org/abs/0911.3427", read: abstract}
  9: {title: "Experimentally Generated Randomness Certified by the Impossibility of Superluminal Signals (abstract page)", who: "Peter Bierhorst and others", year: 2018, url: "https://arxiv.org/abs/1803.06219", read: abstract}
  10: {title: "Certified randomness using a trapped-ion quantum processor (abstract page)", who: "Minzhao Liu and others", year: 2025, url: "https://arxiv.org/abs/2503.20498", read: abstract}
  11: {title: "No extension of quantum theory can have improved predictive power (abstract page)", who: "Roger Colbeck and Renato Renner", year: 2010, url: "https://arxiv.org/abs/1005.5173", read: abstract}
  12: {title: "State-independent experimental test of quantum contextuality (abstract page)", who: "Gerhard Kirchmair and others", year: 2009, url: "https://arxiv.org/abs/0904.1655", read: abstract}
  13: {title: "A Snapshot of Foundational Attitudes Toward Quantum Mechanics", who: "Maximilian Schlosshauer, Johannes Kofler and Anton Zeilinger", year: 2013, url: "https://arxiv.org/pdf/1301.1069", read: part}
  14: {title: "Challenging local realism with human choices", who: The BIG Bell Test Collaboration, year: 2018, url: "https://arxiv.org/pdf/1805.04431", read: abstract}
  15: {title: "Rethinking Superdeterminism", who: "Sabine Hossenfelder and Tim Palmer", year: 2020, url: "https://arxiv.org/pdf/1912.06462", read: part}
  16: {title: "Bohmian Mechanics", who: Stanford Encyclopedia of Philosophy, url: "https://plato.stanford.edu/entries/qm-bohm/", read: part}
  17: {title: "A Private View of Quantum Reality (interview with Christopher Fuchs)", who: "Amanda Gefter, Quanta Magazine", year: 2015, url: "https://www.quantamagazine.org/quantum-bayesianism-explained-by-its-founder-20150604/", read: part}
---
## Hook

Partly fixed, partly not, and it depends on what you assume. Quantum theory rules out the simple picture where a measurement just reads a value the particle already carried. [1] What replaces that picture is still argued over. [13]

A simulator could hand out outcomes on demand and supply the dice. But ordinary quantum theory says the same thing with no simulator, and no finite test can tell a seeded random-number generator from the real thing. [7]

## Verdict

The results are solid. The Kochen-Specker theorem is a piece of mathematics, and an ion-trap experiment has tested its consequences without the usual detection loophole. [1, 12] A loophole-free Bell test has produced 1,024 random bits that no theory banning faster-than-light signals could have predicted, provided the experimenters' settings were chosen independently. [9]

The step from those results to "outcomes are created at measurement" is where it turns into interpretation. Every theorem here carries a condition. Kochen-Specker needs values that don't depend on what else is measured. Bohmian mechanics drops that condition and stays deterministic. [1, 16] The free will theorem needs experimenters' choices to be free, and a 2009 reply argued it doesn't exclude randomness the way its authors claimed. [2, 3]

In a 2013 poll of 33 people at a foundations conference, nobody picked "hidden determinism" and 9% picked "randomness is only apparent". Nobody voted for de Broglie-Bohm either. It's a small, unrepresentative sample. [13]

The simulation link is Weak. My reasoning: a computer can generate outcomes when asked, but that's a restatement of the interpretation, not a prediction. The one thing a simulator would add is a random-number source, and the physics literature says randomness can't be certified from nothing. [7]

## The theory

### Contextuality

Suppose every measurable quantity of a particle has a definite value all the time, and a measurement reveals it. The Kochen-Specker (KS) theorem says that, taken together with one more innocent-looking assumption, this contradicts quantum theory. [1] The extra assumption is noncontextuality: a property has the same value however you end up measuring it, meaning whichever other compatible measurements are made alongside. [1]

Conway and Kochen give the cleanest case. For a spin-1 particle, measuring the squared spin along any three perpendicular directions always gives 1, 0, 1 in some order. A set of 33 directions chosen by Asher Peres can't be given a fixed 0 or 1 each so that every perpendicular triple obeys the rule. [2] The original 1967 proof used 117 directions, and Cabello and colleagues later cut it to 18 vectors in four dimensions. [1]

So if quantum theory is right, you must give up one of three things: that every quantity has a value, that values don't depend on context, or that properties map one-to-one onto the usual quantum measurements. [1] The popular summary is "measurement creates the value". The theorem itself says only that you can't have all three.

### QBism

QBism (from "quantum Bayesianism") takes the contextual road and goes further. Fuchs, Mermin and Schack say a quantum state is an agent's personal degrees of belief, and "a measurement does not, as the term unfortunately suggests, reveal a pre-existing state of affairs." [5] Collapse becomes an update of belief. [5] They conclude that reality differs from one agent to another, tied together by what agents tell each other, and that this removes "quantum nonlocality". [5]

### Randomness and the free will theorem

Device-independent randomness generation uses a Bell-test violation to certify that output bits are unpredictable, without trusting the hardware. [7] It assumes the settings are chosen independently of the devices and that the devices don't signal each other. [7]

The free will theorem (Conway and Kochen) takes the same ingredients plus relativity. If the experimenters' choices of measurement aren't a function of the past, the particle's response "is not determined by the entire previous history of the universe." [2] They add that quantum randomness doesn't help a deterministic story: random numbers "given in advance" would change nothing. [2] The name is provocative on purpose. They say particles have the same kind of freedom, which is a statement about indeterminism, not about choice. [2]

### The simulation version

The notes behind this page put it like this: outcomes that exist only relative to a measurement look like on-demand computation, and a simulator would need a random-number source whose seed could in principle be told apart from true randomness. I'll call that the on-demand story. I tested it against the sources below.

## In plain words

Picture a party where every guest sits at several overlapping tables of three. Each table must have exactly two guests wearing a "1" badge and one wearing "0". A guest's badge must be the same at every table. For a handful of guests you can do it. For the 33-direction set, you can't, however you hand out badges. [2]

That's the Kochen-Specker result. The badge-keeping picture, where each guest owns one badge for life, is exactly what has to go. Either badges don't exist before the table is set, or a guest's badge can change from table to table.

The picture breaks in three places. The theorem is about a mathematical structure of directions, and real experiments can only test a related inequality. [1] It says nothing about what makes a badge appear, or who. QBism's answer is the agent at the table. That's a reading laid over the theorem, and it isn't "consciousness creates reality" (see What people get wrong).

## Evidence for

The strongest case that outcomes aren't fixed in advance, and so could be produced on demand. It's strongest first, and none of it requires a simulator.

### No pre-set list of values fits

The KS theorem says certain sets of quantum observables "cannot consistently be assigned values at all" if values are fixed and don't depend on context. [1] Conway and Kochen use the 33-direction Peres set and prove it in a page of case-checking. [2] Because it's mathematics, there's nothing to replicate. What can be argued over is which premise to drop.

### The conflict has been tested

A theorem can't be run in a lab, but its consequences can. In 2009 a team using trapped ions reported a state-independent conflict with noncontextuality, in an experiment not subject to the detection loophole. [12] Single-particle tests (Huang and others, 2003) matched quantum predictions too, though Barrett and Kent doubted that such tests refute noncontextuality. [1]

### Bell tests produce random bits that could not have been pre-written

A Bell-test violation certifies that outputs are unpredictable without trusting the devices, because classical devices always satisfy the inequality. [7] The first demonstration, with two trapped ions one metre apart, made 42 random bits in about a month. [7, 8] A 2018 photonic experiment extracted 1,024 bits uniform to within 10<sup>-12</sup>, unpredictable to any physical theory that bars superluminal signalling and allows independent measurement choices. [9]

### No extension can predict better

Colbeck and Renner show that, assuming measurements can be chosen freely, no extension of quantum theory can give more information about future outcomes than quantum theory does. [11] That is a stronger claim than ruling out one family of hidden-variable models.

### Human choices didn't change the result

The BIG Bell Test collected about 100,000 volunteers' choices (97,347,490 binary choices) and sent them to 12 laboratories on five continents, where 13 experiments tested local realism. [14] The authors report strong disagreement with local realism and say settings independence is "in strong disagreement with causal determinism". [14] That second claim is theirs and rests on the same assumptions as the rest.

### A remote quantum computer can certify its own randomness

In 2025 a team used a 56-qubit trapped-ion machine, reached over the internet, to produce 71,313 certified bits of entropy. [10] The security argument is about computing effort, not Bell tests, so it's a different route to the same goal. [10]

## Evidence against

The simplest explanation is that the theorems rule out a narrow set of pictures and leave many readings standing.

### Deterministic theories survive, at a price

Bohmian mechanics is deterministic, and the Stanford entry says the KS theorem, Gleason's theorem and Bell's inequality "show that any hidden-variables formulation of quantum mechanics must be contextual". [16] So the choice is contextual hidden variables or something else, not "no hidden variables". [1, 16] Bohm's theory lets only some quantities, such as position, have definite values. [1]

### Finite precision

Meyer, Kent and Clifton argued that "real measurements have finite precision" and so can't tell a KS-uncolourable set of directions from a nearby colourable one. [1] The Stanford entry notes an obvious reply: the theorem is about possessed values, not measured ones. [1] This one matters for a simulation. A computer grid is a finite-precision world, so I'd expect the argument to be raised against any claim that a grid-based universe is ruled out. That's my reasoning, not a published claim I found.

### The free will theorem proves less than advertised

Goldstein and colleagues read Conway and Kochen's proof as covering deterministic models only. [3] Conway and Kochen argued that adding randomness "given in advance" changes nothing. [2] The reply says that conversion breaks the MIN axiom, and gives stochastic models that satisfy all three axioms. [3] For deterministic models, they say, the conclusion isn't new, because Bell's 1964 result already forces such models to break parameter independence. [3] Conway and Kochen's own text admits that "a determined determinist could maintain" the choice of generator was fixed from the start. [2]

### Randomness can't be certified from nothing

Acin and Masanes: "the generation of randomness from scratch is impossible", because an unfalsifiable super-deterministic model can't be excluded. [7] Bell certification needs some initial randomness for the settings. [7] Statistical tests don't help: it's "impossible to certify with finite computational power that a given sequence is random". [7] Their "memory-stick attack" has a supplier sell a pre-made list of random numbers that passes every test. [7]

### Superdeterminism is still on the table

Hossenfelder and Palmer define a superdeterministic theory as one that violates Statistical Independence, meaning that hidden variables are correlated with measurement settings. [15] They argue the usual objections borrow intuition from classical physics. [15] I'd say this is the nearest published cousin of a simulation, since one program computes settings and outcomes together. The authors don't claim that link.

### QBism is a minority view with limited ambitions

Only 6% of the 33 respondents in the 2013 poll chose Quantum Bayesianism, against 42% for Copenhagen. [13] The Stanford entry says that on QBism "quantum theory has few if any direct implications for the nature of physical reality." [6] So the outcome-creation slogan is about an agent's experience, not about a machine making outcomes.

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Kochen and Specker [1] | 1967 | Mathematical proof | Original set of 117 directions | No value assignment obeys the rules if values are fixed and context-free | Not applicable; later proofs use 33 and 18 vectors [1] |
| Conway and Kochen; Goldstein and others [2, 3] | 2008, 2009 | Proof from three axioms; published reply | Peres set of 33 directions | Particle response not a function of the past; reply says stochastic models escape | Disputed [3] |
| Huang and others [1] | 2003 | Single-particle test of a Cabello and Garcia-Alcaine scheme | Not given in the part I read | Matched quantum predictions | See Kirchmair row |
| Kirchmair and others [12] | 2009 | State-independent contextuality test on trapped ions | Not given in the abstract | Conflict with noncontextuality; no detection loophole | None found |
| Pironio and others [7, 8] | 2010 | Bell-certified randomness, two trapped ions at 1 m | 42 bits in about a month | Randomness certified without trusting the devices | Later repeated at larger scale [9] |
| Colbeck and Renner [11] | 2010 | Theorem | Not applicable | No extension of quantum theory predicts better | Not applicable |
| Schlosshauer, Kofler and Zeilinger [13] | 2013 | Questionnaire at a foundations conference | 33 people | 9% "randomness only apparent", 0% "hidden determinism", 6% for QBism | Not applicable; not representative |
| Bierhorst and others [9] | 2018 | Loophole-free photonic Bell test | 1,024 bits extracted | Uniform to within 10<sup>-12</sup> under no-signalling and free choice | Pironio's idea, bigger |
| BIG Bell Test [14] | 2018 | Settings chosen by human volunteers | About 100,000 people; 13 experiments in 12 labs | Local realism rejected | Multiple labs and systems |
| Liu and others [10] | 2025 | Certified randomness from a 56-qubit machine | 71,313 bits | Certified under a restricted adversary and extra assumptions | None found |

## What people get wrong

The popular version on the left, and what the sources I opened say.

| The claim | What the source shows | Source |
|---|---|---|
| "Quantum physics proves outcomes are random, not fixed." | It proves they can't come from simple pre-set values that ignore context. Bohmian mechanics is deterministic, matches the predictions and is contextual. | Stanford KS [1]; Stanford Bohmian [16] |
| "QBism says consciousness creates reality." | QBism says an outcome is created for the agent when it enters that agent's experience, and its notion of agent covers "agents other than individual, conscious humans". The Stanford entry says the view has few direct implications for physical reality. | Fuchs and others [5]; Stanford QBism [6] |
| "The free will theorem proves particles and people have free will." | It says that if the experimenter's choice isn't a function of the past, neither is the response. The authors' own sense of "free" is indeterminism. | Conway and Kochen [2] |
| "The free will theorem rules out all randomness-based theories." | The reply says it only excludes deterministic ones, and gives stochastic models that satisfy the same axioms. | Goldstein and others [3] |
| "Bell-certified randomness is proven random." | It's certified under assumptions: independent settings, no signalling and the validity of the model. Without initial randomness it can't start. | Acin and Masanes [7] |
| "A quantum random number generator proves nature isn't a computer." | Statistical tests can't separate true from pseudo-random output, and a pre-made list of random numbers passes every test. | Acin and Masanes [7] |
| "A simulation would run on a seeded random generator, which could be spotted." | I found no source that has worked out a test. A finite sample can't certify true randomness, and a simulator could use an outside random source. | [7]; my reasoning |
| "QBism is where physics is heading." | In the one poll I read, 6% of 33 people chose it. | Schlosshauer and others [13] |

## People and story

Simon Kochen and Ernst Specker published their theorem in 1967. [1] It answered a long argument that began with von Neumann's 1932 claim that hidden variables were impossible. John Bell criticised that claim in 1966 and traced the flaw to a hidden assumption of noncontextuality. [1] Asher Peres later found the 33-direction proof that most write-ups now use. [1, 2]

Kochen also co-wrote the free will theorem with John Conway, first published in 2006 and strengthened in 2008 and 2009. [2, 4] Wikipedia says Kochen gave a simpler proof in 2022 that no longer depends on a choice of reference frame. [4] I didn't open that proof. Roderich Tumulka had already argued that the theorem doesn't apply to his relativistic collapse theory. Conway and Kochen answered in an appendix, and Goldstein, Tausk, Tumulka and Zanghi published a separate reply in 2009. [2, 3]

QBism began as a collaboration between Carlton Caves, Christopher Fuchs and Ruediger Schack around 2000, and Caves no longer counts as a QBist. [6] Fuchs is described as its developer and main proponent, and puts the idea as "a law of thought". [17] N. David Mermin joined the circle and co-wrote the 2013 introduction. [5] A common first reaction is that QBism is solipsism, and the Stanford entry gives Mermin's reply: your experience of other people leads to the hypothesis that they have private experience too. [6]

## Existing media

I haven't watched or listened to any video or podcast. What I know about the one piece I opened comes from reading it, and none of it is evidence.

Quanta Magazine's 2015 interview "A Private View of Quantum Reality" has Christopher Fuchs explaining QBism to Amanda Gefter. [17] It presents the wave function as a reflection of the observer's beliefs and treats collapse as an update, and it sets QBism against Copenhagen and many-worlds. [17] I read part of it and didn't check it against Fuchs's own papers beyond [5].

Overdone, in my view: "the universe only exists when you look at it", which none of the theorems here say. What I couldn't find in what I opened is a plain-English piece that lines up the free will theorem with the Goldstein reply, or one that explains why Bell-certified randomness still needs some randomness to start. I haven't searched video sites.

## What would prove it wrong

### Already tried

- Test whether quantum predictions conflict with noncontextuality in an experiment that closes the detection loophole. Done with trapped ions in 2009. [12]
- Run Bell tests with the settings chosen by people instead of machines. About 100,000 people, 12 labs. [14]
- Extract random bits under the weakest assumptions available. 1,024 bits in 2018. [9]
- Look for a no-signalling extension of quantum theory that predicts better. Colbeck and Renner prove there's none, assuming free choice of measurements. [11]

### Not yet run

- A test that tells a seeded generator from true randomness using a finite sample. Acin and Masanes say this can't be done with statistics. [7] So no experiment of this kind will do it, and I'd drop the "spot the seed" idea unless someone finds a Bell-test version. My reasoning, from [7].
- A contextuality test with the finite-precision loophole closed. The Stanford entry says Meyer, Kent and Clifton's argument is disputed, and I found no experiment that settles it. [1]
- A Bell test where the settings come from a source that can't be correlated with the particles, such as light from distant quasars. These exist, and [PHY-3](phy-3-bell-tests.md) covers them, so I don't repeat them here.
- A simulation-specific prediction: something a simulator would do that quantum theory doesn't. I found none in the sources, and the notes behind this page list none.

## Rabbit holes

- Does a simulator need non-local bookkeeping? My speculation: a single program that holds both particles' states and sees both experimenters' settings can produce the Bell-test correlations without any signal between the "ends". [PHY-3](phy-3-bell-tests.md) covers that, and [PHY-4](phy-4-speed-of-light.md) covers what the no-signalling assumption leans on. I haven't checked this against a published argument.
- Superdeterminism says settings and hidden variables are correlated. [15] Bell's own example sets the measurement by a pseudo-random generator and calls any link to the particle's hidden variables implausible. [15] A simulator that computes both would make that link literal. It's a thought experiment of mine, and [15] doesn't make it.
- Bohmian mechanics gets its randomness from initial conditions distributed as |ψ|<sup>2</sup>, the "quantum equilibrium" hypothesis. [16] Its predictions match orthodox theory as long as that holds. [16] It's the nearest published analogue I know of to a "seeded" world, which is my comparison.
- The 2025 certified-randomness result relies on the assumption that the adversary has limited computing power. [10] A simulator with far more computing power than ours isn't such an adversary. My reasoning, from [10].
- Does QBism's agent have to be conscious? The Stanford entry says its notions of experience and agency cover agents other than individual conscious humans, and that some critics press QBists to define "agent". [6] That bears on [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md), where each agent has its own state. The link is my speculation.
- Which measurement counts? [PHY-1](phy-1-double-slit.md) covers the double slit and what "observation" does and doesn't mean.

## Content kit

### 60-second script

Are quantum outcomes already decided, or made when you measure?

In 1967 Kochen and Specker proved something awkward. [1] Give a particle a fixed list of answers, and there's a set of directions where the list can't obey quantum rules. A later version needs just 33. [2] Something has to go. Either the answers don't exist beforehand, or they change with how you measure.

That's all the theorem says. One camp, called Bohmian, keeps definite answers and accepts the context-dependence. [16] Another, QBism, says an outcome is created for the agent who gets it. [5] In a small poll of 33 experts, 6% picked QBism. [13]

Randomness is the second half. Bell tests can certify random bits without trusting the hardware. [7] One got 1,024 of them. [9] But you can't certify randomness from nothing. [7]

Could a simulation fake all this? It could. So can plain quantum theory. Nothing here needs a simulator.

### Slide outline

1. Title over the dots-and-axes picture
2. The 1, 0, 1 rule for spin-1 particles [2]
3. 33 directions, no fixed list [1, 2]
4. Three ways out of the theorem [1]
5. Bohm: deterministic and contextual [16]
6. QBism: outcomes made for the agent [5]
7. The 2009 ion experiment [12]
8. Certified random bits: 42, then 1,024 [7, 9]
9. The free will theorem and the reply [2, 3]
10. Why randomness can't be certified from scratch [7]
11. The 33-person poll [13]
12. Rating: Contested, simulation link Weak

### Short quotes

Each is matched against its source by the page checker.

> "certain sets of QM observables cannot consistently be assigned values at all" [1]

> "any hidden-variables formulation of quantum mechanics must be contextual" [16]

> "A measurement does not, as the term unfortunately suggests, reveal a pre-existing state of affairs." [5]

> "quantum theory has few if any direct implications for the nature of physical reality" [6]

> "is not determined by the entire previous history of the universe" [2]

> "it will plainly make no difference to let them be given in advance" [2]

> "letting the randomness be given in advance makes a big difference for the purpose at hand" [3]

> "the generation of randomness from scratch is impossible" [7]

> "impossible to certify with finite computational power that a given sequence is random" [7]

> "is a law of thought" [17]

### Visual ideas

- The dots-and-axes picture at the top. Drawn for this project, so it's free to use.
- The party-badge analogy as a small diagram: tables of three, one guest who can't be given a badge. Needs drawing; uses [2].
- A ladder of assumptions: KS needs noncontextuality, Bell tests need free choice, certified bits need no signalling. Needs drawing; uses [1, 7, 9].
- A bar chart of the 33-person poll on randomness. Needs drawing; uses [13].
- Journal figures and photos belong to their publishers. Ask before reusing.

## Sources and gaps

What I couldn't open or settle:

- Abstract-only sources: Pironio (2010), Bierhorst (2018), Liu (2025), Colbeck and Renner and Kirchmair were read as arXiv abstract pages. I haven't read their methods, error bars or the loopholes they list. The BIG Bell Test paper was read in the first page only, so its claim about "causal determinism" is quoted from the abstract.
- The Stanford KS entry is long and I read the background, the escape routes and the empirical-testing section. I didn't read the proof sketches. The Stanford QBism and Bohmian entries were read in parts.
- Wikipedia is used for the free will theorem's 2022 proof and axiom history. It cites papers I didn't open, including Kochen's 2017 and 2022 work.
- Conway and Kochen's 2006 original paper, Tumulka's comment and their reply were not opened. The 2008 paper and the Goldstein reply were read in full, and both are one side of a dispute.
- The Huang and others 2003 experiment is described only through the Stanford entry, so I don't have its sample size.
- The 2013 poll has 33 people from one conference and can't be called representative. I found no larger poll.
- Quantum equilibrium and Bohmian randomness are described from the Stanford entry only.
- The simulation reading and the "spot the seed" idea come from the notes for this page. I found no paper that argues them or tests them.
- The Quanta interview is the only article I name in the media section. I opened no film, video or podcast.
- Status for 2026: I found no certified-randomness or contextuality result newer than the 2025 paper. That could be a gap in my search.
