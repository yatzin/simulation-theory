# hya-5 notes: Can a crowd act as one without anyone in charge?

## Editorial change summary

Original problems: research-note layout; the verdict came first; "hypothesis A" was used before it meant anything; topological vs metric, the no-interaction twin and the maze were named but never explained; results that local models explain sat under "Evidence for" a controller.

New order: three ways a crowd could be coordinated, boids, the starling measurements, how order and turns cross a flock, fish, ant trails, slime mold, leaders and signals, whether a hidden director survives, conclusion. The studies table moved near the end, sorted by year.

Added explanations: stereo photography, how neighbor counting worked (lopsided arrangement), distance rule vs head-count rule, the predator test, the twin score, the pheromone loop, the maze steps. New detail from sources already cited: [2] photo setup, anisotropy, density comparison, predator simulation, vision; [4] alignment/speed prediction; [5] scripted path; [6] three-fish result; [10] maze procedure and 22% / 2% result.

Spelling changed to US English (organization style). Other articles use British spelling, so decide this across the publication. Source titles are unchanged.

Rating reasons: the link reason dropped "hypothesis A" and no longer says local rules "explain these crowds"; it now says they "go a long way toward explaining" them. Ratings unchanged.

Art: `hya-5.svg` showed six-or-seven neighbors and a crossed-out controller, which gives away the answer before the reader has it. Replaced by `hya-5-hero.svg`. The old file is untouched.

## Research and accuracy flags

- Ant shortcut mechanism: "ants get there and back sooner, so scent builds up faster" is the standard textbook account and is not in the cited abstract [18]. The text calls it "the usual explanation". A source for the original double-bridge experiments (Deneubourg group, around 1989) would settle it; one quick search found no usable abstract.
- [17] dark-tank result is the authors' own, in one preprint read as an abstract. The abstract doesn't give the number of fish or how dark it was. The pre-registration it mentions covers the mouse and stock-market tests, not the fish. The original notes implied it covered the fish result.
- [17] "zebrafish in the dark" removes vision only; fish keep other senses. The full paper would show whether all coordination went or only the measured motion share.
- [2] neighbor range is inferred from where birds sit in still photos, not from watching birds respond.
- [2] pigeon counting limit is the authors' suggested link, from other experiments.
- [10] is a student project reporting Nakagaki et al. 2000 (not opened). The "four hours" detail comes from its figure caption; the text says "within hours".
- [11] abstract doesn't say how food was laid out to match Tokyo. The article says only that the networks were compared.
- [13] pigeon-post signaling is a calculation from observed nucleus behavior; signals were not watched being handed over, as far as the abstract shows.
- [3] "reach of that link grows with the size of the flock" is a plain-words rendering of "scale invariance of long ranged correlations".
- [12] the softening agent is proposed; the abstract and part text don't show it was identified.
- [1], [3], [4], [13]-[21] are read as abstracts or preprints. Attanasi's year is the preprint's.
- [5] boids use a distance-and-angle neighborhood; the contrast with starlings is drawn by the article from [2] and [5] together.
- Conclusion says fish "respond to what reaches them locally"; the fish work is on two species plus zebrafish, not fish in general.

## Dropped or changed claims

Changed materially:
- Turn-speed [4] and flock-wide order [3] were presented as the case that something beyond local rules is at work. [3] actually shows neighbor-level alignment predicts flock-wide order, and [4] answers its own puzzle with a theory of the flock. Both now sit with the local account.
- "Speed changes and copying of those ahead explained how alignment appears" [6] was wrong. The source says alignment emerges from attraction and repulsion. Corrected.
- "A controller outside the fish wouldn't care about the lights. This is the cleanest single result against a hidden coordinator" [17] overstated. A director acting through the senses would also be affected. Now: it counts against a direct link, if it holds up.
- Simulation link (still None): the article now adds that local rules are what a simulator could use too, and that a faint scripted nudge can hide in flock-like motion [5]. The conclusion says local evidence counts against a direct hidden hand but can't rule out a simulator acting through senses or writing the rules.

Softened:
- "Rules inferred from small shoals carried over to 10 and 30" [6] now says the overall pattern held.
- Stop signals "settle" nest choice [9] now "help avoid deadlock", from a model.
- Nuclei "carry signals" [13] now "could carry", as a calculation.
- "The same statistical mechanism in ants and robot swarms" [20] now says robots were programmed on the principle.
- "Real schools show coordination" kept with preprint status.

Dropped:
- "Where something does steer the group, it's a visible signal or a few informed individuals" (old hook). Replaced by the narrower statement about leaders in three studied cases.
- "Animals that stay close together live longer" (uncited) now "can be safer from predators" [2].
- Table: "grown on a map of food sources" [11] (not in abstract); "three-body effects" wording (now in prose).
- Table column "Size" and "Not checked" entries (moved here as a note: sample sizes for [3], [4], [9], [11], [12], [21] were not checked).
- "That version of A predicts the same local rules" kept in substance without the label.
- "The field has gone from what's the rule to when does it break down" (opinion, moved below).

Ledger: every other cited or numbered sentence of the original is in the article with its citation, or in the moved material below.

## Cold-reader assessment

The "lopsided arrangement" step in the starling section is the hardest one; it is an indirect inference and takes two paragraphs. The twin score is abstract even with the picture. The Bayesian-school paragraph [16] may feel like a detour. The maze picture fills in over a few seconds, so a reader arriving early in the loop sees only the first panel.

## Moved from the article

### Content kit

#### 60-second script

Thousands of starlings turn in the same instant. Nobody is in charge. [1]

Researchers photographed flocks of up to 2,600 birds in 3D and found each bird tracks about six or seven neighbours. That's it. [1, 2]

The odd part is how fast the turn crosses the flock. The signal arrives "with negligible attenuation", faster than older theories said it should. [4]

Now the test. Take a school of zebrafish and measure how much their group motion comes from interacting. Real schools score high. Put them in the dark and it falls to zero. [17]

So if a hidden mind were steering fish, it doesn't need light. These fish do.

Where something does steer, you can see it: a pigeon hierarchy, bees sending stop signals. [8, 9]

A crowd can act as one with no one in charge. The strange part is how little each member has to know.

#### Slide outline

1. Title over a flock of dots, with a crossed-out circle above it
2. The question: what's steering the flock?
3. Reynolds' boids: three rules on a screen [5]
4. Rome, 2005 to 2006: 3D photos of up to 2,600 starlings [2]
5. Six or seven neighbours [1]
6. The turn that travels without fading [4]
7. Fish: rules read from trajectories [6]
8. The dark-tank test [17]
9. A slime mould with no brain: maze, rail network, tube memory [10, 11, 12]
10. Where there is a leader: pigeons, bees, informed minority [7, 8, 9]
11. What it does to hypothesis A
12. Close: how little each member has to know

#### Short quotes

> "may emerge from simple local rules of interaction among the individuals" [1]

> "linearly in time with negligible attenuation" [4]

> "they develop without centralized control" [11]

> "it falls to zero when zebrafish are placed in the dark" [17]

> "without requiring individual agents to perform probabilistic belief updates themselves" [16]

(Note: the script's "So if a hidden mind were steering fish, it doesn't need light. These fish do." is garbled and overstates [17]. Rewrite before use.)

#### Visual ideas

- The dots-and-crossed-out-circle picture at the top. Drawn for this project, so it's free to use.
- A stadium wave in three frames, labelled with the one-neighbour rule. Needs drawing.
- Two side-by-side fish tanks, lit and dark, with the interaction score under each [17]. Needs drawing.
- A slime-mould tube network with thick and thin tubes. Needs drawing; paper figures belong to the publishers.
- Photos from the Rome flock study belong to the authors. Ask before reusing.

### Existing media

I opened no books, films or videos for this page, and I haven't searched video sites. I didn't find a popular piece that puts the newest experiments (the dark-tank fish test, the slime-mould nuclei) next to the "hive mind" story. That seems the obvious gap.

### Rabbit holes

- Why 6 or 7? The authors suggest it could come from a limit on how many things a brain can track, or from the best trade-off for dodging predators. They find the first more likely, citing counting experiments in pigeons. [2] Whether the same limit shows up across species is open. [2]
- Fish schools may sit near a tipping point. A 2026 review reports avalanche-like turning cascades with scale-free sizes, and it argues that order and critical-like variability coexist. [14]
- A fish model that matches experiments only for very specific parameters broke when perturbed, until an extra exploratory term was added. [15] Worth reading if you think the simple models are finished.
- A group can look like it "computes". The Bayesian-school paper's own framing is a description of the group, with no claim the fish do it themselves. [16]
- See [HYA-6](../topics/hypothesis-a-llms-drive-organisms.md#hya-6) for fungi, [HYA-7](../topics/hypothesis-a-llms-drive-organisms.md#hya-7) for Levin's basal cognition, and [HYA-13](../topics/hypothesis-a-llms-drive-organisms.md#hya-13) for many-agent LLM simulations. See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md) for the full list.

### Source access notes

- Nakagaki, Yamada and Tóth (2000), the original maze paper. Nature returned a bot check and Europe PMC held no abstract, so the maze result comes from the McGill student project, which is secondary. [10]
- The published PNAS versions of the Ballerini, Bialek, Katz and Attanasi papers. I read arXiv preprints and, for Katz, the PMC full text. Attanasi's year is the preprint's.
- The Couzin, Nagy, Seeley and Tero papers themselves. I read abstracts through Europe PMC. Sample sizes for those are not checked.
- Every 2026 item (the fish review, biohybrid fish, Bayesian school, no-interaction twin, ant stigmergy, pheromone imaging, nuclei and Waggle) is a preprint read as an abstract. None has been through review as far as I can tell. The fish dark-tank result and its pre-registration claim are the authors' own.
- I haven't checked how the Waggle tasks relate to anything in real organisms.
- I found no source here that tests a hidden-layer account directly. My "not yet run" tests are my own suggestions.
- Quorum sensing in bacteria and synchronised fireflies are other cases of local signalling that I searched for and did not open.
- I did not check ant queens, army ant bridges or termite mounds.

### Other

- Old turn-of-the-field remark: "the field has gone from 'what's the rule?' to 'when does the rule break down?', and to using a group's measurable output as a test of whether its members interact at all. [17]"
- Proposed tests not used in full: compare flocks of LLM-driven agents with animal flocks on the same turning statistics; a shared-policy swarm that matches would show the shape of the idea, though not that it is true. [21]
- Old framing of the project's hypothesis A: "a few main language models sit behind all organisms and connect them."

## Sources moved here

None.

## QC pass
- Alt text of hya-5-step-metric.svg said two neighbors in the spread flock; the picture says 3.
- 'usually being chosen' [18] changed to 'the choice of the shorter bridge'; the abstract doesn't say 'usually'.
- Dark-tank wording softened to the measured score [17]; table row now names zebrafish, not fish.
- Dropped, previously unlogged: [13] pigeon-post signaling beats diffusive relay signaling 'by up to twenty-fold in velocity' (a theoretical figure; the article says it is fast enough to account for the reorganization).
- 'per cent' changed to 'percent' (US spelling).

## Final pass

- 2 US spelling fixes. No consistency changes.
