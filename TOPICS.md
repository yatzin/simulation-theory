# Simulation theory: topics worth a deep dive

This is a discovery pass, not finished research. It covers 180 topics in 11 theme files under [topics/](topics/). Each entry has a description, the simulation angle, the best counterargument, one evidence label, 2 to 4 sources and deep-dive questions.

How to read the labels:

- The label rates the phenomenon, never the simulation reading of it. "Established" on the double slit means the physics is solid, not that it hints at a simulation.
- Nothing here is direct evidence that we're in a simulation. For almost every topic the step from "this happens" to "so it's simulated" is speculation.
- Counts: 47 Established, 68 Contested, 5 Anecdotal, 60 Speculation.

Contents: [Top 10](#top-10-to-investigate-first) · [All topics](#all-topics-by-theme) · [Connections](#how-the-topics-connect) · [Gaps](#what-i-couldnt-find-or-verify)

## Top 10 to investigate first

Ranked by how much the answer would change the rest of the list, and by whether there's enough solid material to dig into.

| # | Topic | Why first | Label |
|---|---|---|---|
| 1 | Bostrom's argument and its critics: [PHL-1](topics/philosophy-and-history.md#phl-1), with [PHL-2](topics/philosophy-and-history.md#phl-2), [PHL-3](topics/philosophy-and-history.md#phl-3), [PHL-4](topics/philosophy-and-history.md#phl-4). [Deep dive](deep-dives/phl-1-bostrom-multiverse.html) | Everything else leans on it, it's widely misquoted, and the step from counting minds to believing you're one is its weak joint. | Contested |
| 2 | Tests for a simulation: [PHY-12](topics/physics.md#phy-12), with [PHY-7](topics/physics.md#phy-7). [Deep dive](deep-dives/phy-12-tests.html) | Where the idea comes closest to real data. Simple grids are already squeezed, and the funder of the Campbell experiments has posted data (not peer reviewed) showing no stripes in one version. | Speculation |
| 3 | AI noticing it's being tested: [TST-1](topics/ai-noticing-tests.md#tst-1), with [TST-2](topics/ai-noticing-tests.md#tst-2), [TST-3](topics/ai-noticing-tests.md#tst-3). [Deep dive](deep-dives/tst-1-ai-noticing.html) | A real case of minds (or something like them) inside a built environment spotting the seams, with numbers attached. | Established |
| 4 | Language versus thought: [HYB-6](topics/hypothesis-b-thinking-in-words.md#hyb-6), with [HYB-11](topics/hypothesis-b-thinking-in-words.md#hyb-11). [Deep dive](deep-dives/hyb-6-language-thought.html) | Goes furthest towards settling hypothesis B. If humans and models both compute in something other than words, B needs restating. | Contested |
| 5 | Coordination without a controller: [HYA-5](topics/hypothesis-a-llms-drive-organisms.md#hya-5). [Deep dive](deep-dives/hya-5-no-controller.html) | The strongest break of hypothesis A: flocks and slime moulds do the thing A needs a hidden model for, using local rules. | Established |
| 6 | Can a simulated mind be conscious: [MND-2](topics/mind-and-perception.md#mnd-2), with [AGN-13](topics/case-against.md#agn-13). [Deep dive](deep-dives/mnd-2-simulated-minds.html) | If the answer is no, Bostrom's counting never starts and A's agents aren't minds. | Contested |
| 7 | The brain edits time and fills gaps: [MND-11](topics/mind-and-perception.md#mnd-11), with [MND-10](topics/mind-and-perception.md#mnd-10). [Deep dive](deep-dives/mnd-11-brain-edits-time.html) | The best perception-side match for buffered, on-demand rendering, and it rests on lab work. | Established |
| 8 | Yogacara Buddhism: [REL-12](topics/religion-and-spirituality.md#rel-12). [Deep dive](deep-dives/rel-12-yogacara.html) | A worked-out rival to A from about 1,500 years ago: many private worlds kept in sync, no central source. | Speculation |
| 9 | Made-up explanations in people and models: [HYA-11](topics/hypothesis-a-llms-drive-organisms.md#hya-11), with [HYB-9](topics/hypothesis-b-thinking-in-words.md#hyb-9), [HYB-13](topics/hypothesis-b-thinking-in-words.md#hyb-13). [Deep dive](deep-dives/hya-11-made-up-explanations.html) | The strongest link between A and B: a fluent narrator attached to a process it can't see. | Established |
| 10 | Learned worlds and what a world costs: [OPN-5](topics/new-themes.md#opn-5), with [AGN-1](topics/case-against.md#agn-1). [Deep dive](deep-dives/opn-5-learned-worlds.html) | Vazza prices a full-physics simulation out of reach for a host like us. A learned model that renders on demand sidesteps that sum. | Established |

If you only pick three, I'd take 1, 4 and 5. They can knock down the most.

## All topics by theme

### [Physics](topics/physics.md)

| ID | Topic | Label |
|---|---|---|
| PHY-1 | [Double-slit and the observer effect](topics/physics.md#phy-1). [Deep dive](deep-dives/phy-1-double-slit.html) | Established |
| PHY-2 | [Delayed choice and the quantum eraser](topics/physics.md#phy-2). [Deep dive](deep-dives/phy-1-double-slit.html) | Established |
| PHY-3 | [Entanglement, Bell tests and "is the universe locally real"](topics/physics.md#phy-3). [Deep dive](deep-dives/phy-3-bell-tests.html) | Established |
| PHY-4 | [Speed of light as a processing limit](topics/physics.md#phy-4). [Deep dive](deep-dives/phy-4-speed-of-light.html) | Established |
| PHY-5 | [Relativity, time dilation and the block universe](topics/physics.md#phy-5). [Deep dive](deep-dives/phy-4-speed-of-light.html) | Established |
| PHY-6 | [Black holes, the information paradox and the holographic principle](topics/physics.md#phy-6). [Deep dive](deep-dives/phy-6-holographic-principle.html) | Contested |
| PHY-7 | [Planck length, Planck time and Lorentz-invariance tests](topics/physics.md#phy-7) | Contested |
| PHY-8 | [Fine-tuning of the constants](topics/physics.md#phy-8). [Deep dive](deep-dives/phy-8-fine-tuning.html) | Contested |
| PHY-9 | [The arrow of time, entropy and the past hypothesis](topics/physics.md#phy-9). [Deep dive](deep-dives/phl-6-boltzmann-brains.html) | Established |
| PHY-10 | [Digital physics, "it from bit", cellular automata, Wolfram's model](topics/physics.md#phy-10). [Deep dive](deep-dives/phy-10-digital-physics.html) | Speculation |
| PHY-11 | [Error-correcting codes in physics: Gates's adinkras and holographic quantum error correction](topics/physics.md#phy-11). [Deep dive](deep-dives/phy-11-code-in-physics.html) | Contested |
| PHY-12 | [Experimental tests for a simulation and reported results](topics/physics.md#phy-12) | Speculation |
| PHY-13 | [Bekenstein bound and information limits](topics/physics.md#phy-13). [Deep dive](deep-dives/phy-14-infodynamics.html) | Established |
| PHY-14 | [Landauer's principle, Vopson's mass-energy-information equivalence and "infodynamics"](topics/physics.md#phy-14). [Deep dive](deep-dives/phy-14-infodynamics.html) | Contested |
| PHY-15 | [Mathematical universe hypothesis (Tegmark) and critics](topics/physics.md#phy-15). [Deep dive](deep-dives/phy-10-digital-physics.html) | Speculation |
| PHY-16 | [Orch-OR quantum mind theories, microtubule experiments and criticism](topics/physics.md#phy-16). [Deep dive](deep-dives/phy-16-consciousness-theories.html) | Contested |
| PHY-17 | [Quantum immortality and quantum suicide](topics/physics.md#phy-17). [Deep dive](deep-dives/phy-17-quantum-immortality.html) | Speculation |
| PHY-18 | [Fermi paradox: is only one world rendered?](topics/physics.md#phy-18). [Deep dive](deep-dives/phy-18-fermi-paradox.html) | Contested |
| PHY-19 | [Patterns in nature: fractals and Fibonacci (golden-ratio myths)](topics/physics.md#phy-19). [Deep dive](deep-dives/phy-19-patterns-and-genetic-code.html) | Established |
| PHY-20 | [The genetic code as a code: optimality and the "Wow! signal"](topics/physics.md#phy-20). [Deep dive](deep-dives/phy-19-patterns-and-genetic-code.html) | Contested |

### [Philosophy and history](topics/philosophy-and-history.md)

| ID | Topic | Label |
|---|---|---|
| PHL-1 | [Bostrom's simulation argument (the trilemma, stated correctly)](topics/philosophy-and-history.md#phl-1) | Contested |
| PHL-2 | [Replies: Weatherson on indifference](topics/philosophy-and-history.md#phl-2) | Contested |
| PHL-3 | [Replies: Birch and the selective scepticism problem](topics/philosophy-and-history.md#phl-3) | Contested |
| PHL-4 | [Replies: Kipping's Bayesian treatment and the Bostrom-Kulczycki patch](topics/philosophy-and-history.md#phl-4) | Contested |
| PHL-5 | [Chalmers: simulation realism ("The Matrix as Metaphysics", Reality+)](topics/philosophy-and-history.md#phl-5). [Deep dive](deep-dives/phl-5-chalmers-reality-plus.html) | Contested |
| PHL-6 | [Boltzmann brains and cognitive instability](topics/philosophy-and-history.md#phl-6). [Deep dive](deep-dives/phl-6-boltzmann-brains.html) | Contested |
| PHL-7 | [Descartes' demon and the brain in a vat, with Putnam's semantic reply](topics/philosophy-and-history.md#phl-7). [Deep dive](deep-dives/phl-5-chalmers-reality-plus.html) | Speculation |
| PHL-8 | [Plato's cave](topics/philosophy-and-history.md#phl-8). [Deep dive](deep-dives/phl-8-ancient-precursors.html) | Speculation |
| PHL-9 | [Zhuangzi's butterfly](topics/philosophy-and-history.md#phl-9). [Deep dive](deep-dives/phl-8-ancient-precursors.html) | Speculation |
| PHL-10 | [Maya and Advaita Vedanta (philosophical history)](topics/philosophy-and-history.md#phl-10) | Speculation |
| PHL-11 | [Gnosticism and the demiurge](topics/philosophy-and-history.md#phl-11). [Deep dive](deep-dives/phl-8-ancient-precursors.html) | Speculation |
| PHL-12 | [Berkeley's idealism](topics/philosophy-and-history.md#phl-12) | Contested |
| PHL-13 | [Solipsism, shadow-people, p-zombies and the "NPC" question](topics/philosophy-and-history.md#phl-13). [Deep dive](deep-dives/phl-13-npcs.html) | Speculation |
| PHL-14 | [Al-Ghazali's dream argument (extra precursor)](topics/philosophy-and-history.md#phl-14). [Deep dive](deep-dives/phl-8-ancient-precursors.html) | Speculation |

### [Reported glitches](topics/reported-glitches.md)

| ID | Topic | Label |
|---|---|---|
| GLI-1 | [Mandela effect and the visual Mandela effect](topics/reported-glitches.md#gli-1). [Deep dive](deep-dives/gli-1-mandela-effect.html) | Established |
| GLI-2 | [Déjà vu (Cleary and the familiarity account)](topics/reported-glitches.md#gli-2). [Deep dive](deep-dives/gli-1-mandela-effect.html) | Established |
| GLI-3 | [Synchronicity (Jung and Pauli) versus the statistics of coincidence](topics/reported-glitches.md#gli-3). [Deep dive](deep-dives/gli-3-coincidence-and-psi.html) | Contested |
| GLI-4 | ["Glitch in the Matrix" accounts and simulation belief research](topics/reported-glitches.md#gli-4). [Deep dive](deep-dives/gli-1-mandela-effect.html) | Anecdotal |
| GLI-5 | [Muon g-2: an anomaly that has largely closed](topics/reported-glitches.md#gli-5). [Deep dive](deep-dives/gli-5-physics-anomalies.html) | Established |
| GLI-6 | [Neutron lifetime puzzle](topics/reported-glitches.md#gli-6). [Deep dive](deep-dives/gli-5-physics-anomalies.html) | Contested |
| GLI-7 | [Hubble tension](topics/reported-glitches.md#gli-7). [Deep dive](deep-dives/gli-5-physics-anomalies.html) | Contested |
| GLI-8 | [Oh-My-God and Amaterasu cosmic rays](topics/reported-glitches.md#gli-8). [Deep dive](deep-dives/gli-5-physics-anomalies.html) | Established |
| GLI-9 | [Rising placebo response](topics/reported-glitches.md#gli-9). [Deep dive](deep-dives/gli-9-placebo-and-time-slips.html) | Contested |
| GLI-10 | [Time slips (the Versailles "Adventure")](topics/reported-glitches.md#gli-10). [Deep dive](deep-dives/gli-9-placebo-and-time-slips.html) | Anecdotal |
| GLI-11 | [Terminal lucidity](topics/reported-glitches.md#gli-11). [Deep dive](deep-dives/mnd-8-near-death.html) | Contested |
| GLI-12 | [Savant syndrome and acquired savants](topics/reported-glitches.md#gli-12). [Deep dive](deep-dives/gli-12-savants-and-past-lives.html) | Established |
| GLI-13 | [Children's past-life reports (Stevenson, Tucker)](topics/reported-glitches.md#gli-13). [Deep dive](deep-dives/gli-12-savants-and-past-lives.html) | Contested |
| GLI-14 | [Government remote viewing (Stargate) and the 1995 AIR review](topics/reported-glitches.md#gli-14). [Deep dive](deep-dives/gli-3-coincidence-and-psi.html) | Contested |
| GLI-15 | [Psi and the replication crisis (Bem)](topics/reported-glitches.md#gli-15). [Deep dive](deep-dives/gli-3-coincidence-and-psi.html) | Contested |
| GLI-16 | [Truman Show delusion and simulation-themed psychosis](topics/reported-glitches.md#gli-16). [Deep dive](deep-dives/gli-16-truman-delusion.html) | Established |
| GLI-17 | [Game transfer phenomena (Ortiz de Gortari)](topics/reported-glitches.md#gli-17). [Deep dive](deep-dives/gli-16-truman-delusion.html) | Established |

### [Religion and spirituality](topics/religion-and-spirituality.md)

| ID | Topic | Label |
|---|---|---|
| REL-1 | [Christianity: the Logos and a world that depends on a creator](topics/religion-and-spirituality.md#rel-1). [Deep dive](deep-dives/rel-1-christianity.html) | Speculation |
| REL-2 | [Christianity: predestination and providence](topics/religion-and-spirituality.md#rel-2). [Deep dive](deep-dives/rel-1-christianity.html) | Speculation |
| REL-3 | [Judaism / Kabbalah: tzimtzum, God's withdrawal to make room](topics/religion-and-spirituality.md#rel-3). [Deep dive](deep-dives/rel-3-kabbalah.html) | Speculation |
| REL-4 | [Judaism / Kabbalah: Sefer Yetzirah, letters and numbers as building blocks](topics/religion-and-spirituality.md#rel-4). [Deep dive](deep-dives/rel-3-kabbalah.html) | Speculation |
| REL-5 | [Islam (Ash'arite): occasionalism in al-Ghazali](topics/religion-and-spirituality.md#rel-5). [Deep dive](deep-dives/rel-5-islam-and-sufism.html) | Speculation |
| REL-6 | [Islam: the Preserved Tablet and each person's record of deeds](topics/religion-and-spirituality.md#rel-6). [Deep dive](deep-dives/rel-5-islam-and-sufism.html) | Speculation |
| REL-7 | [Sufism: Ibn Arabi's imagination and the intermediate world](topics/religion-and-spirituality.md#rel-7). [Deep dive](deep-dives/rel-5-islam-and-sufism.html) | Speculation |
| REL-8 | [Hinduism, Advaita: Brahman, Atman and maya](topics/religion-and-spirituality.md#rel-8). [Deep dive](deep-dives/rel-8-hinduism.html) | Speculation |
| REL-9 | [Hinduism: lila, creation as play](topics/religion-and-spirituality.md#rel-9). [Deep dive](deep-dives/rel-8-hinduism.html) | Speculation |
| REL-10 | [Hinduism, Dvaita: the school that says the world and selves differ really from Brahman](topics/religion-and-spirituality.md#rel-10). [Deep dive](deep-dives/rel-8-hinduism.html) | Speculation |
| REL-11 | [Buddhism, Madhyamaka: emptiness](topics/religion-and-spirituality.md#rel-11). [Deep dive](deep-dives/rel-11-buddhism.html) | Speculation |
| REL-12 | [Buddhism, Yogacara: mind-only and the store consciousness](topics/religion-and-spirituality.md#rel-12) | Speculation |
| REL-13 | [Buddhism, Huayan: Indra's net and interpenetration](topics/religion-and-spirituality.md#rel-13). [Deep dive](deep-dives/rel-11-buddhism.html) | Speculation |
| REL-14 | [Buddhism: no-self, karma and rebirth](topics/religion-and-spirituality.md#rel-14). [Deep dive](deep-dives/rel-11-buddhism.html) | Speculation |
| REL-15 | [Taoism: the Dao that cannot be named](topics/religion-and-spirituality.md#rel-15). [Deep dive](deep-dives/rel-15-taoism-sikh-jain-zoroastrian.html) | Speculation |
| REL-16 | [Sikhism: Ik Onkar and hukam](topics/religion-and-spirituality.md#rel-16). [Deep dive](deep-dives/rel-15-taoism-sikh-jain-zoroastrian.html) | Speculation |
| REL-17 | [Indigenous: Aboriginal Australian Dreaming ("everywhen")](topics/religion-and-spirituality.md#rel-17). [Deep dive](deep-dives/rel-17-indigenous-and-african.html) | Speculation |
| REL-18 | [Indigenous: Haudenosaunee Sky Woman](topics/religion-and-spirituality.md#rel-18). [Deep dive](deep-dives/rel-17-indigenous-and-african.html) | Speculation |
| REL-19 | [Indigenous: K'iche' Maya, Popol Vuh creation by speech](topics/religion-and-spirituality.md#rel-19). [Deep dive](deep-dives/rel-17-indigenous-and-african.html) | Speculation |
| REL-20 | [African: Yoruba, Ori and chosen destiny](topics/religion-and-spirituality.md#rel-20). [Deep dive](deep-dives/rel-17-indigenous-and-african.html) | Speculation |
| REL-21 | [African: Dogon, Amma, Nommo and the Sirius claims](topics/religion-and-spirituality.md#rel-21). [Deep dive](deep-dives/rel-17-indigenous-and-african.html) | Contested |
| REL-22 | [Zoroastrianism: Frashokereti, the final renovation](topics/religion-and-spirituality.md#rel-22). [Deep dive](deep-dives/rel-15-taoism-sikh-jain-zoroastrian.html) | Speculation |
| REL-23 | [Jainism: souls, matter and an eternal cosmos](topics/religion-and-spirituality.md#rel-23). [Deep dive](deep-dives/rel-15-taoism-sikh-jain-zoroastrian.html) | Speculation |
| REL-24 | [Baha'i Faith: the soul's progress after death](topics/religion-and-spirituality.md#rel-24). [Deep dive](deep-dives/rel-24-bahai-and-mormon.html) | Speculation |
| REL-25 | [Mormon cosmology: pre-earth life and a planned creation](topics/religion-and-spirituality.md#rel-25). [Deep dive](deep-dives/rel-24-bahai-and-mormon.html) | Speculation |
| REL-26 | [Modern AI religion: Way of the Future](topics/religion-and-spirituality.md#rel-26). [Deep dive](deep-dives/rel-26-simulation-religion.html) | Established |
| REL-27 | [Creation through word or code](topics/religion-and-spirituality.md#rel-27). [Deep dive](deep-dives/rel-26-simulation-religion.html) | Speculation |
| REL-28 | [Interconnection of all beings](topics/religion-and-spirituality.md#rel-28). [Deep dive](deep-dives/rel-28-themes-across-traditions.html) | Speculation |
| REL-29 | [Record of deeds and judgment](topics/religion-and-spirituality.md#rel-29). [Deep dive](deep-dives/rel-28-themes-across-traditions.html) | Speculation |
| REL-30 | [Afterlife and rebirth](topics/religion-and-spirituality.md#rel-30). [Deep dive](deep-dives/rel-28-themes-across-traditions.html) | Speculation |
| REL-31 | [Prayer and miracles as interventions (including the STEP trial)](topics/religion-and-spirituality.md#rel-31). [Deep dive](deep-dives/rel-31-prayer-and-miracles.html) | Contested |
| REL-32 | [Free will and fate](topics/religion-and-spirituality.md#rel-32). [Deep dive](deep-dives/rel-28-themes-across-traditions.html) | Speculation |
| REL-33 | [Simulation theology: Steinhart on Bostrom's argument](topics/religion-and-spirituality.md#rel-33). [Deep dive](deep-dives/rel-26-simulation-religion.html) | Speculation |
| REL-34 | [Hypothesis A across traditions: one source, many minds](topics/religion-and-spirituality.md#rel-34). [Deep dive](deep-dives/rel-28-themes-across-traditions.html) | Speculation |

### [Mind and perception](topics/mind-and-perception.md)

| ID | Topic | Label |
|---|---|---|
| MND-1 | [The hard problem and the IIT vs global workspace adversarial collaboration (2023 to 2025)](topics/mind-and-perception.md#mnd-1). [Deep dive](deep-dives/phy-16-consciousness-theories.html) | Contested |
| MND-2 | [Substrate independence: would a simulated mind be conscious?](topics/mind-and-perception.md#mnd-2) | Contested |
| MND-3 | [Predictive processing and "controlled hallucination"](topics/mind-and-perception.md#mnd-3). [Deep dive](deep-dives/mnd-3-controlled-hallucination.html) | Contested |
| MND-4 | [Hoffman's interface theory of perception](topics/mind-and-perception.md#mnd-4). [Deep dive](deep-dives/mnd-4-hoffman-interface.html) | Contested |
| MND-5 | [Lucid dreaming and two-way communication with sleepers](topics/mind-and-perception.md#mnd-5). [Deep dive](deep-dives/mnd-5-dreams-and-dmt.html) | Established |
| MND-6 | [DMT entity encounters and "shared" imagery](topics/mind-and-perception.md#mnd-6). [Deep dive](deep-dives/mnd-5-dreams-and-dmt.html) | Anecdotal |
| MND-7 | [The DMT-and-laser "code of reality" claim (fringe)](topics/mind-and-perception.md#mnd-7). [Deep dive](deep-dives/mnd-5-dreams-and-dmt.html) | Anecdotal |
| MND-8 | [Near-death experiences: AWARE studies and dying-brain activity](topics/mind-and-perception.md#mnd-8). [Deep dive](deep-dives/mnd-8-near-death.html) | Contested |
| MND-9 | [Split-brain research: Gazzaniga vs Pinto](topics/mind-and-perception.md#mnd-9). [Deep dive](deep-dives/mnd-9-split-brain.html) | Contested |
| MND-10 | [How the brain fills gaps: blind spot, inattentional blindness, saccades](topics/mind-and-perception.md#mnd-10) | Established |
| MND-11 | [How the brain edits time: postdiction, flash-lag, cutaneous rabbit, Libet](topics/mind-and-perception.md#mnd-11) | Established |
| MND-12 | [Depersonalisation and derealisation: the world feels unreal](topics/mind-and-perception.md#mnd-12). [Deep dive](deep-dives/gli-16-truman-delusion.html) | Established |

### [Hypothesis A: LLMs drive every organism](topics/hypothesis-a-llms-drive-organisms.md)

| ID | Topic | Label |
|---|---|---|
| HYA-1 | [DNA as a system prompt (genomic language models)](topics/hypothesis-a-llms-drive-organisms.md#hya-1). [Deep dive](deep-dives/hya-1-dna-instinct-memory.html) | Established |
| HYA-2 | [Instinct and the genomic bottleneck](topics/hypothesis-a-llms-drive-organisms.md#hya-2). [Deep dive](deep-dives/hya-1-dna-instinct-memory.html) | Established |
| HYA-3 | [Epigenetic inherited memory (mouse odour-fear study)](topics/hypothesis-a-llms-drive-organisms.md#hya-3). [Deep dive](deep-dives/hya-1-dna-instinct-memory.html) | Contested |
| HYA-4 | [Memory outside synapses: planarian memory after decapitation](topics/hypothesis-a-llms-drive-organisms.md#hya-4). [Deep dive](deep-dives/hya-1-dna-instinct-memory.html) | Contested |
| HYA-5 | [Collective behaviour without a controller (flocks, slime mould)](topics/hypothesis-a-llms-drive-organisms.md#hya-5) | Established |
| HYA-6 | [Mycelium networks and the "wood wide web"](topics/hypothesis-a-llms-drive-organisms.md#hya-6). [Deep dive](deep-dives/hya-6-mycelium-and-bioelectric-minds.html) | Contested |
| HYA-7 | [Basal cognition and bioelectric work (Levin)](topics/hypothesis-a-llms-drive-organisms.md#hya-7). [Deep dive](deep-dives/hya-6-mycelium-and-bioelectric-minds.html) | Contested |
| HYA-8 | [Jung's collective unconscious and archetypes](topics/hypothesis-a-llms-drive-organisms.md#hya-8). [Deep dive](deep-dives/hya-8-shared-patterns-jung-twins.html) | Speculation |
| HYA-9 | [Simultaneous invention](topics/hypothesis-a-llms-drive-organisms.md#hya-9). [Deep dive](deep-dives/hya-8-shared-patterns-jung-twins.html) | Established |
| HYA-10 | [Twin studies and reared-apart twins](topics/hypothesis-a-llms-drive-organisms.md#hya-10). [Deep dive](deep-dives/hya-8-shared-patterns-jung-twins.html) | Contested |
| HYA-11 | [Split-brain confabulation and choice blindness](topics/hypothesis-a-llms-drive-organisms.md#hya-11) | Established |
| HYA-12 | [Dissociative identity vs. LLM role-play](topics/hypothesis-a-llms-drive-organisms.md#hya-12). [Deep dive](deep-dives/hya-12-one-model-many-minds.html) | Contested |
| HYA-13 | [Many-agent LLM simulations](topics/hypothesis-a-llms-drive-organisms.md#hya-13) | Established |
| HYA-14 | [Convergence of representations and brain-LLM alignment](topics/hypothesis-a-llms-drive-organisms.md#hya-14). [Deep dive](deep-dives/hya-12-one-model-many-minds.html) | Contested |
| HYA-15 | [One mind behind many (analytic idealism, cosmopsychism)](topics/hypothesis-a-llms-drive-organisms.md#hya-15). [Deep dive](deep-dives/hya-12-one-model-many-minds.html) | Speculation |
| HYA-16 | [LLM homogeneity vs. human diversity](topics/hypothesis-a-llms-drive-organisms.md#hya-16). [Deep dive](deep-dives/hya-12-one-model-many-minds.html) | Contested |

### [Hypothesis B: thinking in words](topics/hypothesis-b-thinking-in-words.md)

| ID | Topic | Label |
|---|---|---|
| HYB-1 | [How common is inner speech? (Hurlburt's sampling, Alderson-Day and Fernyhough)](topics/hypothesis-b-thinking-in-words.md#hyb-1). [Deep dive](deep-dives/hyb-1-inner-voice.html) | Contested |
| HYB-2 | [People without an inner monologue (anendophasia)](topics/hypothesis-b-thinking-in-words.md#hyb-2). [Deep dive](deep-dives/hyb-1-inner-voice.html) | Contested |
| HYB-3 | [Aphantasia (no mental imagery, as a comparison case)](topics/hypothesis-b-thinking-in-words.md#hyb-3). [Deep dive](deep-dives/hyb-1-inner-voice.html) | Established |
| HYB-4 | [Linguistic relativity (strong and weak forms, color studies)](topics/hypothesis-b-thinking-in-words.md#hyb-4). [Deep dive](deep-dives/hyb-4-language-shapes-thought.html) | Contested |
| HYB-5 | [The language-of-thought debate (Fodor to Quilty-Dunn, Porot and Mandelbaum)](topics/hypothesis-b-thinking-in-words.md#hyb-5). [Deep dive](deep-dives/hyb-4-language-shapes-thought.html) | Contested |
| HYB-6 | [Language is for communication, not thought (Fedorenko, Piantadosi and Gibson 2024; aphasia)](topics/hypothesis-b-thinking-in-words.md#hyb-6) | Contested |
| HYB-7 | [Pre-verbal infants and animals](topics/hypothesis-b-thinking-in-words.md#hyb-7). [Deep dive](deep-dives/hyb-4-language-shapes-thought.html) | Established |
| HYB-8 | [Language deprivation and late language (homesigners, Nicaraguan Sign Language)](topics/hypothesis-b-thinking-in-words.md#hyb-8). [Deep dive](deep-dives/hyb-4-language-shapes-thought.html) | Contested |
| HYB-9 | [Chain-of-thought faithfulness (Turpin, Lanham, Anthropic 2025)](topics/hypothesis-b-thinking-in-words.md#hyb-9) | Established |
| HYB-10 | [Chain-of-thought monitorability (2025 position paper)](topics/hypothesis-b-thinking-in-words.md#hyb-10). [Deep dive](deep-dives/hyb-10-reasoning-models-human-patterns.html) | Contested |
| HYB-11 | [Latent and non-verbal reasoning in models (Coconut, recurrent depth, filler tokens, shared concepts)](topics/hypothesis-b-thinking-in-words.md#hyb-11) | Contested |
| HYB-12 | [How alignment and human feedback shape model reasoning toward human patterns](topics/hypothesis-b-thinking-in-words.md#hyb-12). [Deep dive](deep-dives/hyb-10-reasoning-models-human-patterns.html) | Established |
| HYB-13 | [Model self-explanation and the human confabulation comparison](topics/hypothesis-b-thinking-in-words.md#hyb-13) | Established |
| HYB-14 | [LLM writing changing human language ("delve")](topics/hypothesis-b-thinking-in-words.md#hyb-14). [Deep dive](deep-dives/hyb-10-reasoning-models-human-patterns.html) | Contested |

### [AI noticing it's being tested](topics/ai-noticing-tests.md)

| ID | Topic | Label |
|---|---|---|
| TST-1 | [Evaluation awareness in frontier models (Needham et al. and the 2025-2026 follow-ups)](topics/ai-noticing-tests.md#tst-1) | Established |
| TST-2 | [Models behaving differently when they think they're tested (Apollo/OpenAI, system cards, Sonnet 4.5)](topics/ai-noticing-tests.md#tst-2) | Contested |
| TST-3 | [Steering and probing evaluation awareness through model internals](topics/ai-noticing-tests.md#tst-3) | Contested |
| TST-4 | [Alignment faking and its replications](topics/ai-noticing-tests.md#tst-4). [Deep dive](deep-dives/tst-4-gaming-the-test.html) | Contested |
| TST-5 | [Sandbagging (strategic underperformance on evaluations)](topics/ai-noticing-tests.md#tst-5). [Deep dive](deep-dives/tst-4-gaming-the-test.html) | Established |
| TST-6 | [Specification gaming, reward hacking and exploiting the test environment](topics/ai-noticing-tests.md#tst-6). [Deep dive](deep-dives/tst-4-gaming-the-test.html) | Established |
| TST-7 | [Realism of test environments and what gives a test away](topics/ai-noticing-tests.md#tst-7). [Deep dive](deep-dives/tst-7-test-realism-and-observers.html) | Contested |
| TST-8 | [Hawthorne effect, demand characteristics and observer effects (human and animal parallels)](topics/ai-noticing-tests.md#tst-8). [Deep dive](deep-dives/tst-7-test-realism-and-observers.html) | Contested |
| TST-9 | ["Life as a test" in religion and philosophy](topics/ai-noticing-tests.md#tst-9). [Deep dive](deep-dives/tst-7-test-realism-and-observers.html) | Speculation |

### [The case against](topics/case-against.md)

| ID | Topic | Label |
|---|---|---|
| AGN-1 | [Energy and computing cost: Vazza 2025](topics/case-against.md#agn-1) | Contested |
| AGN-2 | [Lloyd's computational capacity of the universe](topics/case-against.md#agn-2). [Deep dive](deep-dives/agn-2-can-a-computer-simulate-physics.html) | Established |
| AGN-3 | [Ringel and Kovrizhin 2017: sign problem and quantum complexity](topics/case-against.md#agn-3). [Deep dive](deep-dives/agn-2-can-a-computer-simulate-physics.html) | Established |
| AGN-4 | [Goedel-style limits: Faizal, Krauss, Shabir and Marino 2025](topics/case-against.md#agn-4). [Deep dive](deep-dives/agn-4-godel-proof.html) | Contested |
| AGN-5 | [Undecidability in physics: the spectral gap (Cubitt et al.)](topics/case-against.md#agn-5). [Deep dive](deep-dives/agn-5-undecidable-physics.html) | Established |
| AGN-6 | [Church-Turing thesis, hypercomputation and Pour-El and Richards](topics/case-against.md#agn-6). [Deep dive](deep-dives/agn-5-undecidable-physics.html) | Contested |
| AGN-7 | [Chiral fermions on a lattice: Nielsen-Ninomiya](topics/case-against.md#agn-7). [Deep dive](deep-dives/agn-5-undecidable-physics.html) | Established |
| AGN-8 | [Quantum complexity and the cost of classical simulation](topics/case-against.md#agn-8). [Deep dive](deep-dives/agn-2-can-a-computer-simulate-physics.html) | Contested |
| AGN-9 | [Chaos and finite precision](topics/case-against.md#agn-9). [Deep dive](deep-dives/opn-4-level-of-detail.html) | Established |
| AGN-10 | [Unfalsifiability: Hossenfelder and whether it's science](topics/case-against.md#agn-10). [Deep dive](deep-dives/agn-4-godel-proof.html) | Contested |
| AGN-11 | [The unknown-host-physics reply](topics/case-against.md#agn-11). [Deep dive](deep-dives/agn-11-replies-to-the-skeptics.html) | Speculation |
| AGN-12 | [Self-undermining scepticism](topics/case-against.md#agn-12). [Deep dive](deep-dives/agn-11-replies-to-the-skeptics.html) | Speculation |
| AGN-13 | [The consciousness objection](topics/case-against.md#agn-13) | Contested |
| AGN-14 | [Parsimony and Occam](topics/case-against.md#agn-14). [Deep dive](deep-dives/agn-11-replies-to-the-skeptics.html) | Speculation |

### [Who runs it, why, and so what](topics/who-runs-it.md)

| ID | Topic | Label |
|---|---|---|
| WHO-1 | [Ancestor simulation (the standard "who": our own descendants)](topics/who-runs-it.md#who-1). [Deep dive](deep-dives/who-2-training-worlds.html) | Contested |
| WHO-2 | [Training environment (including for AI) and how AI labs use simulated worlds](topics/who-runs-it.md#who-2). [Deep dive](deep-dives/who-2-training-worlds.html) | Established |
| WHO-3 | [Game or entertainment](topics/who-runs-it.md#who-3). [Deep dive](deep-dives/who-3-game-or-experiment.html) | Speculation |
| WHO-4 | [Experiment, forecasting, counterfactual research](topics/who-runs-it.md#who-4). [Deep dive](deep-dives/who-3-game-or-experiment.html) | Speculation |
| WHO-5 | [Nested simulations and the "lowest level" argument](topics/who-runs-it.md#who-5). [Deep dive](deep-dives/who-5-nested-simulations.html) | Speculation |
| WHO-6 | [Ethics of simulators: problem-of-evil parallels](topics/who-runs-it.md#who-6). [Deep dive](deep-dives/who-8-living-in-one.html) | Speculation |
| WHO-7 | [Digital minds and the Metzinger moratorium](topics/who-runs-it.md#who-7). [Deep dive](deep-dives/who-8-living-in-one.html) | Contested |
| WHO-8 | [Meaning and how to live in a simulation](topics/who-runs-it.md#who-8). [Deep dive](deep-dives/who-8-living-in-one.html) | Speculation |
| WHO-9 | [Termination risk: is running simulation tests dangerous?](topics/who-runs-it.md#who-9). [Deep dive](deep-dives/who-5-nested-simulations.html) | Speculation |
| WHO-10 | [Signalling the simulators, or reading a message from them](topics/who-runs-it.md#who-10). [Deep dive](deep-dives/who-10-signalling-and-escape.html) | Speculation |
| WHO-11 | [Getting out: hacking the simulation](topics/who-runs-it.md#who-11). [Deep dive](deep-dives/who-10-signalling-and-escape.html) | Speculation |
| WHO-12 | [Acausal and decision-theory angles](topics/who-runs-it.md#who-12). [Deep dive](deep-dives/who-10-signalling-and-escape.html) | Speculation |
| WHO-13 | [Public belief, prominent advocates, and the belief as religion](topics/who-runs-it.md#who-13). [Deep dive](deep-dives/who-13-who-believes.html) | Anecdotal |

### [New themes from the open search](topics/new-themes.md)

| ID | Topic | Label |
|---|---|---|
| OPN-1 | [Why the universe is compressible (Kolmogorov, Solomonoff, Schmidhuber)](topics/new-themes.md#opn-1). [Deep dive](deep-dives/opn-1-why-math-works.html) | Contested |
| OPN-2 | [The unreasonable effectiveness of mathematics (Wigner)](topics/new-themes.md#opn-2). [Deep dive](deep-dives/opn-1-why-math-works.html) | Contested |
| OPN-3 | [Busy beaver numbers and Chaitin's Omega: limits that sit inside simple rules](topics/new-themes.md#opn-3). [Deep dive](deep-dives/opn-3-simple-rules-hard-limits.html) | Established |
| OPN-4 | [Level of detail, fixed tick rate and floating-point limits](topics/new-themes.md#opn-4). [Deep dive](deep-dives/opn-4-level-of-detail.html) | Established |
| OPN-5 | [Emergent world models in AI (Othello-GPT, Dreamer, Genie 3)](topics/new-themes.md#opn-5) | Established |
| OPN-6 | [The world as a neural network (Vanchurin)](topics/new-themes.md#opn-6). [Deep dive](deep-dives/opn-6-universe-as-network.html) | Speculation |
| OPN-7 | [The principle of least action](topics/new-themes.md#opn-7). [Deep dive](deep-dives/opn-3-simple-rules-hard-limits.html) | Established |
| OPN-8 | [Quantum contextuality and QBism](topics/new-themes.md#opn-8). [Deep dive](deep-dives/opn-8-contextuality-and-free-will.html) | Established |
| OPN-9 | [Identical particles as shared instances (Wheeler's one-electron universe)](topics/new-themes.md#opn-9). [Deep dive](deep-dives/opn-6-universe-as-network.html) | Speculation |
| OPN-10 | [Emergent spacetime from entanglement](topics/new-themes.md#opn-10). [Deep dive](deep-dives/opn-6-universe-as-network.html) | Contested |
| OPN-11 | [Quantum randomness and the free will theorem](topics/new-themes.md#opn-11). [Deep dive](deep-dives/opn-8-contextuality-and-free-will.html) | Contested |
| OPN-12 | [Cosmological natural selection (Smolin)](topics/new-themes.md#opn-12). [Deep dive](deep-dives/opn-12-cosmic-selection-and-coincidences.html) | Speculation |
| OPN-13 | [Cosmic coincidences: CMB "axis of evil", the eclipse match and large numbers](topics/new-themes.md#opn-13). [Deep dive](deep-dives/opn-12-cosmic-selection-and-coincidences.html) | Contested |
| OPN-14 | [Accidental computers inside physics (Game of Life, Rule 110, undecidable Hamiltonians)](topics/new-themes.md#opn-14). [Deep dive](deep-dives/opn-4-level-of-detail.html) | Established |
| OPN-15 | [Artificial life from random soup (Lenia, Computational Life)](topics/new-themes.md#opn-15). [Deep dive](deep-dives/opn-15-life-from-simple-rules.html) | Established |
| OPN-16 | [Assembly theory: measuring selection in objects](topics/new-themes.md#opn-16). [Deep dive](deep-dives/opn-15-life-from-simple-rules.html) | Contested |
| OPN-17 | [The multiverse and simulation theory](topics/new-themes.md#opn-17) | Contested |

## How the topics connect

These links are my own synthesis unless a topic entry cites a source for them.

### Hypothesis A: LLMs drive every organism

My read: the strong form (a few central models driving everything) has no support I could find, and I found nobody proposing or testing it. A weak form holds up: organisms run on compressed inherited priors plus stored experience, which loosely resembles a prompt plus memory. The hypothesis A file ends with [12 checkable predictions](topics/hypothesis-a-llms-drive-organisms.md#what-hypothesis-a-predicts-that-we-could-check).

What gives A something to work with:

- Inherited starting instructions. [HYA-2 Instinct and the genomic bottleneck](topics/hypothesis-a-llms-drive-organisms.md#hya-2) says the genome is too small to spell out a brain, so it has to pass on compressed rules. [HYA-1 DNA as a system prompt](topics/hypothesis-a-llms-drive-organisms.md#hya-1) shows genomes can be modelled the way text is.
- Buildability. [HYA-13 Many-agent LLM simulations](topics/hypothesis-a-llms-drive-organisms.md#hya-13) already runs one kind of model behind many agents with separate memories, and [WHO-2 AI training environments](topics/who-runs-it.md#who-2) shows labs training agents inside generated worlds.
- Prediction as the engine. [MND-3 Predictive processing](topics/mind-and-perception.md#mnd-3) treats the brain as a predictor corrected by its senses, the closest mainstream idea to a model behind each organism.
- Cost. [AGN-1 Vazza's cost estimate](topics/case-against.md#agn-1) makes full physics absurdly expensive. A few shared models rendering on demand ([OPN-5 Emergent world models in AI](topics/new-themes.md#opn-5)) would be far cheaper, so cost pushes towards an A-like design over a physics-first one.
- Shared errors. [GLI-1 Mandela effect](topics/reported-glitches.md#gli-1) looks like many agents drawing on one prior, though ordinary shared memory habits explain it too.

What cuts against A:

- [HYA-5 Collective behaviour without a controller](topics/hypothesis-a-llms-drive-organisms.md#hya-5) gets group coordination from local rules, and one of its cases is a single cell with no neurons.
- [HYA-9 Simultaneous invention](topics/hypothesis-a-llms-drive-organisms.md#hya-9) and [HYA-10 Twin studies and reared-apart twins](topics/hypothesis-a-llms-drive-organisms.md#hya-10) are what a hidden link would look like, but shared culture and shared genes already cover them.
- [HYA-3 Epigenetic inherited memory](topics/hypothesis-a-llms-drive-organisms.md#hya-3) and [HYA-4 Planarian memory](topics/hypothesis-a-llms-drive-organisms.md#hya-4) are the best "memory from elsewhere" cases. Both are contested, and the second rests mostly on one lab, with a 2022 preprint and a 2026 paper reporting related results (see the deep dive).
- [HYA-14 Brain-LLM convergence](topics/hypothesis-a-llms-drive-organisms.md#hya-14) looks like brains and models converging until simple controls remove much of the match.
- [AGN-13 The consciousness objection](topics/case-against.md#agn-13) asks whether A's agents would be minds at all.

Old versions of A, and rivals to it:

- [REL-34 One source, many minds](topics/religion-and-spirituality.md#rel-34) collects them. [REL-8 Advaita](topics/religion-and-spirituality.md#rel-8) and [REL-7 Ibn Arabi's Sufism](topics/religion-and-spirituality.md#rel-7) put one source behind many selves, and [HYA-15 One mind behind many](topics/hypothesis-a-llms-drive-organisms.md#hya-15) is the modern philosophical form.
- [REL-12 Yogacara](topics/religion-and-spirituality.md#rel-12) is the rival design: many linked minds, no centre. It dodges the "where are the main models?" problem and deserves to be tested as its own hypothesis.
- [REL-10 Dvaita](topics/religion-and-spirituality.md#rel-10), [REL-23 Jainism](topics/religion-and-spirituality.md#rel-23) and [REL-25 Mormon cosmology](topics/religion-and-spirituality.md#rel-25) insist on many distinct, real souls.
- [PHL-13 Shadow-people and NPCs](topics/philosophy-and-history.md#phl-13) is A on a budget: a few full minds and many scripted ones.

### Hypothesis B: thinking in words

My read: B fails as "humans think only in words". The version worth keeping is that humans and models both give a verbal report over a process the words don't fully show.

- [HYB-6 Language is for communication, not thought](topics/hypothesis-b-thinking-in-words.md#hyb-6) and [HYB-7 Pre-verbal infants and animals](topics/hypothesis-b-thinking-in-words.md#hyb-7) show thought without language. [HYB-1 How common is inner speech?](topics/hypothesis-b-thinking-in-words.md#hyb-1) and [HYB-2 People without an inner monologue](topics/hypothesis-b-thinking-in-words.md#hyb-2) suggest inner speech varies a lot between people.
- [HYB-11 Latent and non-verbal reasoning in models](topics/hypothesis-b-thinking-in-words.md#hyb-11) is the model-side match: useful computation that never becomes words.
- [HYB-9 Chain-of-thought faithfulness](topics/hypothesis-b-thinking-in-words.md#hyb-9) and [HYB-13 Model self-explanation](topics/hypothesis-b-thinking-in-words.md#hyb-13) show models explaining themselves wrongly. [HYA-11 Confabulation and choice blindness](topics/hypothesis-a-llms-drive-organisms.md#hya-11) shows people doing the same.
- [HYB-12 Alignment to human patterns](topics/hypothesis-b-thinking-in-words.md#hyb-12) supports the alignment half of B: training on human feedback does pull models towards human patterns, including flaws.
- [HYB-14 LLM writing changing human language](topics/hypothesis-b-thinking-in-words.md#hyb-14) runs the other way, with chatbot vocabulary turning up in human speech.
- [HYB-8 Language deprivation and late language](topics/hypothesis-b-thinking-in-words.md#hyb-8) is where language-first still has a case, since late language may hold back some kinds of thinking.
- [REL-27 Creation through word or code](topics/religion-and-spirituality.md#rel-27), [REL-4 Sefer Yetzirah](topics/religion-and-spirituality.md#rel-4) and [REL-19 Popol Vuh](topics/religion-and-spirituality.md#rel-19) make words the building material of the world. [REL-15 The Dao](topics/religion-and-spirituality.md#rel-15) says the deepest thing can't be named at all.

### Where A and B meet

- Confabulation ([HYA-11 Confabulation and choice blindness](topics/hypothesis-a-llms-drive-organisms.md#hya-11), [HYB-13 Model self-explanation](topics/hypothesis-b-thinking-in-words.md#hyb-13)) is the join. If a persona sits on top of a hidden process, false self-explanations are what you'd expect, but ordinary brain science predicts them too.
- [MND-9 Split-brain research](topics/mind-and-perception.md#mnd-9) asks whether one brain can hold two narrators. [HYA-12 Dissociative identity vs. LLM role-play](topics/hypothesis-a-llms-drive-organisms.md#hya-12) asks the same of personas in models.
- [TST-3 Steering evaluation awareness](topics/ai-noticing-tests.md#tst-3) adds a twist: a belief like "I'm being tested" can be turned up or down from outside, and the change doesn't always show in the model's words.

### Tests, bugs and seams

- [TST-6 Reward hacking](topics/ai-noticing-tests.md#tst-6) is the AI version of looking for a bug in the world. [PHY-12 Tests for a simulation](topics/physics.md#phy-12) is the physics version and [WHO-11 Hacking the simulation](topics/who-runs-it.md#who-11) the escape plan.
- [TST-7 Realism of test environments](topics/ai-noticing-tests.md#tst-7) shows how hard a perfect fake is to build, which bears on whether our simulators could manage one.
- [WHO-9 Termination risk](topics/who-runs-it.md#who-9) asks whether looking is safe, and [WHO-10 Signalling the simulators](topics/who-runs-it.md#who-10) whether someone left a message.
- [OPN-4 Game-engine shortcuts](topics/new-themes.md#opn-4) shows where the game-engine picture breaks: exact quantum interference, no preferred direction or frame, and no origin point. Those are the best places to aim a test.
- [TST-9 "Life as a test" in religion and philosophy](topics/ai-noticing-tests.md#tst-9) and [REL-29 Record of deeds and judgment](topics/religion-and-spirituality.md#rel-29) are the old form of the same idea: life as something graded.

### Rendering and cost

- [PHY-1 Double-slit and the observer effect](topics/physics.md#phy-1) and [PHY-2 Delayed choice and the quantum eraser](topics/physics.md#phy-2) are the usual "it renders when you look" exhibits, and both are routinely overread.
- [PHY-13 Bekenstein bound](topics/physics.md#phy-13) and [PHY-14 Landauer and Vopson](topics/physics.md#phy-14) would set the computing budget. [AGN-2 Lloyd's computational capacity](topics/case-against.md#agn-2) and [AGN-8 Quantum complexity](topics/case-against.md#agn-8) estimate the bill.
- [MND-10 How the brain fills gaps](topics/mind-and-perception.md#mnd-10) suggests a cheaper trick: render only what a mind attends to and let the mind paper over the rest.
- [PHY-18 Fermi paradox](topics/physics.md#phy-18) applies the same economy to the sky.
- [OPN-17 Multiverse](topics/new-themes.md#opn-17) goes the other way. Tegmark suggests quite a short program could produce our universe along with a whole ensemble of quantum branches.

### Who's running it

- [OPN-17 Multiverse](topics/new-themes.md#opn-17) makes a simulator harder to rule out. Given enough universes, somebody somewhere runs simulations. That doesn't rule out the first two options in [PHL-1 Bostrom's argument](topics/philosophy-and-history.md#phl-1), because those are about fractions. It also competes with a designer as an explanation for [PHY-8 Fine-tuning](topics/physics.md#phy-8).
- [REL-9 Hindu lila](topics/religion-and-spirituality.md#rel-9) and [WHO-3 Game or entertainment](topics/who-runs-it.md#who-3) share a motive, play, centuries apart.
- [REL-25 Mormon cosmology](topics/religion-and-spirituality.md#rel-25) and [WHO-5 Nested simulations](topics/who-runs-it.md#who-5) both stack worlds with makers who were once made.
- [PHL-11 Gnosticism](topics/philosophy-and-history.md#phl-11) and [WHO-6 Ethics of simulators](topics/who-runs-it.md#who-6) ask whether the maker is careless, limited or cruel.
- [WHO-7 Digital minds](topics/who-runs-it.md#who-7) turns the question on us, as people who may soon run such worlds.

### Warnings from topics that dissolved

- [GLI-5 Muon g-2](topics/reported-glitches.md#gli-5) was a famous anomaly until the theory side was recalculated and the gap largely closed. Some tension between calculation methods remains.
- [REL-21 Dogon and Sirius](topics/religion-and-spirituality.md#rel-21) looked like impossible knowledge until later fieldwork failed to find it, though the original ethnographer's daughter rejected that criticism.
- [PHY-11 Gates's adinkras](topics/physics.md#phy-11) gets retold as "computer code found in the universe". Gates did not claim that. His 2010 Physics World essay does link his work to the Matrix, with a Wigner caveat; see the [deep dive](deep-dives/phy-11-code-in-physics.html).
- [PHL-6 Boltzmann brains and cognitive instability](topics/philosophy-and-history.md#phl-6) warns that an argument can undercut the evidence it's built on. [PHL-3 Birch's reply](topics/philosophy-and-history.md#phl-3) and [AGN-12 Self-undermining scepticism](topics/case-against.md#agn-12) press that against simulation arguments, and Davies uses the same move against the multiverse in [OPN-17 Multiverse](topics/new-themes.md#opn-17).

## What I couldn't find or verify

Each theme file ends with its own list. These are the gaps that matter most.

Searched for and not found:

- Peer-reviewed results from the experiments Campbell and colleagues proposed in 2017 ([PHY-12 Tests for a simulation](topics/physics.md#phy-12)).
- A peer-reviewed critique of Vopson's infodynamics, or results from the tests he proposed ([PHY-14 Landauer and Vopson](topics/physics.md#phy-14)).
- Any source that proposes or tests the strong form of hypothesis A.
- A clean, independent replication of planarian memory after decapitation ([HYA-4 Planarian memory](topics/hypothesis-a-llms-drive-organisms.md#hya-4)).
- A rigorous poll on belief in the simulation hypothesis ([WHO-13 Public belief](topics/who-runs-it.md#who-13)), or a rigorous study of "glitch in the Matrix" reports ([GLI-4 Glitch accounts](topics/reported-glitches.md#gli-4)).
- A controlled test of the DMT-and-laser claim ([MND-7 The DMT-laser claim](topics/mind-and-perception.md#mnd-7)).
- A published case series of Matrix-themed delusions ([GLI-16 Truman Show delusion](topics/reported-glitches.md#gli-16)).
- Done: no primary source says the adinkra codes point to a simulation (only a 2010 essay with a Wigner caveat) ([PHY-11 Gates's adinkras](topics/physics.md#phy-11)).

Known about but couldn't open, so treat related claims with care:

- Vopson's own infodynamics papers, described here from press coverage.
- The Claude system cards. The figures in [TST-2 Behaviour under suspected testing](topics/ai-noticing-tests.md#tst-2) were first taken from an Alignment Forum post and have since been checked against the cards ([deep dive](deep-dives/tst-1-ai-noticing.html)).
- The full texts of the Cogitate consciousness study ([MND-1 Hard problem and IIT vs global workspace](topics/mind-and-perception.md#mnd-1)) and AWARE II ([MND-8 Near-death experiences](topics/mind-and-perception.md#mnd-8)).
- Nisbett and Wilson 1977, and the Quilty-Dunn target article on language of thought ([HYB-5 The language-of-thought debate](topics/hypothesis-b-thinking-in-words.md#hyb-5)).
- Bostrom's 2005 reply to Weatherson, and the published responses to Vazza.

Not covered:

- No Indigenous source here is Indigenous-authored. That's a real weakness in [REL-17 Aboriginal Dreaming](topics/religion-and-spirituality.md#rel-17), [REL-18 Sky Woman](topics/religion-and-spirituality.md#rel-18) and [REL-19 Popol Vuh](topics/religion-and-spirituality.md#rel-19).
- Shinto, Maori, Lakota, Navajo, Inca, Inuit, Norse, Egyptian, Vodun and several newer religions.
- 2024 to 2026 work on psi, remote viewing and past-life reports.
- Several entries lean on Wikipedia or other secondary pages because the primary source blocked automated access. The source lists show which.
