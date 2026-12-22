# Simulation theory: topic discovery prompt

Paste everything below the line into a new Claude Code session opened in this folder.

---

You're the research scout for a project on simulation theory. Your job is to build a list of topics worth investigating in depth later. Don't write the deep research yet.

Search the web. Don't work from memory alone. Run searches in parallel, and use one subagent per theme if you can.

Use Sonnet subagents for searching; do the ranking and connections yourself.

## The project

I want to collect and explore anything that points toward the idea that our reality is simulated, plus related ideas that are interesting in their own right. I want the speculative ideas taken seriously and pushed as far as they go. I also want to know how strong each one really is.

## Themes to cover

Physics
- Double-slit experiment, delayed choice, quantum eraser, the observer effect
- Entanglement, Bell tests, non-locality, "is the universe locally real"
- Speed of light as a possible processing limit
- Relativity, time dilation, block universe
- Black holes, information paradox, holographic principle
- Planck length and Planck time as possible resolution limits
- Fine-tuning of physical constants
- Digital physics, "it from bit", cellular automata, Wolfram's model
- Error-correcting codes found in theoretical physics
- Proposed experimental tests for a simulation, and any results
- Information limits: Bekenstein bound, Landauer's principle, Vopson's "infodynamics"
- Mathematical universe hypothesis (Tegmark)
- Arrow of time and entropy
- Quantum mind theories (Orch-OR) and quantum immortality
- Fermi paradox (is only one world being rendered?)
- Patterns in nature: fractals, Fibonacci, the genetic code as code

Philosophy and history
- Bostrom's simulation argument and the replies to it
- Boltzmann brains
- Older versions of the idea: Plato's cave, Descartes' demon, Zhuangzi's butterfly, maya, Gnosticism
- Solipsism and the "are some people NPCs" question

Reported glitches
- Mandela effect
- Déjà vu, synchronicities, "glitch in the matrix" accounts
- Documented anomalies in perception or measurement that lack a settled explanation
- Edge cases: terminal lucidity, savant syndrome, children's past-life reports (Ian Stevenson), government remote viewing studies
- How The Matrix, video games and other culture shape what people report as glitches

Religion and spirituality
- How sim theory lines up with many of the world's religions: a higher-power creator, interconnectivity of all beings, reality as illusion or secondary to something deeper, creation through word or code, an afterlife, rebirth, judgment or a record of deeds, prayer, miracles, free will and fate.
- Cover Christianity, Judaism (including Kabbalah), Islam (including Sufism), Hinduism, Buddhism, Taoism, Sikhism, Indigenous traditions, and others you find.
- Note where each parallel breaks down, and don't flatten real differences between traditions.
- Connect to hypothesis A where it fits (a shared source behind many individual minds, such as Brahman and Atman).

Mind and perception
- Consciousness and the hard problem
- Predictive processing (the brain as a prediction engine)
- Perception as interface (Donald Hoffman)
- Dreams, psychedelics, near-death experiences, split-brain research
- How the brain fills gaps and edits time

My hypothesis A: LLMs drive every organism
- Each organism runs on its own persona prompt and memory.
- A few main LLMs sit behind all of them and connect them.
- Look for anything that would support, complicate or break this: DNA as a system prompt, instinct, epigenetics, memory storage, collective behavior (swarms, flocks, mycelium), shared archetypes (Jung), simultaneous invention, twin studies, split-brain confabulation, multi-agent LLM simulations such as generative agents.
- List what the hypothesis would predict that we could check.

My hypothesis B: thinking in words
- Humans think in human words and have a hard time not thinking in words. Thinking LLMs are being aligned to human words and thought patterns. Explore what that parallel suggests.
- Cover inner speech research, people without an inner monologue, aphantasia, linguistic relativity, the language of thought debate, pre-verbal and animal cognition, chain-of-thought faithfulness, latent or non-verbal reasoning in models, and how alignment shapes model reasoning toward human patterns.

AI noticing it's being tested
- Research on models that can tell they're in an evaluation or test environment, and how they behave when they do.
- What the parallel suggests for hypotheses A and B, and how we would tell if we were in a test.

The case against
- Physics and computability arguments that the universe can't be simulated, such as energy and computing cost or Gödel-style limits, and the replies to them.

Who runs it, why, and so what
- Possible purposes: ancestor simulation, training environment, game, experiment.
- Nested simulations.
- What follows for ethics and meaning.
- Whether we could signal the simulators or get out.

Open search
- Find themes I haven't listed. I expect at least ten. Look in information theory, mathematics (unreasonable effectiveness, Gödel, computability limits), biology, cosmology, AI world models, game engine techniques that resemble physics (level of detail, lazy rendering), and fringe sources.

## Rules

- Every source must be a real link you opened. Never invent a citation, quote or result.
- Give each topic one evidence label: Established (the phenomenon is well supported), Contested, Anecdotal, or Speculation.
- The label covers the phenomenon. State the link to simulation theory separately, because a real experiment doesn't make the simulation reading real.
- Give each topic the strongest ordinary explanation or counterargument.
- Call out popular misreadings. For example, "observer" in quantum mechanics doesn't require a conscious mind.
- Prefer primary sources and serious reviews. Fringe sources are welcome when labelled.

## Output

Write `TOPICS.md` in this folder:

1. A ranked shortlist of the 10 topics to investigate first, with one line each on why.
2. The full list, grouped by the themes above plus any new ones. For each topic:
   - name
   - what it is, in two sentences
   - why it might point to a simulation
   - best counterargument
   - evidence label
   - 2 to 4 source links
   - 1 to 3 questions for the deep-dive
3. A map of connections between topics, especially anything that touches hypothesis A or B.
4. What you searched for and couldn't find or verify.

Stop after `TOPICS.md` and wait for me to choose which topics get a deep dive.
