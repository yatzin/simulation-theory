---
id: opn-15
title: Can life-like complexity grow from simple computed rules, and can anyone measure it?
covers: [opn-15, opn-16]
updated: 2026-12-22
phenomenon: {rating: Contested, reason: "Self-copying programs really do appear from random code in several toy systems, so that part is Established. Whether any score can tell life or selection from non-life is Contested: a proposed cut-off was broken by a mineral, and the maths is argued over."}
link: {rating: None, reason: "Easy replicators in toy code show that computation can make life-like things. They don't show our world is computed, and the one test aimed at real chemistry has been challenged."}
art: {file: opn-15.svg, alt: "Top: a bar with 40 percent filled, labelled 40 percent grew self-copying programs and 60 percent did not. Bottom: a number line of assembly index with a dashed line at 15 labelled proposed line for life, a pale dot at 2, and a yellow dot at 21 labelled mineral, no life.", caption: "Two results side by side. In 1,000 runs of random code, 40% grew self-copying programs. A mineral piece with no life in it scored 21 on a scale where 15 was proposed as the line for life."}
sources:
  1: {title: "Computational Life: How Well-formed, Self-replicating Programs Emerge from Simple Interaction", who: "Blaise Agüera y Arcas and seven co-authors, arXiv", year: 2024, url: "https://arxiv.org/pdf/2406.19108", read: part}
  2: {title: "Lenia: Biology of Artificial Life", who: "Bert Wang-Chak Chan, arXiv", year: 2019, url: "https://arxiv.org/pdf/1812.05433", read: part}
  3: {title: "Lenia and Expanded Universe (abstract page)", who: "Bert Wang-Chak Chan, arXiv", year: 2020, url: "https://arxiv.org/abs/2005.03742", read: abstract}
  4: {title: "Assembly theory explains and quantifies selection and evolution", who: "Sharma, Czégel, Lachmann, Kempes, Walker and Cronin, Nature", year: 2023, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10567559/fullTextXML", read: part}
  5: {title: "Identifying molecules as biosignatures with assembly theory and mass spectrometry", who: "Marshall, Mathis, Carrick and others, Nature Communications", year: 2021, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8144626/fullTextXML", read: part}
  6: {title: "Molecular assembly indices of mineral heteropolyanions: some abiotic molecules are as complex as large biomolecules", who: "Hazen, Burns, Cleaves, Downs, Krivovichev and Wong, Journal of the Royal Society Interface", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10878807/fullTextXML", read: part}
  7: {title: "Assembly Theory: What It Does and What It Does Not Do", who: "Johannes Jaeger, Journal of Molecular Evolution", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10978598/fullTextXML", read: part}
  8: {title: "On the Salient Limitations of the Methods of Assembly Theory and their Classification of Molecular Biosignatures", who: "Uthamacumaran, Abrahão, Kiani and Zenil, arXiv", year: 2024, url: "https://arxiv.org/pdf/2210.00901", read: abstract}
  9: {title: "Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution", who: "Abrahão, Hernández-Orozco, Kiani, Tegnér and Zenil, arXiv", year: 2024, url: "https://arxiv.org/pdf/2403.06629", read: abstract}
  10: {title: "Assembly theory and its relationship with computational complexity", who: "Kempes, Lachmann, Iannaccone, Fricke, Chowdhury, Walker and Cronin, npj Complexity", year: 2025, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12408342/fullTextXML", read: part}
  11: {title: "Investigating and Quantifying Molecular Complexity Using Assembly Theory and Spectroscopy", who: "Jirasek, Sharma, Bame, Mehr, Bell and others, ACS Central Science", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11117308/fullTextXML", read: abstract}
  12: {title: "Assembly theory", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Assembly_theory", read: part}
  13: {title: "Will the assembly theory imbroglio do anything for evolution?", who: "Philip Ball, Chemistry World", year: 2023, url: "https://www.chemistryworld.com/opinion/will-the-assembly-theory-imbroglio-do-anything-for-evolution/4018232.article", read: part}
  14: {title: "A new theory linking evolution and physics has scientists baffled, but is it solving a problem that doesn't exist?", who: "The Conversation", year: 2023, url: "https://theconversation.com/a-new-theory-linking-evolution-and-physics-has-scientists-baffled-but-is-it-solving-a-problem-that-doesnt-exist-216639", read: part}
---
## Hook

Yes for the first half, in toy worlds: random code, left to run, grew programs that copy themselves in 40% of 1,000 runs of one test. [1] Not yet for the second half: a score meant to separate life from non-life, with a cut-off at 15, was matched by a mineral subunit scoring 21. [6] Neither result says our world is computed.

## Verdict

Self-copying programs appearing from random code is a solid result in the systems tested. [1] Whether a single number can tell selection or life from chance is Contested. The score's authors say it can be measured in a lab. [5, 11] Critics say the cut-off fails and the maths adds nothing. [6, 8, 9] The authors reply that the maths is distinct. [10]

The simulation link is None. The results show that replicators are easy to get from computation. They don't show that our chemistry is computation, and the paper that tried to test real chemistry has been contested.

As of late 2026 I found no study that settles the dispute either way. I looked for work newer than the 2025 rebuttal [10] and found none, which may be a gap in my search.

## The theory

Two ideas sit on one page here. They share a theme (complexity from simple parts) and little else.

The first is artificial life from random soup. Take a large pool of random short programs, let random pairs run on each other's code, and see what happens with no goal set. The 2024 "Computational Life" paper from Google researchers reports that self-copying programs "tend to arise". [1] It ran this on an extended version of the minimal language Brainfuck, on Forth, and on emulated Z80 and 8080 chips. [1] The authors say the main driver is programs rewriting each other, with background random mutation helping but not required. [1]

Lenia is a different tool. It's a continuous cellular automaton, a grid where every cell holds a smooth number and one local rule updates it. [2] Its creator, Bert Chan, reports over 400 life-like "species" in 18 families that look like microscopic organisms. [2] If replicators are cheap in computation, then a simulated world could grow life without anyone designing organisms. That's the pitch for hypothesis A, many organisms from simple code.

The second idea is assembly theory, from the chemist Lee Cronin, the astrobiologist Sara Walker and colleagues. Take an object, count the fewest joining steps that build it from basic parts, and call that its assembly index. [4, 12] Then count how many identical copies exist. [4] The claim is that a complex object found in many copies is very unlikely without selection, so a high index plus high copy number points to life or another selecting process. [4, 5] For molecules, the authors say the index can be read from mass spectrometry and, in later work, from infrared and NMR spectra too. [5, 11]

## In plain words

Think of LEGO. A plain 2x4 brick takes one step. A castle built from standard pieces takes many. If you find thousands of identical castles on a beach, someone, or something, was building them; tides don't. Assembly theory is that intuition turned into a number.

The random soup is the opposite experiment: dump a bucket of bricks into a rattling box and see whether anything starts copying itself. In some boxes, it does.

The picture breaks in two places. Bricks have no chemistry, so a step count can't capture how easy a step is in real molecules. And a rattling box with a copy rule built in isn't a beach. In the soup tests the programs can already write to each other's memory, which is a rule the researchers chose. [1]

## Evidence for

### Self-copiers appeared from random code, with no goal

In the base Brainfuck-style test, the soup was usually 2 to the power 17 programs (about 131,000, my reading of the paper's "217") of 64 random bytes each. [1] Across 1,000 runs, 40% showed a jump to self-replicators within 16,000 rounds. [1] Forth did it faster and more consistently, with almost every run changing state within 1,000 rounds. [1]

### It also worked on real chip instructions

The Z80 test used a real 8-bit processor's instruction set, run as an emulator on a grid of random 16-byte programs. [1] Self-replicators using the chip's block-copy instructions appeared. [1] That matters because the languages weren't all invented for the study.

### Life-like complexity from one smooth rule

Lenia's single local rule produces patterns the author describes as fuzzy, resilient and adaptive, and says they resemble microscopic organisms. [2] The 2020 extension reports self-replication and "virtual eukaryotes" with internal division of labour, found by search in a richer version of the rule. [3]

### The assembly index separated samples in the first test

Marshall and colleagues calculated the index for several million molecules and ran mass spectrometry on samples from around the world, outer space and the lab. [5] They report that only biological samples gave values above a threshold, around 15. [5] Their model suggests a molecule scoring 15 to 20 would form by chance about once in 10 to the 23rd, one molecule in a mole of material. [5]

### The index can be measured

A 2024 follow-up reports three separate lab methods (NMR, tandem mass spectrometry and infrared) that estimate the index of an unknown molecule. [11] That's the authors' headline advantage over abstract complexity scores that can't be read off an instrument. [11, 12]

## Evidence against

### Most random soups made nothing, and one language made nothing at all

In the same 1,000-run test, roughly 60% of runs did not produce self-replicators in the allotted time. [1] A minimal language called SUBLEQ gave none, and the authors write "we were unable to catalyze the spontaneous emergence of self-replicators". [1] They suspect the shortest working replicator in that language is much longer, so a random chance of hitting one is far lower. [1]

### Replication isn't the same as open-ended evolution

The authors call their evidence that things get more complex after replicators appear "anecdotal". [1] My reading: a program that copies itself is life-like at the smallest scale only. The paper's own open questions are how much complexity can arise, and whether the evolution would look like nature's. [1]

### Lenia's species were mostly found by people

Chan's 2018 paper says the main way new species were found was interactive evolutionary computation, which needs a human to judge patterns. [2] The same paper lists self-replication as a life trait that Lenia has "yet to be discovered". [2] So "life from a random soup" describes Computational Life, not Lenia.

### A mineral broke the cut-off

Hazen's team showed that abiotic mineral subunits (heteropolyanions) range from 2 up to 21 on the molecular assembly index, with the highest in the rare minerals ewingite and ilmajokite. [6] They conclude the proposal is "an intriguing and testable concept" but that the claim only life reaches 15 is wrong. [6]

### Critics say the index is compression in new clothes

Uthamacumaran, Abrahão, Kiani and Zenil argue the method is a coding scheme "widely used by popular statistical compression algorithms" and does no better than simple ones. [8] A second paper from the same group goes further and claims the index is equivalent to Shannon entropy. [9] Note the group promotes its own complexity measures, so they aren't neutral. [9]

### Biologists say the paper over-reached

Jaeger calls assembly theory valuable but "not nearly as novel or revolutionary as claimed", and says it "detect[s] and quantif[ies] bias caused by higher-level constraints in some well-defined rule-based worlds". [7] The Conversation's evolutionary-biologist author writes "I had no idea we scientists grappled with this", about the Nature abstract's opening claim. [14]

### The authors' reply

Kempes and colleagues reply that the index is NP-complete to compute, so it sits in a different computational class from the compression methods the critics compare it to. [10] They also say approximating algorithmic complexity "is not, and was never, the goal of AT". [10] Both sides cite maths; I haven't judged which is right.

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Chan, Lenia [2] | 2019 | Search of a continuous cellular automaton for stable patterns | Over 400 species in 18 families | Life-like patterns; self-replication not found | Not tested by others in what I read |
| Chan, Lenia extension [3] | 2020 | Semi-automatic search in a richer version | Not given in the abstract | Self-replication and "virtual eukaryotes" reported | Not tested by others in what I read |
| Agüera y Arcas and others [1] | 2024 | Random-program soups in BFF, Forth, Z80 and 8080; SUBLEQ as a counterexample | 1,000 runs for the main tests | 40% of BFF runs grew replicators in 16,000 rounds; SUBLEQ none | Same group's own repeats across languages; outside repeat not found |
| Marshall and others [5] | 2021 | Assembly index of several million molecules, checked by mass spectrometry | Samples from Earth, space and the lab | Only biological samples scored above about 15 | Challenged by [6] |
| Sharma and others [4] | 2023 | Theory paper defining the "assembly" measure | Not a data study | Claims to explain and quantify selection | Disputed [7, 14] |
| Hazen and others [6] | 2024 | Calculated the index of mineral subunits | Mineral heteropolyanions | Abiotic structures reach 21 | Not tested by others in what I read |
| Jirasek and others [11] | 2024 | Estimating the index from NMR, tandem MS and infrared | Not given in the abstract | Index "reliably estimated" from spectra | Not tested by others in what I read |
| Uthamacumaran and others [8]; Abrahão and others [9] | 2024 | Mathematical comparison with compression algorithms | Not a data study | Equivalent to or no better than compression | Disputed by [10] |
| Kempes and others [10] | 2025 | Proofs about the index's complexity class | Not a data study | The index is NP-complete, so distinct from the compressors | Not tested by others in what I read |

The Computational Life paper's 1,000-run figures are the group's own. I found no independent rerun of them. The authors of [8] and [9] overlap, so those two papers aren't independent of each other.

## What people get wrong

The popular version on the left, and what the sources I opened say.

| The claim | What the source shows | Source |
|---|---|---|
| "Scientists made life from nothing in a computer." | Programs that copy themselves appeared in random code. The authors define life here as the rise and take-over of replicators, a narrow sense that a bacterium doesn't meet. | Agüera y Arcas and others [1] |
| "It happens every time." | About 40% of runs in the main test, and none in the SUBLEQ language. | [1] |
| "Lenia grows creatures from a random soup." | Lenia's species were mostly found by human-guided search. Self-replication was absent from the 2018 paper. | Chan [2] |
| "Assembly theory proves life has a number above 15." | A mineral subunit scores 21. The proposal is testable, and a test has contradicted it. | Hazen and others [6] |
| "Assembly theory was debunked." | A rebuttal paper argues the index sits in a different complexity class from the compressors it was compared with, and the disagreement is continuing. | Kempes and others [10] |
| "Assembly theory is just compression." | That's the critics' claim. The authors say approximating algorithmic complexity "was never" the goal. | [9]; [10] |
| "Biologists agree the Nature paper is nonsense." | Jaeger writes it has merit, and that the framing and hype were the larger problem. | [7] |
| "A simulated world could cheaply grow life, so ours is likely simulated." | The results show replicators are easy in the substrates chosen. They don't connect to our physics. | My reading of [1] |

## People and story

Blaise Agüera y Arcas and most co-authors are on Google's "Paradigms of Intelligence" team, and the 2024 paper comes from it. [1] The soup idea builds on older tools. Tierra and Avida both started from a hand-made ancestor program, and Fontana's earlier lambda-calculus gas also showed simple replicators. [1] The new paper starts from pure noise.

Bert Chan, based in Hong Kong, published Lenia as a single-author paper and kept extending it. [2, 3]

Lee Cronin leads a chemistry group at the University of Glasgow and proposed the idea in 2017, working with Sara Walker's team at Arizona State from 2021. [12] The 2023 Nature paper drew an unusual reaction. Philip Ball wrote that evolutionary biologists "expressed outrage", with some calling it a Trojan horse for creationism. [13] Jaeger, an evolutionary biologist, thought the shouting hadn't been backed by argument but still faulted the paper's "hype". [7] The Hazen paper's acknowledgements thank Sara Walker for a review of an early version, so the exchange was at least partly civil. [6]

Hector Zenil and Felipe Abrahão lead the compression critique, and their group builds competing complexity measures. [9] That doesn't make them wrong, but a reader should know the interest.

## Existing media

I haven't watched or listened to any video or podcast on these topics. I opened two articles, and what I know about them is not evidence.

Philip Ball's Chemistry World column (October 2023) covers the first weeks of the Nature paper's reception and its social-media outrage; I read only the opening. [13] The Conversation's piece by an evolutionary biologist (November 2023) asks if the theory solves a problem biologists don't have. [14] Both are about the dispute, not the maths.

Overdone, in my view: "a theory of everything that unites physics and evolution". The Conversation quotes that headline and the reaction to it. [14] What I couldn't find is a piece putting the Computational Life numbers (40% of runs, a counterexample language) next to the assembly-index cut-off and its challenge. I haven't searched video sites.

## What would prove it wrong

### Already tried

- Check the proposed life cut-off against abiotic chemistry. Mineral subunits reached 21. [6]
- Compare the index with compression algorithms by proof. Two papers say it matches them; a third says it doesn't. [8, 9, 10]
- Look for self-replicators in a minimal language. SUBLEQ gave none. [1]

### Not yet run

- An independent rerun of the 1,000-run soup tests, with the languages and mutation rates picked by someone who didn't write the paper. [My suggestion.]
- A blind test: give the assembly-index method a mixed set of natural, lab-made and abiotic complex molecules, with the labels held by a third party, and score the misses. [My suggestion; [5, 6] are the two sides.]
- A soup run that tracks whether complexity keeps growing for millions of rounds, not 16,000, or stalls. [My suggestion; [1] lists this as an open question.]
- A simulation-specific test: no one has proposed one for these results. If our world were a computed soup, the question would be whether some rule of our physics makes replicators easier than in a random rule set. I don't know of work on it.

## Rabbit holes

- What counts as "life" for the soup? The paper uses the rise of self-copying as the line between pre-life and life. [1] That's a choice, not a finding.
- Tierra and Avida, the older digital-life systems, used hand-made ancestors; the 2024 paper is the first in this thread to start from noise. [1]
- If a simulator wanted cheap organisms, a soup could be cheaper than designing them. That's my speculation; no source here argues it. See [OPN-5](opn-5-learned-worlds.md) for learned worlds and the cost question, and [PHY-10](phy-10-digital-physics.md) for the idea that physics itself is computation.
- Jaeger says assembly theory can "check whether something unexpected is going on" in any computational model world. [7] Applied to a simulation, that would mean scanning a world for objects too complex for its basic rules to make alone. That's a bridge nobody in these sources builds.
- Hypothesis A, a language model driving a persona: a population of model-run agents could be seeded in a soup-like way. See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md). That link is my speculation, and I found no study of it.

## Content kit

### 60-second script

Can life come out of simple code? Sort of, in a toy.

In 2024 Google researchers filled a computer with random programs and let them run on each other's code. [1] No goal, no fitness score. In 40% of 1,000 runs, programs that copy themselves took over. [1] In one very minimal language, nothing did. [1]

Then comes the harder question: can you put a number on life? Chemists proposed one. Count the fewest steps to build a molecule, and anything at 15 or above found in large amounts is a sign of life. [5] In 2024 a team showed a mineral scoring 21. [6]

Critics say the number is just compression. The authors say it's not. [9, 10]

Does that mean our world is code? No. It shows life-like copying is easy in some rule sets. It doesn't tell us ours is one.

### Slide outline

1. Title over the two-bar picture
2. Random programs, no goal [1]
3. 40% of 1,000 runs [1]
4. The language where nothing happened [1]
5. Lenia, and who found its species [2]
6. LEGO and the assembly index [4, 12]
7. The proposed line at 15 [5]
8. The mineral at 21 [6]
9. Compression critics versus the reply [8, 9, 10]
10. Why it doesn't say we are simulated
11. Rating: Contested, simulation link None

### Short quotes

Each is matched against its source by the page checker.

> "self-replicators tend to arise" [1]

> "we were unable to catalyze the spontaneous emergence of self-replicators" [1]

> "an intriguing and testable concept" [6]

> "not nearly as novel or revolutionary as claimed" [7]

> "approximating K is not, and was never, the goal of AT" [10]

> "Evolutionary biologists in particular have expressed outrage" [13]

> "I had no idea we scientists grappled with this" [14]

### Visual ideas

- The two-bar picture at the top. Drawn for this project, so it's free to use.
- A grid of 1,000 small squares, 400 filled. Needs drawing; uses [1].
- A number line of assembly index with the proposed cut-off and the 21-point mineral. Done in the top picture; a larger version needs drawing; uses [5, 6].
- The "abracadabra" step-count example, from the Wikipedia article. Needs drawing; uses [12].
- Journal figures and photos belong to their publishers. Ask before reusing.

## Sources and gaps

What I couldn't open or settle:

- The Nature 2023 paper's own page returned a bot challenge and didn't open. I read the open-access copy through Europe PMC, in part. [4]
- Uthamacumaran and Abrahão were read as abstracts and introductions. I haven't checked their proofs or experiments. [8, 9]
- Jirasek 2024 was read as an abstract. The first fetches of that paper and of Jaeger's essay returned errors before they opened. [7, 11]
- The Chemistry World column opened with only its opening paragraphs. [13]
- I read the Computational Life paper in part: abstract, method summaries, the 1,000-run figures and the discussion. The soup size comes from text my reader garbled as "217", which I take to be 2 to the power 17. [1]
- Apart from Kempes 2025, I didn't open the authors' other replies (a 2024 preprint answering the Hazen paper turned up in a search and I didn't read it), and I found no independent field test of the assembly index.
- I opened no video, podcast or book.
- Status for 2026: I found no work newer than the 2025 rebuttal, and no independent rerun of Computational Life. That could be a gap in my search.
