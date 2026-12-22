# Hypothesis A: LLMs drive every organism

[Back to TOPICS.md](../TOPICS.md)

Short verdict first. The weak, structural parts of hypothesis A survive: organisms run on compressed inherited priors plus stored experience, and shared training data makes LLM outputs converge. The strong part (a few central LLMs literally behind every organism and linking them) has no support in anything below. Several findings (organisms without neurons, local causation in nervous systems, flocks with no controller) point away from it. Each topic notes which way it cuts.

<a id="hya-1"></a>

### HYA-1. DNA as a system prompt (genomic language models)
- **What it is:** Evo is a 7-billion-parameter model trained on prokaryotic and phage genomes at single-nucleotide resolution with a 131k-token context. It can predict and generate DNA, so a genome can be treated as text that a model completes.
- **Why it might point to a simulation:** If a sequence model (Evo uses a hybrid architecture, not a plain transformer) can continue a genome the way a chat model continues a sentence, DNA looks like a prompt: a compact string that conditions a much larger process. A "persona prompt" per organism would then be a literal description of a genome.
- **Best counterargument:** A model that predicts sequence statistics isn't evidence that the genome is executed by a language model. Cells read DNA with polymerases and ribosomes, and the learned patterns reflect evolution's constraints, not a reader. Popular misreading: "AI can write genomes, so life is AI-readable code." Label scope: Established (that genomic LMs work); the genome-as-prompt reading is Speculation.
- **Evidence label:** Established
- **Sources:** [Arc Institute, Evo: DNA foundation modeling from molecular to genome scale, 2024](https://arcinstitute.org/news/evo); [Zador, A critique of pure learning (full text via Europe PMC), 2019](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6704116/fullTextXML)
- **Deep-dive questions:** Where does the genome-as-program metaphor fail (gene regulation, development, environment dependence)?; Does Evo 2 or later work show any "reader" beyond statistics?

<a id="hya-2"></a>

### HYA-2. Instinct and the genomic bottleneck
- **What it is:** Zador argues most animal behaviour is encoded in the genome as highly structured brain wiring. Because the wiring diagram is too complex to specify explicitly, it must be compressed through a "genomic bottleneck", and that innate structure lets young animals learn fast.
- **Why it might point to a simulation:** A tiny genome that unpacks into a rich behavioural repertoire looks like a short prompt that a big model expands. Instinct is then "the persona prompt", and learning is the memory file.
- **Best counterargument:** The bottleneck is a local developmental fact: a rule set that grows a wiring pattern, run inside each animal's own cells. It argues for compression, not for an outside model, and Zador offers it as an engineering lesson for artificial networks. Label scope: Established (innate structure matters); Contested (how much is compressed rules versus other factors).
- **Evidence label:** Established
- **Sources:** [Zador, A critique of pure learning and what ANNs can learn from animal brains (full text via Europe PMC), 2019](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6704116/fullTextXML); [Encoding innate ability through a genomic bottleneck, abstract records of the 2021 preprint and 2024 PNAS paper](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Encoding%20innate%20ability%20through%20a%20genomic%20bottleneck%22&resultType=core&format=json)
- **Deep-dive questions:** Can a "compressed rule" account and a "prompt-conditioned model" account be told apart by any prediction?; How much instinct survives in animals with tiny genomes and tiny nervous systems?

<a id="hya-3"></a>

### HYA-3. Epigenetic inherited memory (mouse odour-fear study)
- **What it is:** Dias and Ressler (Nature Neuroscience, online December 2013, in print January 2014) trained male mice to fear acetophenone and reported that their offspring, and the next generation, were more sensitive to that odour. Contemporary coverage called the behavioural results "surprising, solid" and the epigenetic data "gauzy".
- **Why it might point to a simulation:** Memory arriving in offspring without any experience fits a persona that is pre-loaded rather than learned, and a shared memory layer between generations.
- **Best counterargument:** It's a sensitivity to one odour in one lab's mice, and the mechanism was thin from the start. Bird's 2024 critical perspective says transgenerational epigenetic inheritance in humans and other vertebrates has been controversial for over 150 years and remains so. Popular misreading: "trauma is inherited as memories."
- **Evidence label:** Contested
- **Sources:** [National Geographic (Hughes), Mice Inherit Specific Memories, Because Epigenetics?, 2013](https://www.nationalgeographic.com/science/article/mice-inherit-specific-memories-because-epigenetics); [Bird, Transgenerational epigenetic inheritance: a critical perspective, 2024](https://www.frontiersin.org/journals/epigenetics-and-epigenomics/articles/10.3389/freae.2024.1434253/full)
- **Deep-dive questions:** Has an independent lab replicated the odour result with the same design?; What non-germline route (sperm RNA, maternal behaviour) could explain it?

<a id="hya-4"></a>

### HYA-4. Memory outside synapses: planarian memory after decapitation
- **What it is:** Shomrat and Levin (J Exp Biol, 2013) used an automated apparatus to train planarians, removed their heads, and tested the worms that regrew a head. The plain test was not significant; only a retraining (savings) test was (p = 0.027, one-tailed). Tufts' press release said the worms "store memory outside their brains".
- **Why it might point to a simulation:** If a memory survives losing the brain, it lives somewhere else: in body tissue, or in a layer the worm only accesses. That's the opening for an external store.
- **Best counterargument:** The result can be local: remaining tissue (other neural elements, or epigenetic or bioelectric state) carries the trace and re-trains the new brain. Related results from other groups exist (a 2022 preprint on tail halves and a 2026 paper on posterior fragments, both read as abstracts), but I found no same-design repeat of the regrown-worm test. Popular misreading: "memory isn't in the brain."
- **Evidence label:** Contested
- **Sources:** [Shomrat and Levin, An automated training paradigm reveals long-term memory in planaria (author manuscript), 2013](https://mechanism.ucsd.edu/bill/teaching/f13/cs200/Levin_longterm_learning_planaria_2013.pdf); [Tufts Now, Flatworms Lose Their Heads but Not Their Memories, 2013](https://now.tufts.edu/2013/07/18/flatworms-lose-their-heads-not-their-memories)
- **Deep-dive questions:** Has anyone outside Levin's lab reproduced head-regeneration memory retention?; What do the controls rule out about tail-fragment tissue?

<a id="hya-5"></a>

### HYA-5. Collective behaviour without a controller (flocks, slime mould)
- **What it is:** Starling flocks follow a topological rule: each bird interacts with about six to seven neighbours, not everything within a fixed distance (Ballerini et al., field 3D reconstruction). The slime mould Physarum, a single cell with no nervous system, is reported to solve mazes (Nakagaki et al., 2000).
- **Why it might point to a simulation:** Thousands of bodies moving as one, and a cell solving mazes, look like coordination from a hidden layer. A shared "main LLM" would be one way to explain it.
- **Best counterargument:** The flock paper's own framing is that collective behaviour "may emerge from simple local rules of interaction", and it measures such a rule. Physarum's behaviour is attributed to tube dynamics inside one organism, though the maze explanation (a signalling-molecule and contraction-wave feedback loop) is a proposed mechanism, and tube-diameter memory is shown by Kramar and Alim (2021). A 2026 preprint finds real fish schools' group order vanishes in the dark. Both are cases where no controller is needed, which cuts against A.
- **Evidence label:** Established
- **Sources:** [Ballerini et al., Interaction ruling animal collective behaviour depends on topological rather than metric distance, 2007 preprint (PNAS 2008)](https://arxiv.org/abs/0709.1916); [McGill Hyperbook (student project), Mathematical Analysis of Amoebas incl. Physarum maze solving, 2023](https://www.mcgill.ca/bioengineering-hyperbook/node/156)
- **Deep-dive questions:** Which collective phenomena still lack a purely local explanation?; Does a shared-model account predict anything about flocks that local rules don't?

<a id="hya-6"></a>

### HYA-6. Mycelium networks and the "wood wide web"
- **What it is:** Popular accounts say trees share resources and warning signals through underground fungal networks, with "mother trees" nurturing seedlings. Karst, Jones and Hoeksema (Nature Ecology & Evolution, 2023) argue the evidence is much weaker than the story suggests.
- **Why it might point to a simulation:** A forest-wide communication layer is the most natural physical version of "organisms linked through a shared network".
- **Best counterargument:** Per Scientific American's report, Karst's team could find only five studies across two forest types that genetically mapped fungal connections between trees, and isotopes moving between trees don't show the fungus carried them. Networks exist and carbon does move between trees, but benefits and "cooperation" aren't established (Klein and colleagues reply that carbon transfer across networks is well supported, while accepting some of Karst's points). Popular misreading: "trees talk and care for each other."
- **Evidence label:** Contested
- **Sources:** [Scientific American (Pappas), Do Trees Really Support Each Other through a Network of Fungi?, 2023](https://www.scientificamerican.com/article/do-trees-support-each-other-through-a-network-of-fungi/); [Undark, Where the Wood-Wide Web Narrative Went Wrong, 2023](https://undark.org/2023/05/25/where-the-wood-wide-web-narrative-went-wrong/)
- **Deep-dive questions:** What does the field-experiment record say after 2023?; Is there any signalling result that survives Karst's criteria?

<a id="hya-7"></a>

### HYA-7. Basal cognition and bioelectric work (Levin)
- **What it is:** Levin's TAME framework treats cognition as a continuum across substrates and proposes morphogenesis as an example of basal cognition. It builds on bioelectric signalling that coordinates cells into bodies.
- **Why it might point to a simulation:** If problem-solving runs in non-neural tissue, "agents all the way down" is on the table, and a layered agent stack resembles how an LLM-driven world would be built.
- **Best counterargument:** TAME is a framework, and the "mind" label is a modelling choice. It describes local cell collectives, not outside drivers. I first read only the abstract; the deep dive later read abstracts of the voltage-pattern and xenobot papers and part of the planarian memory paper. Planarian memory through a new head (79.5% against 64.5%, p = 0.013 one-tailed) comes from one lab, and philosophers dispute the "cognition" label.
- **Evidence label:** Contested
- **Sources:** [Levin, TAME: Technological Approach to Mind Everywhere, 2021 preprint](https://arxiv.org/abs/2201.10346); [Levin, Technological Approach to Mind Everywhere (published version), Frontiers, 2022](https://www.frontiersin.org/articles/10.3389/fnsys.2022.768201/full)
- **Deep-dive questions:** Which TAME-linked predictions have been tested, and did any fail?; Is "basal cognition" a claim about mechanism or about useful description?

<a id="hya-8"></a>

### HYA-8. Jung's collective unconscious and archetypes
- **What it is:** Jung proposed a layer of the unconscious shared by all humans, made of innate archetypes, to explain recurring themes in myths. Critics such as Percival say the strongest claims aren't falsifiable and that shared patterns can come from shared environments.
- **Why it might point to a simulation:** A common pool all minds draw from reads like a shared model behind many instances.
- **Best counterargument:** Shared human environments and biology explain recurring themes with no pool needed. Popular misreading: "Jung proved a shared mind." See the [deep-dive page](../deep-dives/hya-8-shared-patterns-jung-twins.md).
- **Evidence label:** Speculation
- **Sources:** [Wikipedia, Collective unconscious (incl. criticism section), accessed 2026](https://en.wikipedia.org/wiki/Collective_unconscious); [Wikipedia, Jungian archetypes (empirical research and criticism)](https://en.wikipedia.org/wiki/Jungian_archetypes)
- **Deep-dive questions:** Is there any cross-cultural test of archetypes that could fail?; Do LLMs reproduce "archetypal" content because of shared training text, and is that the same effect?

<a id="hya-9"></a>

### HYA-9. Simultaneous invention
- **What it is:** Merton defined "multiples" as similar discoveries made independently by scientists unaware of each other, and Wikipedia keeps a long list. The idea is used against the lone-genius account of discovery.
- **Why it might point to a simulation:** Independent minds landing on the same idea at the same time looks like one source feeding several instances.
- **Best counterargument:** Scientists in the same period share literature, tools and open problems, so the next step is visible to many. I did not open the Ogburn and Thomas paper itself. Label scope: Established (multiples happen); the "shared source" reading is Speculation. See the [deep-dive page](../deep-dives/hya-8-shared-patterns-jung-twins.md).
- **Evidence label:** Established
- **Sources:** [Wikipedia, List of multiple discoveries (quotes Merton), accessed 2026](https://en.wikipedia.org/wiki/List_of_multiple_discoveries); [Wikipedia, Multiple discovery, accessed 2026](https://en.wikipedia.org/wiki/Multiple_discovery)
- **Deep-dive questions:** Can the rate of multiples be compared with a null model for a crowded idea space?; Does LLM-assisted research raise the rate of multiples?

<a id="hya-10"></a>

### HYA-10. Twin studies and reared-apart twins
- **What it is:** The Minnesota Study of Twins Reared Apart (1990) reported similar IQ in monozygotic twins raised separately. Joseph argued for a re-evaluation of the IQ study; Bouchard's 2023 reply calls the accusations of questionable research practices unsubstantiated and says reared-apart studies are constructive replications (I read the reply, not Joseph's critique).
- **Why it might point to a simulation:** Two separate lives with matching quirks looks like two instances of the same persona file.
- **Best counterargument:** Shared genes plus overlapping environments explain matched traits. A genome as "prompt" is the same compression story as the instinct topic, not an outside driver. Label scope: Contested (size and interpretation); Established (monozygotic twins correlate more than other pairs). See the [deep-dive page](../deep-dives/hya-8-shared-patterns-jung-twins.md).
- **Evidence label:** Contested
- **Sources:** [Bouchard, The Garden of Forking Paths (reply to Joseph), 2023](https://gwern.net/doc/genetics/heritable/adoption/2023-bouchard.pdf); [Wikipedia, Heritability of IQ (reared-apart twins debate)](https://en.wikipedia.org/wiki/Heritability_of_IQ)
- **Deep-dive questions:** What does Joseph's original critique claim, read directly?; Do modern large-sample twin and adoption designs agree with MISTRA?

<a id="hya-11"></a>

### HYA-11. Split-brain confabulation and choice blindness
- **What it is:** In Gazzaniga's split-brain work, a patient whose hemispheres saw different images pointed to a chicken and a shovel, then explained both with a made-up story ("you need a shovel to clean out the chicken shed"). In choice blindness (Johansson et al., Science 2005), people failed to notice conspicuous mismatches between their choice and the outcome shown, yet gave reasons for it.
- **Why it might point to a simulation:** It's the closest human mirror of LLM confabulation: a fluent explainer attached to a process it can't see. If our explanations are generated after the fact, the speaker may be a model.
- **Best counterargument:** It shows human self-explanation is unreliable, which fits ordinary cognitive science. It's an analogy between two kinds of systems, not evidence that one runs on the other. The split-brain reading is disputed (Pinto et al. 2017), and choice-blindness detection ranges from about 9% to 58% across studies. See the [deep-dive page](../deep-dives/hya-11-made-up-explanations.md).
- **Evidence label:** Established
- **Sources:** [NPR, The Roots of Consciousness: We're of Two Minds (Gazzaniga interview), 2017](https://www.npr.org/sections/health-shots/2017/06/15/532920899/the-roots-of-consciousness-were-of-two-minds); [Johansson et al., Failure to detect mismatches between intention and outcome (Lund record), 2005](https://lup.lub.lu.se/record/220623)
- **Deep-dive questions:** How well do LLM self-explanations track the real internal cause, per interpretability work?; Is the "interpreter" a module, or a general property of narrating?

<a id="hya-12"></a>

### HYA-12. Dissociative identity vs. LLM role-play
- **What it is:** Shanahan, McDonell and Reynolds describe a dialogue agent either as role-playing a single character or as "a superposition of simulacra within a multiverse of possible characters", and they warn against applying human concepts to LLMs literally. Dissociative identity disorder is the human case of several identities in one brain.
- **Why it might point to a simulation:** One substrate, many persona states, each with its own memory, is hypothesis A's picture, and DID would be the biological proof of concept.
- **Best counterargument:** In an LLM the persona is a conditioned output of one network. In DID the personas are states of one brain with one body and history. The analogy shows what's possible, not what happens in organisms generally. The DID diagnosis itself is disputed: critics see it as learned behaviour shaped by therapy, culture and media. Label scope: Contested (the DID mechanism and what it implies); the LLM side is Established.
- **Evidence label:** Contested
- **Sources:** [Shanahan, McDonell, Reynolds, Role-Play with Large Language Models, 2023](https://arxiv.org/abs/2305.16367); [Wikipedia, Dissociative identity disorder](https://en.wikipedia.org/wiki/Dissociative_identity_disorder)
- **Deep-dive questions:** Are LLM persona states stable enough to count as separate "selves"?; What does the DID literature say about shared versus separate memory?

<a id="hya-13"></a>

### HYA-13. Many-agent LLM simulations
- **What it is:** Park et al.'s generative agents give each LLM agent a natural-language memory stream, reflections and plans. A follow-up built simulations of 1,052 US adults from two-hour interviews. Project Sid (Altera) ran 10 to 1000+ agents in Minecraft and reports specialised roles, collective rules and cultural or religious transmission.
- **Why it might point to a simulation:** It shows the setup is buildable: one model class, a persona prompt plus memory per agent, and social structure appears. If we can do this, a higher civilisation could do it to us.
- **Best counterargument:** In the follow-up, GSS accuracy was 60.4% from demographics, 69.4% from interviews and 79.5% for participants' own test-retest, and simulations reduced distortions "without erasing them". Project Sid calls its results preliminary. It shows LLMs can simulate people, not that people are LLMs. Label scope: Established (that such simulations run); the implication for organisms is Speculation.
- **Evidence label:** Established
- **Sources:** [Park et al., Generative Agents, 2023](https://arxiv.org/abs/2304.03442); [Park et al., AI Simulations Grounded in Rich Self-Reports, 2024 (v4 2026)](https://arxiv.org/abs/2411.10109); [Altera.AL, Project Sid, 2024](https://arxiv.org/abs/2411.00114)
- **Deep-dive questions:** What do these agents lack that real organisms have (bodies, metabolism, stakes)?; Does the 1,052-person result show a ceiling on persona-from-text?

<a id="hya-14"></a>

### HYA-14. Convergence of representations and brain-LLM alignment
- **What it is:** The Platonic Representation Hypothesis argues that as models grow, different networks and modalities measure distance between data points more alike, toward a shared statistical model of reality. LLM activations also predict brain recordings ("brain scores"), but Feghhi et al. show that much of this can be matched by trivial features such as temporal autocorrelation, sentence length and position.
- **Why it might point to a simulation:** If every big learner converges on one representation, a few "main" models behind everything looks less odd, and shared structure between brains and LLMs looks like a common source.
- **Best counterargument:** Convergence on the statistics of one world is what good learners of that world should do, and the Platonic paper itself discusses limitations and counterexamples. The brain-score critique says similarity claims are often over-read.
- **Evidence label:** Contested
- **Sources:** [Huh et al., The Platonic Representation Hypothesis, 2024](https://arxiv.org/abs/2405.07987); [Feghhi et al., What Are LLMs Mapping to in the Brain?, 2024](https://arxiv.org/abs/2406.01538)
- **Deep-dive questions:** Does convergence hold across very different architectures and training signals?; What would a non-trivial brain-LLM test look like after Feghhi's controls?

<a id="hya-15"></a>

### HYA-15. One mind behind many (analytic idealism, cosmopsychism)
- **What it is:** Kastrup's analytic idealism holds that individual minds are dissociated "alters" of one consciousness, with DID as the model. Panpsychism, per the Stanford Encyclopedia, takes mentality as fundamental and ubiquitous, and cosmopsychism starts from the whole.
- **Why it might point to a simulation:** It's hypothesis A with metaphysics in place of hardware: one source, many personas, each with a private memory.
- **Best counterargument:** It's a philosophical position with no experiment that separates it from physicalism, and the DID analogy is contested (see the DID topic). The Scientific American piece presents it as a proposal.
- **Evidence label:** Speculation
- **Sources:** [Kastrup, Crabtree, Kelly, Could Multiple Personality Disorder Explain Life, the Universe and Everything? (Scientific American blog), 2018](https://www.scientificamerican.com/blog/observations/could-multiple-personality-disorder-explain-life-the-universe-and-everything/); [Stanford Encyclopedia of Philosophy, Panpsychism, rev. 2022](https://plato.stanford.edu/entries/panpsychism/)
- **Deep-dive questions:** What is the best published objection to the dissociation analogy?; Is there any empirical hook beyond the analogy?

<a id="hya-16"></a>

### HYA-16. LLM homogeneity vs. human diversity
- **What it is:** "Artificial Hivemind" (Jiang et al., NeurIPS 2025) reports that LLMs repeat themselves and converge with each other on open-ended prompts. A 2026 re-evaluation (Schaeffer et al.) says the flagship example doesn't hold up and part of the measured similarity also appears between responses with different ideas, though "a residual effect remains". A multilingual study finds the effect pervasive but uneven.
- **Why it might point to a simulation:** If a few models sit behind many agents, you'd expect crowd-wide sameness. A fair test needs people measured the same way, and the papers I opened measure no human baseline, so "humans show more spread" is an assumption here, not a finding. See the [deep-dive page](../deep-dives/hya-12-one-model-many-minds.md).
- **Best counterargument:** Mode collapse comes from shared training data and post-training and says nothing about biology. Whether the hivemind is real is itself disputed, and Schaeffer et al. note the original collected no human baseline.
- **Evidence label:** Contested
- **Sources:** [Jiang et al., Artificial Hivemind, 2025](https://arxiv.org/abs/2510.22954); [Schaeffer et al., How Strong Is the Evidence for the Artificial Hivemind?, 2026](https://arxiv.org/abs/2609.33936); [Davey et al., The Multilingual Artificial Hivemind, 2026](https://arxiv.org/abs/2610.16755)
- **Deep-dive questions:** What would a proper human-versus-LLM diversity baseline show?; Do persona prompts restore human-level spread?

## What hypothesis A predicts that we could check

Strong form of A: each organism is driven by a persona prompt plus memory, and a few shared "main" models sit behind all of them and connect them. Each bullet gives the prediction, a test, what existing data says, and what would sink it.

- **Cross-organism correlations beyond shared causes.** Prediction: unrelated, isolated organisms show decision correlations that no shared environment, ancestry or signal explains. Test: pre-registered studies pairing isolated subjects and testing for above-chance agreement. Existing data: I found no solid result. Sinks it: a well-powered null across many isolated pairs.
- **Simultaneous invention rate.** Prediction: multiples are more common than a crowded-idea-space null predicts. Test: model discovery timing from shared literature and compare with observed multiples. Existing data: multiples are well documented (Merton), but nothing I opened rules out shared inputs. Sinks it: multiples matching the null.
- **Reared-apart similarity.** Prediction: separated twins match on traits beyond what genetic similarity and overlapping environment give. Test: compare with genetic-similarity models in large samples. Existing data: MISTRA findings are disputed (Joseph versus Bouchard) and fit genes plus environment. Sinks it: similarity fully accounted for by relatedness.
- **Inherited memory without germline sequence change.** Prediction: specific learned content passes to offspring. Test: independent, blinded replications of the odour-fear design using sperm-only transfer. Existing data: the 2013 result was called solid behaviourally and weak mechanistically, and Bird (2024) calls vertebrate evidence contested. Sinks it: failed replications.
- **Memory surviving loss of the substrate.** Prediction: memory persists after brain removal in more than one species and lab. Test: independent planarian head-regeneration studies with tissue controls. Existing data: one lab's report (2013) and no replication found. Sinks it: independent labs finding no retention.
- **Non-local coordination in flocks and swarms.** Prediction: direction or timing changes propagate faster or more coherently than local rules allow. Test: fit local-rule models to 3D flock data and look for unexplained residual coordination. Existing data: field data support a local topological rule of six to seven neighbours. Sinks it: local models reproducing observed propagation. This counts against A already.
- **Organisms with no neurons and no language.** Prediction: if an LLM must drive each organism, the driving signal needs a channel. Test: look for any input into a slime mould or plant that isn't chemical, electrical or mechanical. Existing data: Physarum behaviour is attributed to its own tube dynamics, and fungal-network benefits to trees are unproven (Karst). Sinks it: every behaviour explained by local physiology. Blunt version: A needs an unseen interface for each of these, and none is observed.
- **Local causation in nervous systems.** Prediction: some neural events lack a sufficient local cause. Test: closed-loop manipulation and causal tracing in small circuits. Existing data: no circuit-level source was opened for this list, but standard neuroscience finds local causes. Sinks it: complete local causal accounts. This is a hard case for the strong form, which needs causes outside the skull.
- **Persona plus memory reproduces individuals.** Prediction: a prompt and memory file predict a person about as well as the person's own retest does. Test: the Park et al. design. Existing data: 69.4% to 72.8% versus 79.5% test-retest on GSS items, and economic choices weren't improved. Sinks it: persistent large gaps on novel behaviour. This tests whether LLMs can model people, not whether people are LLMs.
- **Shared-model homogeneity in organisms.** Prediction: organism behaviour in the same context shows the sameness of sampled LLM outputs. Test: compare human or animal response variance with LLM samples under matched prompts. Existing data: LLM sameness is reported but disputed, and the original collected no human baseline. Sinks it: human variance far above LLM variance across tasks.
- **Convergent representations across brains and models.** Prediction: embeddings from brains and LLMs align better than task similarity explains. Test: brain-score comparisons with Feghhi-style controls. Existing data: strong raw scores, much of which trivial features reproduce. Sinks it: alignment vanishing after controls.
- **Shared confabulation signature.** Prediction: human and LLM confabulation share error patterns. Test: compare choice-blindness behaviour with LLM self-reports checked against interpretability. Existing data: Lindsey (2026) reports injected-concept awareness at low reliability even in the best models (abstract only). Sinks it: qualitatively different failure patterns.

## Not found or not verified

- Independent replication of planarian memory after decapitation: none found. The search was quick, so that's not proof of absence.
- Ogburn and Thomas (1922) simultaneous-invention paper: not opened. Only Merton's framing via Wikipedia was seen.
- Engram literature (Josselyn and Tonegawa, Science 2020): found in search, but PMC, PubMed and MIT pages blocked automated fetch, so nothing is cited from it. Memory-storage claims rest on the planarian sources only.
- Nakagaki et al. 2000 (Physarum maze) and Karst et al. 2023 originals: publisher pages blocked. The maze claim rests on a student wiki page, the Karst claims on Scientific American's report.
- Dias and Ressler 2013 original and Horsthemke 2018: Nature pages blocked. I used National Geographic coverage and Bird 2024. No direct replication of the odour study found.
- Joseph's critique of MISTRA: not opened; known only through Bouchard's reply.
- Evo limits: only the Arc Institute announcement was opened. The Science paper and Evo 2 were unreadable. I found no source on how well the genome-as-program metaphor holds for eukaryotes.
- Project Sid claims about single model and run length came from a search snippet about another paper, so I left them out.
- No source proposes or tests the strong form of A (central LLMs behind organisms).
