# phy-14 notes: Did a physicist find evidence of a simulation in the physics of information?

## Editorial change summary
The original opened on a verdict and used Landauer, entropy and the Bekenstein bound before explaining them, then spread each claim over six or seven sections. The rewrite runs in one line: erasing costs heat (and what was measured), the ceiling on information, the claim that a bit has mass, how to test it, objections, information entropy, the second law of infodynamics and its two examples, objections, the simulation and gravity step, a study table, conclusion. Added plain explanations of bit, physical entropy, Shannon entropy, the annihilation experiment and the gravity cell argument. New pictures: phy-14-hero, -erase, -entropy, -step-standard, -step-predicted, -film, -virus, -gravity. The old phy-14.svg is no longer used by the draft.

Added from already-cited sources: the virus values (Table I) and the authors' "carefully selected" wording [12]; the simulated magnets being set to forget fast [12]; Lairez's restriction to non-interacting systems [20]; "some speculative aspects" [11]; Hossenfelder's gravity-entropy point and Vopson's concession that the mass principle has no empirical validation [17]; the 2025 paper's "remains an open question" and its discrete-space assumption [16]; "the most effective data compression" [13].

## Research and accuracy flags
- **Most serious: "measured in four labs" overstated the evidence.** The original said the Landauer limit had been measured in four labs and that four experiments agree on its size [1-4]. Only Bérut [1] and Hong [2] measured the energy of erasing a bit against the limit. Yan [3] tests a quantum equality related to erasure. Aimet [4] does not erase a bit at all: it follows a mass quench and compares with field theory. The draft says so. The same overstatement is in topics/physics.md (PHY-14) and the old phy-14.svg, neither edited.
- The virus result is ten sequences chosen for rising mutation counts, a 0.04% change, not monotonic (months 3 to 7 rise). An unselected analysis would settle whether the trend holds.
- The gravity argument records four masses merged into one cell as a single 1, which seems to drop how much mass is there. No cited source raises this, so it is not in the article. A physicist could check it.
- The 2023 AIP Advances paper and the 2022 protocol were not opened; the protocol is described from [14] and [15].
- Hossenfelder's words come only from the transcript printed by the other party [17].
- The Hund's-rule counterexample rests on Hackaday [23]; the chemistry paper was not checked.
- Hong's result is "within 2 SDs"; Wikipedia [6] gives a 2016 laser-probe figure 44% above the minimum, apparently a different measurement. Not used.
- Front matter gives Crecraft [22] as 2024; the original body said 2025 (published 30 December 2024, in the 2025 volume). The draft says end of 2024.
- Arithmetic checked: bit mass at 300 K 3.19e-38 kg; 8e12 bits = 2.55e-25 kg; electron/bit = 2.86e7 ("roughly 29 million"; the original's 3.5 parts in 100 million agrees); infrared wavelength for 1.509 bits at 300 K about 46 micrometres ("about 50"); virus drop 0.000763/1.957 = 0.039%. [15] says an electron's information is 22 million times smaller than its mass; at 300 K with 1.509 bits it comes to about 19 million, so the temperature or inputs behind 22 million differ. Not used.

## Dropped or changed claims
- "Measured in four labs" / "four experiments agree": changed as above. This is the one material change in conclusion. The rating stays Contested.
- "Bekenstein limit ... a patch of space" now states the conditions (complete, isolated, weak self-gravity).
- "I found no counterexample published since": dropped, a search remark.
- Lloyd "used this kind of limit": softened to a related limit; [9] computes memory from thermal entropy, not from the Bekenstein formula.
- "He later calls information a fifth state of matter [14, 15]": the 2019 paper already floats it [11].
- "Norton is the strongest published case against": superlative dropped.
- "Vopson's cup of coffee ... with no one doing the compressing": now stated as reasoning about the description, not as Vopson's words.
- Crecraft "takes away the compression reading" (judgment): reworded to what the version does.
- "Tests of the Bekenstein bound where gravity is strong": removed as a test, since the bound is not stated for that regime; kept as a condition.
- "A physicist who writes and makes videos": reduced to "physicist".
- Review dates (2022 paper 23 May to 10 June; 2025 paper 12 February to 28 March [16]; reply received 28 May, accepted 29 May 2025 [17]) moved here; they invite an inference the sources don't support. The reply lists an Information Physics Institute affiliation [17]; the 2025 paper acknowledges its funding and crowdfunding [16].
- "No attempt to weigh stored information exists, and Vopson says it is out of reach [11, 15]": the article says no scale can detect it; "no attempt exists" is not in the sources.
- 2019 paper lists the author as "formerly known as Vopsaroiu" [11]; Senior Lecturer at Portsmouth [13]: moved here.
- Information catastrophe (20% yearly growth, more than half of Earth's mass in about 500 years [18]) and dark matter (about 10^93 bits, first estimate [11]): moved here as side material.
- Dropped as asides: Hossenfelder's "shouldn't have been published" (the article quotes "makes no sense at all") and that she found Verlinde's idea mathematically sound [17]; Vopson's citing of Wheeler's "it from bit" [12]; that the other critics published in other journals [20-22]; Inverted World setting the law against philosophy [24].
- Library analogy: dropped; the article explains the steps directly.
- "My rating" paragraph and first-person judgments: folded into the conclusion. Front-matter phenomenon reason reworded (Bekenstein "well supported by theory"; "Vopson and a co-author"; "no independent experimental test has turned up"). Title and ratings unchanged.

## Cold-reader assessment
Entropy is the hardest point: the article needs two kinds, physical and information. Readers may still blur them in the magnet example, where one falls while the other rises. The quantum experiments and Casini's "quantum field theory" are named more than explained. Lairez's argument is compressed and may need a second reading.

## Moved from the article
### Content kit
### 60-second script

Erasing a bit of memory costs heat. Rolf Landauer said so in 1961, and labs have now measured it: a bead in a trap, tiny magnets, a single ion, a cloud of cold atoms. [1, 2, 3, 4]

A physicist at Portsmouth, Melvin Vopson, took that further. If information has energy, he says, it has mass. A full hard drive should weigh a little more than an empty one, by about a quarter of a trillionth of a trillionth of a kilogram. [11] Nobody can weigh that. His proposed experiment looks for two infrared photons when an electron meets a positron. It hasn't been run. [14, 15]

His second claim is that information entropy only goes down. He showed it on a computer model of magnetic bits and on virus genomes. He says it looks like a simulation compressing its data. [12, 13]

Critics say the mass step doesn't follow, and that a bit has no mass of its own. [20, 21] The law has had one published reformulation and one video takedown. [17, 22]

Is a falling number a sign of a programmer? Or just a cup of coffee cooling down?

### Slide outline

1. Title over the three boxes
2. Landauer: forgetting costs heat
3. Four labs measured it
4. Bekenstein: a patch of space holds finite bits
5. Vopson step one: information has mass
6. The test nobody has run
7. Vopson step two: information entropy only falls
8. Why he links it to a simulation
9. What critics say
10. Viral headline against the paper's wording
11. Close: compression or cooling coffee?

### Short quotes

> "the mean dissipated heat saturates at the Landauer bound" [1]

> "consistent (within 2 SDs of experimental uncertainty) with the Landauer limit" [2]

> "cannot be associated to a corresponding variation in mass of the system" [20]

> "I proposed a possible experiment, but it remains untested today." [13]

### Visual ideas

- The three-box picture at the top. It's drawn for this page.
- A hard drive on a scale with a tiny weight beside it, labelled as imaginary. Needs drawing.
- A magnetic grid fading to grey over time, after Fig. 2 of the 2022 paper. That paper carries a CC BY licence, so the figure could be reused with credit. [12]
- Photos in news coverage belong to the publishers. [15]

Note: the script's "four labs" style wording ("labs have now measured it: a bead, magnets, a single ion, a cloud of cold atoms") and the slide "Four labs measured it" overstate [3, 4]; fix before use.

### Existing media
I haven't watched or listened to any of these.

- Vopson's article in The Conversation, republished by Portsmouth, is the best short version of his case. [13]
- Hossenfelder's May 2025 video on the gravity paper is the main public critique. I read it only as printed in Vopson's reply. [17]
- *Reality Reloaded: The Scientific Case for a Simulated Universe*, Vopson's book, appears in the 2025 paper's reference list. I haven't read it. [16]
- The In Vivo podcast episode with Vopson is linked from one write-up. [24]
- Hackaday's piece is a good sceptic's tour of the topic. [23]

Overdone: "physicist finds evidence for the Matrix". Little covered: the measured Landauer result in four labs, which is a good story on its own, and the Norton dispute over why it holds.

### Rabbit holes
- How much computing a universe-sized simulation would take. See [AGN-2](../topics/case-against.md#agn-2) and [AGN-8](../topics/case-against.md#agn-8).
- Tests that aren't about information: [Could we test whether we're in a simulation?](phy-12-tests.md) That page already carries Vopson's proposed annihilation experiment in its table.
- The argument that doesn't need physics: [Are we living in a simulation?](phl-1-bostrom-multiverse.md)
- Whether information is physical at all. Burgin and Mikkilineni say no, and the dispute is about meaning more than measurement. [21]
- Entropic gravity, the idea Vopson extends, comes from Erik Verlinde in 2011. Hossenfelder says she thought it mathematically sound. [17]
- Landauer in the real world: modern chips run at about a billion times the limit, so it matters mainly for the far future of computing. [6]
- For your two hypotheses: a falling information entropy says nothing about who or what does the thinking. I don't see a link to hypothesis A or B. That's my read.

### Source access notes
What I couldn't find, open or settle:

- The AIP Advances page for each Vopson paper returned an error (403). I read the 2022 paper from the Portsmouth repository, the 2019 paper from a Semantic Scholar copy and the 2025 paper from a copy on INSPIRE. [11, 12, 16]
- I couldn't open the 2023 paper "The second law of infodynamics and its implications for the simulated universe hypothesis" or the 2022 annihilation protocol. For the protocol I used AIP's news summary and a 2026 article. [14, 15]
- I read the Landauer, Hong, Yan and Aimet papers only in part, mostly their abstracts and introductions. I didn't check their error bars myself. The Nature 2012 version of Bérut's result wasn't opened, only the longer arXiv write-up. [1]
- Hossenfelder's video wasn't watched. I read its transcript as reprinted by Vopson, who is a party to the dispute. [17]
- I found no independent test of the infodynamics law, but a search can't prove none exists. Norton's 2025 paper isn't about Vopson. I cite it for the debate about Landauer. [5]
- I didn't verify the Hund's-rule objection against the chemistry paper. It comes from Hackaday. [23]
- I haven't checked whether IPI Letters and the Information Physics Institute are connected, or what review the letter received before acceptance in a day. [17]
- Nothing opened for an experiment to measure information mass in 2026, beyond the proposal write-up. [15]

## Sources moved here
  18: {title: "The Information Catastrophe", who: Melvin Vopson, year: 2020, url: "https://arxiv.org/pdf/2009.01937", read: part}

## QC pass
- Removed "no result had turned up by December 2026", which carried a citation [15] dated August 2026. It was a search finding; no run of the experiment was found as of December 2026.
- Replaced "she" and "her" for Hossenfelder with the name, per the pronoun rule.

## Final pass
- Spelling: 1 fix to US form.
