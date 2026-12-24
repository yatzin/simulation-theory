# opn-15 notes: Can life-like complexity grow from simple computed rules, and can anyone measure it?

## Editorial change summary
- Original problems: verdict first; terms (assembly index, soup, hypothesis A) used before explained; evidence split into for/against lists that mixed two unrelated topics; two claims overstated (mineral "broke" the cut-off; Lenia species "not from a soup"); the published dispute over the mineral result was missing.
- New order: soup set-up, takeover and controls, other languages, is it alive, Lenia, assembly index, real samples, mineral challenge and replies, compression dispute, table, tests, simulation question.
- Added: eight pictures; the control runs from source [1]; how mass spectrometry reads the score [5]; the published exchange over the mineral result (new sources 15 and 16).
- Rating reason text: phenomenon reason no longer says the cut-off "was broken by a mineral" (now: challenged by calculations, disputed by the theory's authors). Link reason drops "the one test aimed at real chemistry has been challenged" (not a simulation test) and says no study offers a test. Ratings unchanged.
- Front matter `art` replaced: the old `opn-15.svg` shows results a reader of the hook can't yet read, and its "mineral, no life" label overstates. The file is still in docs/.

## Research and accuracy flags
- MOST SERIOUS. The original article (and `topics/new-themes.md` OPN-16, and `docs/opn-15.svg`) present the mineral result as having broken the threshold, with no mention that Walker, Cronin and colleagues published a rebuttal and Hazen's team a reply (J R Soc Interface, November 2024). Now covered [15, 16]. Other pages or the index card that repeat "a mineral scored 21" should be checked.
- Hazen's two papers don't fully agree on the direction of error. The 2024 paper [6] calls the split-branch count (21) an upper bound and the exact count 18; the reply [16] says the calculated values are minima and speaks of values "greater than 20". The article reports the paper's two numbers only. A chemist who knows the MA calculator could settle it.
- Walker et al [15] say no AT literature ties "~15" to a universal threshold. Marshall 2021 [5] does present 15 as a way to identify living systems. The article reports both positions without judging.
- Controls: paper says runs without mutation transition "roughly" as often as the default (Figure 6) and about 50% with no noise at all (Figure 7); its Figure 6 heat map was not readable in text extraction. Article says "about as often or more".
- "Takeover" in the 40% figure is detected by the authors' complexity score, not by inspecting programs.
- Source [1] is an arXiv preprint; no peer-reviewed version was checked. No outside rerun found by the original search.
- Source [2] front matter says year 2019 (v3); first posted 2018. The article says both.
- [8] and [9] used as abstracts only, as marked.
- Wikipedia [12] says Cronin argued in 2021 that polyoxometalates could have indices above 15 through autocatalysis. It bears on the mineral dispute, is unclear as worded, and the Cronin 2021 piece wasn't opened. Not used.
- `topics/new-themes.md` ties the soup work to "hypothesis A" (language models driving organisms). The sources don't support that link; dropped from the article.
- Original rabbit hole says the 2024 paper is "the first in this thread to start from noise". The paper itself cites earlier random-start work. Kept intact below as moved material; don't reuse.
- The moved content kit and script still say a mineral "scoring 21" settles the cut-off. Revise them before any use.

## Dropped or changed claims
Full ledger in the session scratch folder (roll/opn-15/ledger.md).
- CHANGED CONCLUSION (about the score, not the simulation link): "a mineral broke the cut-off" is now "calculations challenged it; disputed; neither side has instrument measurements of the clusters".
- CHANGED: "Lenia's species were mostly found by people / soup describes Computational Life, not Lenia" now says human-guided search was the main route, and some forms did emerge from random patches [2].
- CHANGED: "the new paper starts from pure noise" (as novelty) now says earlier experiments also did; the paper's addition is self-modification as the main route [1].
- CHANGED: NP-complete reply now includes the authors' concession that the index shares a class with optimal compression [10].
- CHANGED: Jaeger on hype softened to the source's "may explain some".
- DROPPED: hypothesis A pitch; 8080 mention; Hazen's thanks to Walker (misleading about tone after the public dispute); table "Size" column; Chan as single author; LEGO 2x4 example.
- Simulation link: unchanged (None).

## Cold-reader assessment
- "Is the score anything new?" is still the hardest section: compression, Shannon entropy and difficulty classes are explained only lightly.
- "A challenge from minerals" asks the reader to hold two rounds of argument.
- The soup sections and the abracadabra example should be easy to follow from the pictures.

## Moved from the article
### Content kit

### 60-second script

Can life come out of simple code? Sort of, in a toy.

In 2024 Google researchers filled a computer with random programs and let them run on each other's code. [1] No goal, no fitness score. In 40% of 1,000 runs, programs that copy themselves took over. [1] In one very minimal language, nothing did. [1]

Then comes the harder question: can you put a number on life? Chemists proposed one. Count the fewest steps to build a molecule, and anything at 15 or above found in large amounts is a sign of life. [5] In 2024 a team showed a mineral scoring 21. [6]

Critics say the number is just compression. The authors say it's not. [9, 10]

Does that mean our world is code? No. It shows life-like copying is easy in some rule sets. It doesn't tell us ours is one.

#### Slide outline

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

#### Short quotes

Each is matched against its source by the page checker.

> "self-replicators tend to arise" [1]

> "we were unable to catalyze the spontaneous emergence of self-replicators" [1]

> "an intriguing and testable concept" [6]

> "not nearly as novel or revolutionary as claimed" [7]

> "approximating K is not, and was never, the goal of AT" [10]

> "Evolutionary biologists in particular have expressed outrage" [13]

> "I had no idea we scientists grappled with this" [14]

#### Visual ideas

- The two-bar picture at the top. Drawn for this project, so it's free to use.
- A grid of 1,000 small squares, 400 filled. Needs drawing; uses [1].
- A number line of assembly index with the proposed cut-off and the 21-point mineral. Done in the top picture; a larger version needs drawing; uses [5, 6].
- The "abracadabra" step-count example, from the Wikipedia article. Needs drawing; uses [12].
- Journal figures and photos belong to their publishers. Ask before reusing.

### Existing media

I haven't watched or listened to any video or podcast on these topics. I opened two articles, and what I know about them is not evidence.

Philip Ball's Chemistry World column (October 2023) covers the first weeks of the Nature paper's reception and its social-media outrage; I read only the opening. [13] The Conversation's piece by an evolutionary biologist (November 2023) asks if the theory solves a problem biologists don't have. [14] Both are about the dispute, not the maths.

Overdone, in my view: "a theory of everything that unites physics and evolution". The Conversation quotes that headline and the reaction to it. [14] What I couldn't find is a piece putting the Computational Life numbers (40% of runs, a counterexample language) next to the assembly-index cut-off and its challenge. I haven't searched video sites.

### Rabbit holes

- What counts as "life" for the soup? The paper uses the rise of self-copying as the line between pre-life and life. [1] That's a choice, not a finding.
- Tierra and Avida, the older digital-life systems, used hand-made ancestors; the 2024 paper is the first in this thread to start from noise. [1]
- If a simulator wanted cheap organisms, a soup could be cheaper than designing them. That's my speculation; no source here argues it. See [OPN-5](opn-5-learned-worlds.md) for learned worlds and the cost question, and [PHY-10](phy-10-digital-physics.md) for the idea that physics itself is computation.
- Jaeger says assembly theory can "check whether something unexpected is going on" in any computational model world. [7] Applied to a simulation, that would mean scanning a world for objects too complex for its basic rules to make alone. That's a bridge nobody in these sources builds.
- Hypothesis A, a language model driving a persona: a population of model-run agents could be seeded in a soup-like way. See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md). That link is my speculation, and I found no study of it.

### Source access notes

What I couldn't open or settle:

- The Nature 2023 paper's own page returned a bot challenge and didn't open. I read the open-access copy through Europe PMC, in part. [4]
- Uthamacumaran and Abrahão were read as abstracts and introductions. I haven't checked their proofs or experiments. [8, 9]
- Jirasek 2024 was read as an abstract. The first fetches of that paper and of Jaeger's essay returned errors before they opened. [7, 11]
- The Chemistry World column opened with only its opening paragraphs. [13]
- I read the Computational Life paper in part: abstract, method summaries, the 1,000-run figures and the discussion. The soup size comes from text my reader garbled as "217", which I take to be 2 to the power 17. [1]
- Apart from Kempes 2025, I didn't open the authors' other replies (a 2024 preprint answering the Hazen paper turned up in a search and I didn't read it), and I found no independent field test of the assembly index.
- I opened no video, podcast or book.
- Status for 2026: I found no work newer than the 2025 rebuttal, and no independent rerun of Computational Life. That could be a gap in my search.

Added in this rewrite: sources 15 and 16 opened through Europe PMC (status 200, logged in sources/opn-15.tsv); also the arXiv preprint of 15 (2406.06826) and the Europe PMC search record. The PubMed page returned 203 and was not used.

### Other

#### Verdict (original)

Self-copying programs appearing from random code is a solid result in the systems tested. [1] Whether a single number can tell selection or life from chance is Contested. The score's authors say it can be measured in a lab. [5, 11] Critics say the cut-off fails and the maths adds nothing. [6, 8, 9] The authors reply that the maths is distinct. [10]

The simulation link is None. The results show that replicators are easy to get from computation. They don't show that our chemistry is computation, and the paper that tried to test real chemistry has been contested.

As of late 2026 I found no study that settles the dispute either way. I looked for work newer than the 2025 rebuttal [10] and found none, which may be a gap in my search.

#### What would prove it wrong (original)

### Already tried

- Check the proposed life cut-off against abiotic chemistry. Mineral subunits reached 21. [6]
- Compare the index with compression algorithms by proof. Two papers say it matches them; a third says it doesn't. [8, 9, 10]
- Look for self-replicators in a minimal language. SUBLEQ gave none. [1]

##### Not yet run

- An independent rerun of the 1,000-run soup tests, with the languages and mutation rates picked by someone who didn't write the paper. [My suggestion.]
- A blind test: give the assembly-index method a mixed set of natural, lab-made and abiotic complex molecules, with the labels held by a third party, and score the misses. [My suggestion; [5, 6] are the two sides.]
- A soup run that tracks whether complexity keeps growing for millions of rounds, not 16,000, or stalls. [My suggestion; [1] lists this as an open question.]
- A simulation-specific test: no one has proposed one for these results. If our world were a computed soup, the question would be whether some rule of our physics makes replicators easier than in a random rule set. I don't know of work on it.

## QC pass

- Typos-off runs: 'about as often or more' to 'about as often'; the paper says roughly the same frequency [1].
- 'Each line below' changed to 'Each entry'.
- No vanished cited claims or citation errors found.
- MOST SERIOUS: removed the claim that Walker and colleagues suggest Hazen's team measure its mineral clusters. Their comment says these values are probably not experimentally observable and the mineral threshold is not currently testable [15]; the text now says so.

## Final pass
- US spelling fixes: 1. No consistency changes.
