# phy-1 notes: Does looking at something change it?

## Editorial change summary
Original problems: the Hook and Verdict gave conclusions ("No", the eraser "doesn't" rewrite the past, simulation "Weak") before the double slit was explained. The eraser's sorting step was a single sentence. "Observer", decoherence, interpretations and the game-engine comparison were each introduced in one place and relied on elsewhere. Material sat in a fixed 14-section form, with the same points repeated across Theory, Evidence against, What people get wrong and What would prove it wrong.

New progression: hook (the puzzle) → stripes from single particles (waves, interference, wave function) → path recorded → what "observer" and "measurement" mean (decoherence, big-molecule experiments, measurement problem) → Wheeler's delayed choice (interferometer explained) → the eraser, step by step with the sorting step and a card analogy → four interpretations → does it take a mind (consciousness, Wigner's friend) → where the simulation idea comes in → case for → case against → tried and untried tests, with the studies table → what is established and what isn't → Sources.

Rewritten: everything. Explanations added: wave and interference basics, wave function, interferometer open/closed, visibility, kelvin, dalton, entanglement, measurement problem, what an "interpretation" is, Wigner's friend, why the eraser's raw pattern is smooth. Misconceptions (consciousness, eraser changes the past, universe waits, decoherence solved it, observers create reality) are folded into the sections where they arise. People and history (Bohr, Feynman, Scully, Tegmark, Musk) are placed where they teach.

Moved to this file: Existing media, Rabbit holes, Content kit, the gaps list from Sources and gaps.

### Revision 2 (2026-12-23)
Problems: the header picture showed the eraser result before the reader had met the double slit; the experiment came after the water analogy; several paragraphs packed multiple experiments; scaffolding and working remarks ("The next section explains why", "my read is", "The details are in the testing page") remained; the table was unordered.

Changes: new opening picture `docs/phy-1-hero.svg` (source, two-slit barrier, screen with dots forming stripes); `docs/phy-1.svg` moved into the eraser section with a lead-in sentence and reader caption. The first section now describes what scientists do (barrier, screen, one particle at a time, dots, stripes) and only then the pond analogy and the wave function; the pebble analogy follows the path-recording result and says where it breaks. The big-molecule experiments are one per paragraph. Entanglement is explained before the eraser; the conscious-person vs physical-record distinction is stated before the simulation section, which now opens with what the simulation analogy proposes. Interpretations and the consciousness question are merged under one heading. Table sorted oldest to newest with plain headings and an "Original or repeat?" column. Process language removed from the body (kept here as flags).

Headings now: What the double-slit experiment shows; What happens when the path is recorded; What physicists mean by "observer"; Choosing late: Wheeler's delayed-choice experiment; The quantum eraser; What physicists think is going on; What the simulation idea proposes; The case for the link; The case against the link; What has been tried, and what could be; What the experiments establish, and what they don't.

### Revision 3 (2026-12-23, developmental rewrite)
Problems found in revision 2, against the publisher's request: the double slit was told in a few lines, with no account of the dots building up or why stripes are unexpected; "a record" was asserted rather than explained (what is added, what is unchanged, why interference goes); decoherence appeared as a name and a quick gloss; the eraser's apparatus was misdescribed and its sorting step compressed; the simulation reasoning leaned on "no conscious observer is needed" as if that weakened every version, and the questions a simulation version must answer were absent.

Structure now: hook (the two outcomes in one sentence) → what the scientists build and see (barrier, screen, one at a time, dots random at first, stripes later, bullets would give two heaps; set-up picture) → why stripes point to waves (pond, wave function, where the pond fails) → what changes when the path is recorded (Situation A, Situation B, what changes and what doesn't, why a record kills the interference part of the odds, not a push) → what "observation" means (records, big molecules) → how a record spreads (decoherence, entanglement with the surroundings) and what decoherence doesn't settle (measurement problem) → Wheeler's delayed choice → entanglement and the quantum eraser (set-up, four-step result, picture, no message to the past, card analogy last) → interpretations and the consciousness question → where the simulation idea comes in, with three meanings of "observed" (conscious, physical record, simulator's rule) → what a simulation version would have to answer → strongest case for → strongest case against → what has been tested (table) → what is established → Sources.

Headings now: What the scientists build and what they see; Why stripes point to waves; What changes when the path is recorded; What physicists mean by "observation"; How a record spreads into the surroundings; Choosing late: Wheeler's delayed-choice experiment; Entanglement and the quantum eraser; What physicists think is going on; Where the simulation idea comes in; What a simulation version would have to answer; The strongest case for the link; The strongest case against the link; What has been tested, and what could be; What the experiments establish, and what they don't.

Order change from the request's 15-step list: "what physicists mean by observation" and decoherence are split in two (records first, then the spreading), and the measurement problem sits right after decoherence as a subsection. The case for/against follows a section of questions a simulation version must answer, because the questions are what make the two cases comparable. Reason: each step now rests only on earlier ones.

Pictures. Opening picture: `docs/phy-1-hero.svg` was redrawn as the same experiment run two ways (stripes versus two heaps). Reason: the old one (set-up with dots) needed the experiment explained before it could be read; the new one is readable from the hook, whose first sentence describes both outcomes. The basic set-up diagram is a new file, `docs/phy-1-setup.svg`, placed inline in the first section, right after the paragraphs that describe the apparatus and the dots. `docs/phy-1.svg` stays in the eraser section; its labels were rewritten (they said "other click: shifted") and it is introduced after the four-step description. No two-photon layout picture was added: the detector network is described in words. A diagram of it would help most beginners (see the cold-reader notes).

## Research and accuracy flags
Rev 3 additions first, then flags carried over from earlier rounds.

- Kim 1999 apparatus (corrected). Revision 2 said the signal photon "goes through a double slit to a screen". Full text of [3] (arXiv text, opened again this round, status 200, an existing source): the pump laser passes a double slit and strikes a crystal at two regions A and B. A pair is born at A or B. The signal photon goes to a detector D0 stepped sideways (the stand-in for a screen). The idler goes through beam splitters to D1 to D4. D3 and D4 show the birth region (which path). D1 and D2 come after a merging beam splitter (path erased). The signal is detected 8 ns before the idler. The draft now says this. The statement that the two birth spots "play the part of the two slits" is the editor's gloss.
- Pattern shapes in the eraser. Checked in [3]: D1 and D2 joint-count patterns show interference with a π phase shift between them; D3 and D4 show none. Checked in [6]: the two complementary patterns "added together, give no interference", and all quantons counted without the path detector give "a washed out interference pattern". Not stated in [3]: that the raw D0 counts alone are smooth. The draft cites [6] (theory) for that. Check against [3]'s singles data or a later experiment.
- "Smooth hump" in the eraser picture and caption is a simplified drawing. [6] says "washed out", not a hump.
- Order independence (Qureshi [6]): "the joint probability ... does not depend on whether one measures the path detector before or after". This is the paper's theoretical argument for the idealised two-slit eraser, and Qureshi's reading of it (no choice in the delayed mode) is disputed. The draft states only the order-independence and attributes it to the paper.
- Entanglement. "Their states are tied to each other, so that finding something out about one tells you something about the other" is the editor's plain-language gloss. [3] states only that D3/D4 give path information about both photons "because of the entanglement nature of the two-photon state". Check against a reference definition. Preskill [26] was not opened for this.
- Decoherence walk-through (record handed on to a photon or molecule, copies spreading outward) is the editor's plain account. [1] supports "coherence ... delocalized into the larger system, that is, into the environment" and that decoherence alone does not solve the problem of outcomes under the standard rule (the "e-e link"). "Cannot be gathered back" is true in practice and is not tied to a specific page of [1]. Other interpretations read the "still present in the larger system" line differently.
- Why a record kills the stripes: paraphrase of [6] eq. 4 (interference term suppressed by the overlap of the two detector states, zero if they are orthogonal). "Partial record gives partly faded stripes" follows from that factor and from the gradual fading in [7]; not stated as such in [6].
- "Nobody has to read the record": now cited [6] (abstract: "merely retained in specific quantum path-markers, without being actually read"). Revision 2 cited [1].
- Experiments built to get which-path information "without scattering or otherwise jostling the particle still lose the stripes" [3]. This rests on the introduction of [3] describing Scully and Drühl's scheme, and on the D3/D4 result. It does not say every which-path measurement is jostle-free.
- Interferometer description. "A beam splitter sends each photon along both paths at once" and "the result shows up as a pattern in the detector counts as the path length changes" are the editor's glosses of [2] and [4] (fringe visibility against phase). Check against [4].
- Wheeler "wrong to talk of the route of the photon" is Wheeler's own text as quoted in [2] (secondary quotation). The sentence that replaces revision 2's unsourced "puzzling only if" line is a paraphrase of the abstract of [2]: the experiments "rule out the naive classical interpretation" of a system being definitely wave or particle in advance.
- "Quantum random number generator" [4] replaces "random number generator" (abstract of [4]). "Too late and too far for any signal" is the abstract's "space-like separated".
- Feynman quote: in [9] it describes electron diffraction ("which has in it the heart of quantum mechanics"). The draft says "the electron double slit" and quotes from "which has in it ...". Original wording was "the double slit". Check the context in Feynman's lecture.
- "Open both slits and the stripes build up. Close one and they go" comes from the original table row for [9] ("closing a slit removes them"), not re-read in [9].
- "If electrons were bullets, two heaps" is a textbook expectation with no citation. Single-slit patterns are really diffraction humps, so "two heaps" is a simplification. The detector result "two plain heaps" [1, 2] is likewise simplified.
- [9] opened for this round: about one electron per second, spacing about 2.3 × 10^6 m so only one electron in the 1 m system, first hits "completely random", pattern after many electrons, build-up about 2 hours. All are in the draft, cited [9].
- Simulation reasoning (editor's, not sourced): the three meanings of "observed"; the list of questions; the claim that flexibility makes a rule untestable on this evidence; the strongest case for ("physics is oddly like a lazy design"). Each is argument, not a finding. The strongest-case wording was written for supporters and should be read for fairness by someone who holds that view.
- The cost objection (case against) is the original's "my reasoning, not a sourced claim". It is now conditional ("for the version where any record counts") and says other triggers face an unknown bill. [8, 24] support only parts of it.
- CUSAC claim. "Published on its own website ... showed no stripes, as ordinary physics predicts" relies on `phy-12-tests.md`, which says the pages name no authors or journal, and that the link between CUSAC's unplugged detector and Campbell's prediction is that page's own inference. Still no citation on this page. The front-matter link reason ("has data against it") repeats it.
- Qureshi [6] aims to "show that there is no retrocausality involved". Presented as one side's answer. Ohwada [27] abstract only.
- "CUSAC" is now spelled out, but the expansion comes from phy-12, not a source here.
- Kim 1999 timing: revision 2 flag resolved by the 8 ns figure in [3] (see above).
- The Zeno-effect explanation is from [14] (settled 2026-12-23 earlier).
- Bostrom FAQ [23] "Graphics engines..." quote: not confirmed to be about quantum mechanics; the draft says only what the FAQ says.
- Musk July 2026 remark is known only through the Axionic essay [24]. A primary source would settle it.
- Poll figures (42%, 18%, 9%, 0%) are from 33 people; Tegmark's 1997 poll had 48. Both small and informal.
- Bong et al. [17]: conditional form kept. "Absoluteness of Observed Events" is not glossed.
- Peruzzo [10]: only the phrase "Strong Bell inequality violations" and "quantum-controlled beam splitter" used. Needs reading.
- Pedalino: "macroscopicity ten times past earlier tests" and "no repeat" unverified.
- Vazza [25] energy claim not checked.
- Preskill gloss "classically" = "on an ordinary computer"; "post-selection" = "sorting the data after the fact". Check both.
- Table "Original or repeat?" is the editor's judgement. "Earlier electron versions by Pozzi and Tonomura" is uncited in the original.
- Title and ratings seem right. Phenomenon "Established" is for the experiments; the interpretation is contested, as the rating reason says. The link reason's phrase "the one test ... has data against it" is only as strong as the CUSAC flag above.

## Dropped or changed claims
Changed materially, especially about the simulation hypothesis:
- Conclusion on the simulation. Original and revision 2: weak, for three reasons (pop version fits, careful version doesn't need it; records everywhere so little saving; the one test failed). Now: weak, but the argument is different. The experiments defeat the popular "waits for a mind" version and say nothing direct about how a simulator would decide what to compute. A simulator keyed to physical records, or to some other rule, is not ruled out, and equally has no evidence for it. Unless a version predicts a result that differs from standard quantum mechanics, the game-engine comparison is an analogy, not an explanation. The rating is unchanged.
- "Records are everywhere, so the saving would be small" was stated flatly. It is now confined to the version where any record counts, with the note that other triggers are unanalysed.
- The "no conscious observer needed" point no longer carries the argument alone. It is stated as a defeat of one version.
- New material: the three meanings of "observed", the list of unanswered questions, the point that a rule flexible enough to fit any outcome predicts nothing.
- "Records matter, and who reads them doesn't" was in the case for the link in revision 2 and cited [7, 8, 11]; the draft now uses it only to say the match is in shape and supports the physics, not a saving.
- The sentence "decoherence already explains all of these results without one" is narrowed: decoherence explains why stripes vanish; the single-outcome question stays open for everyone.
- "Every experiment above works with no one watching, so the idea [of a collapsing mind] asks for more than the data require" is softened to "the data don't need a mind, but can't rule out every subtle version", in line with [14].

Changed or dropped, other:
- Kim 1999 apparatus corrected (see flags). Revision 2's quotation from the abstract ("can be erased or marked by its entangled twin even after the registration of the quantum") is no longer in the article; replaced by the 8 ns timing and the beam-splitter description from the full text of [3].
- The Ma, Kofler and Zeilinger "can only be seen in coincidence" quote is now attributed to the atom version of the proposal, which is where [2] says it.
- Revision 2's "puzzling only if you picture the photon as having already settled..." replaced by the paraphrase of [2].
- Pebble analogy shortened to one paragraph that says where it fails.
- "Random number generator" → "quantum random number generator" [4].
- The CUSAC sentence softened (see flags).
- The raw-pattern claim "the pile is a smooth hump" [3] became "smeared out" [6] in the text.
- Earlier-round changes stand: Bong table cell softened; Fedoseev [12] moved here; Kim "recorded at the same time" changed; table "Replicated?" column reworked.
- Nothing else cited was dropped. Citation numbers used in the original but not now: [12] only.

Earlier rounds, kept as recorded:
- Kim 1999 "recorded at the same time" → changed to the partner's fate being settled after the screen hit [3], see flags.
- Bong [17] table cell "Proves one of three assumptions is false" → softened to the conditional form.
- "The eraser sends nothing back in time" and the "Qureshi says it will show..." wording: presented as the paper's stated aim.
- Verdict line "The experiments are solid and have been repeated for decades" → kept in the conclusion, trimmed to the cited materials [2, 7, 8, 9, 11].
- The poll sentence "the favourite answer got 42% of the votes" kept; the "simulation connection" paragraph from the Verdict moved to the conclusion.
- Original "My reasoning" paragraph in Evidence against kept, still labelled as mine, citations [8, 24] kept.
- (Rev 2) Fedoseev, Ketterle and others 2024, single-atom light scattering [12]: the claim that the part of the scattered light that can't interfere is tied to atom-photon entanglement (which-way information) was cut from the article as too hard to explain at that point and not needed for the argument. Source 12 moved to "Sources moved here".
- (Rev 2) Peruzzo [10] quote now appears only in the table, with a pointer to the Bell tests page.
- (Rev 2) Table: Kim [3] "Replicated? Yes, by [5], [28] and others" changed to "Original. Later versions in [5] and [28]". Hornberger "Matched by [8]" changed to "Original" with [8] noted in its own row.
- (Rev 2) Table "Size" column merged into "What they did"; all numbers kept.
- (Rev 2) "I haven't found a recent, large poll" and "I only read the abstract" removed from the body (still in Source access notes / Sources paragraph).
- (Rev 2) Bohr quote moved to follow the Copenhagen paragraph; the Feynman quote now sits in the basic-experiment section.
- Nothing else cited was dropped.

Simplification pass, 2026-12-23
- Sentence-level rewrites only (plain subject-verb-object, shorter sentences). Includes "Waves produce stripes like these." and "The pond comparison helps, but it has one limit." Every citation stays on its claim.
- Moved to the studies table only: the daltons figure (over 170,000, with the "unit of mass" gloss) no longer appears in the body [11]. The body now says "more than 7,000 atoms"; the table row keeps both numbers.
- Corrected a miscount: the eraser results section said "four steps" but listed three; it now says "three steps" [3, 6].
- Removed as filler: "Here is what the scientists built." (eraser setup); "Here they are as they would put them." (supporters' case); "The only addition is a record of the path." (repeated the previous sentence).
- Removed the phrase "for the outcome to come out right" from the cost objection [8, 24]; the claim is unchanged.
- Reworded "stripes would return if you unplugged the detector" to "if the detector were unplugged" [22]; CUSAC sentence split in two, same claim.
- Nothing else dropped or changed in meaning.

## Cold-reader assessment
Read as someone who has never studied quantum mechanics.

- Double slit: should hold up. The reader can say what was built (source, barrier with two slits, screen), what was done (one at a time), what they'd expect (two heaps), what happened (random dots, then stripes) and why that is odd. The wave-function paragraph is the densest: "odds" and "wave" are both in play. The pond analogy is placed after the facts and its break is stated.
- What changes: clear on what is added (a record) and what isn't. The paragraph on "two parts of the odds, one of which is the interference part" is the first abstract step and may need a second read.
- Decoherence: the story of a record handed from detector to photon to molecule is concrete, but "entanglement" is introduced in one sentence here and developed only at the eraser. A reader may carry a vague sense of it.
- Delayed choice: the interferometer (two beam splitters, "open" and "closed") is described only in words and is harder than the slits. This is the weakest picture-free section.
- Eraser: the apparatus is described in order, but four detectors and two kinds of beam splitter are a lot to hold. The four-step result and the "sorting moves no dots" paragraph are clear once the apparatus is held. A layout diagram would help most here.
- Simulation sections: the three meanings and the question list should read cleanly. The jump from "popular version defeated" to "other versions not ruled out, not supported either" is the subtle step, and is stated twice on purpose.

## Moved from the article
### Content kit
#### 60-second script

Does looking at something change it?

Fire electrons at two slits, one at a time. You get stripes, like waves. Now put a detector at the slits. The stripes vanish. [9]

So does the universe notice us? No. It notices records. A stray photon counts. A gas molecule counts. Hot molecules lose their stripes just by glowing. [7, 8]

The quantum eraser seems to rewrite the past. It doesn't. The stripes are hiding in the data, and only the partner photon tells you which hits to pick out. [3, 6]

So is the world a video game that draws only what you see? The best test of that has data against it. And a world that tracks every stray photon isn't saving much work.

What would a lazy simulator skip, if not that?

#### Slide outline

1. Title and the stripes picture
2. One electron at a time
3. Add a detector: stripes gone
4. "Observer" means a record
5. Hot molecules lose their stripes
6. The eraser: what it seems to say
7. The sorting step
8. Four readings, one set of results
9. Game engine or not: the case for, the case against
10. The test that failed. Close: what would a lazy simulator skip?

#### Short quotes

> "Nothing waits for a conscious observer." [24]

> "Decoherence by itself does not yet solve the measurement problem" [1]

> "No naive realistic picture is compatible with our results" [5]

> "Graphics engines typically render only that which is seen by some player character" [23]

> "low computational complexity requires rendering/displaying content only when observed by a player" [22]

#### Visual ideas

- The two graphs (now in the eraser section, `docs/phy-1.svg`): all hits make no stripes, sorted hits make stripes. They're a sketch I drew, so there's no image licence to check. (Rev 3) `docs/phy-1-hero.svg` now shows the same experiment with and without a path record. `docs/phy-1-setup.svg` is the basic double-slit set-up, placed in the first section.
- A gas molecule bumping a fullerene ball, drawn. Needs drawing.
- The branching tree for many worlds, drawn. Needs drawing.
- Photos from the papers belong to their authors.

### Existing media
I haven't watched or listened to any of this. The list is from memory and is not checked against the videos.

- The animated "Dr. Quantum" double-slit clip, and the film it comes from, *What the Bleep Do We Know!?* (2004). These are the main source of the "the particle knows you're watching" idea.
- Popular-science videos on the delayed-choice eraser, which mostly stop at the "it seems to change the past" step and don't show the sorting step.
- Musk's 2026 remark about quantum measurement and video games, as reported and criticised in the Axionic essay. I read the essay, not the original remark. [24]
- Tabish Qureshi's 2025 paper is a free, readable walk-through of the eraser aimed at this very confusion. [6]

Overdone: the double slit as proof that "observation creates reality". Not covered in anything I came across: the big-molecule experiments, where the "observer" is a hot molecule giving off heat. [8]

### Rabbit holes
- Does the saving make sense? Many worlds is "expensive" and Copenhagen is "cheap" on a naive count, but a computer that has to track every record to get the right answer might do equal work either way. That's my guess. Nobody has built the comparison I could find.
- Quantum computing is the nearest thing we have to a test of cost. If nature's states are hard to simulate classically, as Preskill says, a simulator may need a quantum computer. [26]
- Wigner's friend: what if the "observer" is itself a quantum computer running a mind? [16, 17]
- If the observer is a record, does a simulated mind count as one? See [Could we test whether we're in a simulation?](phy-12-tests.md) and [Are we living in a simulation?](phl-1-bostrom-multiverse.md).
- For your hypotheses: a central model that updates only what the organisms look at fits hypothesis A's compute-saving instinct. The physics gives it no help, since the records that matter are everywhere. That reading is mine. See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md).

### Source access notes
What I couldn't find, open or settle:

- The first fetch of the DTU fluid-physics PDF failed (network error), and the PubMed page I tried returned a redirect with no usable text. Neither is cited.
- I read parts of each paper, mostly the abstract, introduction and the sections I cite. I didn't read the proofs. In the source list, `part` means exactly that.
- I didn't check the 1982 Scully–Drühl proposal or Wheeler's original text. Dates for those come from the later papers. [2, 3]
- I didn't find a recent, large poll of physicists. The 2013 poll had 33 people, and Tegmark's 1997 one had 48 and was informal. [15]
- Recent newer work I found: Pedalino's 2025 nanoparticle paper [11], Qureshi's 2025 eraser analysis [6], Ohwada's 2025 proposal [27] and the 2026 Axionic essay [24]. None changes the picture.
- I didn't check Vazza's energy figures. [25]
- The media list is from memory and unwatched.

## Sources moved here
  12: {title: "Coherent and incoherent light scattering by single-atom wavepackets", who: "Vitaly Fedoseev, Wolfgang Ketterle and others", year: 2024, url: "https://arxiv.org/pdf/2410.19671", read: part}

Claim it supported (cut from the article): a 2024 MIT experiment on single atoms ties the part of the scattered light that can't interfere to entanglement between atom and photon, which is which-way information. [12]

## Final pass
- Spelling: 16 fixes to US forms.
- Case against: added that the unplugged run's data file records the screen filter at about 90 degrees (diagram: 45), so it proves nothing alone; leans on the 45-degree wall run. Details cited via the link to phy-12, no new source.
- "What has been tested": "with the detector unplugged, failed" now says CUSAC's runs showed no stripes, with the filter caveat.

## Decisions applied

- Link reason: now says the case rests mainly on CUSAC's 45-degree wall run and that the unplugged run recorded the filter near 90 degrees.
- Conclusion: added the same wall-run basis to the "has data against it" sentence so body and rating reason match.
