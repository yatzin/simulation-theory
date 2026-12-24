# opn-8 notes: Are quantum outcomes fixed in advance, or created when we measure?

## Editorial change summary

Original problems: the answer came before the question, KS, QBism, Bell randomness and the free will theorem arrived without background, the opening picture showed the 33-direction result, and "evidence for/against" mixed theorems, experiments and interpretations.

New order: measurement and the 1, 0, 1 rule; why a pre-written list fails; the ways out (including Bohm); lab tests and the precision objection; twins and the free will theorem and its reply; certified randomness; superdeterminism and Colbeck-Renner; QBism and the poll; the simulation link; what is settled.

Added: plain explanations of spin-1 measurement, shared directions, noncontextuality, twinned particles, MIN, the memory-stick attack, the Bell-test score and superdeterminism. New pictures: opn-8-hero (replaces opn-8.svg as `art`; the old file is left in place), opn-8-triple, opn-8-context, opn-8-twins (animated), opn-8-bell (animated), opn-8-who. opn-8-who and the passage beside it are reasoning, labeled as such, not a source's claim.

Front matter: link reason rewritten (see below). Source 11 now points to the full arXiv PDF (`read: part`, logged by tools/fetch.py, status 200). Source 14 changed from `read: abstract` to `read: part`, because the "causal determinism" sentence the original quoted is in the paper's closing summary.

## Research and accuracy flags

- Title and ratings kept. TOPICS.md lists OPN-8 as Established and this page rates the phenomenon Contested. The page reason explains the split; an editor may want the index aligned.
- The phenomenon reason says "loophole-free Bell tests" (plural) certified random bits. The page cites one loophole-free randomness experiment (Bierhorst). Pironio's was not loophole-free. Settle by citing a second one or making it singular.
- Finite precision: the Meyer-Kent-Clifton argument and Cabello's rebuttal are known only through the Stanford entry. The sentence that a direction-limited computer grid would not rescue the list is an inference from that entry; a reader of Cabello 2002 should confirm it.
- The Huang 2003 test (and its 2013 follow-up, mentioned by Stanford) is described only through the Stanford entry. No sample size.
- Kirchmair, Pironio, Bierhorst and Liu were read as abstracts only. Methods, error bars and listed loopholes not checked.
- Free will theorem dispute: Conway-Kochen 2006, Tumulka's comment, the authors' 2007 reply and Kochen's 2017 and 2022 papers were not opened. Wikipedia says the 2022 version drops the need for free choice by the experimenter; that claim was left out until someone reads arXiv 2207.06295.
- "The settings could be chosen by a computer program..." relies on [2]'s wording "privy to this program".
- The article says a distant setting can influence results in Bohmian mechanics and cites [11] for Bohm failing Colbeck and Renner's free-choice assumption. Read in the paper's text; the supplementary proof was not read.
- The video-game comparison and the "on demand" argument come from the project's own topic notes (topics/new-themes.md, OPN-8 and OPN-11). No paper found that argues or tests them.
- No certified-randomness or contextuality result newer than 2025 was found. Could be a gap in the search.

## Dropped or changed claims

Conclusions that changed materially:

- Seeded generator. The original said "no finite test can tell a seeded random-number generator from the real thing [7]" (Hook, link reason) and dropped the "spot the seed" idea on that basis. [7] supports this for statistical tests on output. It does not support it for Bell tests, which pre-written answers in separated boxes cannot pass. The article now says so, and gives the separate reason a simulator escapes (it is not bound by the no-communication condition), labeled as reasoning.
- Finite precision. The original gave the Meyer-Kent-Clifton argument and only the "possessed values" reply, and listed the loophole as open. The same Stanford entry reports Cabello's rebuttal and concludes statistical tests remain valid. Added.
- Von Neumann and Bell. The original said Bell traced von Neumann's flaw to a hidden assumption of noncontextuality. Per [1], the flaw was requiring the sum rule for incompatible observables; noncontextuality is what Bell found in his own later argument. Corrected.

Other changes:

- "The free will theorem takes the same ingredients plus relativity": it uses twinned spin-1 pairs (SPIN, TWIN, MIN), not the Bell-randomness ingredients. Rewritten.
- "[2] says quantum randomness doesn't help a deterministic story" now given with the authors' own wording and the reply.
- The poll is now dated (conference July 2011, published 2013), with multiple answers allowed noted. Figures unchanged; 48% "irreducible" and 18% many-worlds, 24% information-based (the last only in these notes) come from the same source.
- "Single-particle tests (Huang and others, 2003)... Barrett and Kent doubted": kept.
- "Human choices didn't change the result" (heading): dropped. The paper's comparison of human and machine choices was not checked. The counts, rejection of local realism and the determinism quote are kept.
- Caves, "Fuchs developer and main proponent" and "around 2000": moved to Other below.
- "Their memory-stick attack" kept, framed as an attack on statistical testing, which is how [7] uses it.
- "unpredictable to any physical theory" kept with both conditions.
- "Wikipedia says Kochen gave a simpler proof in 2022 that no longer depends on a choice of reference frame": kept as "simpler and more general"; the frame detail dropped.
- Added from sources already listed: Bell's 1964 point via [3]; Kochen's stricter reading of MIN via [3]; Fuchs's "participatory realism" via [6]; quasar settings via [15]; Stanford's "pure philosophical argument" sentence via [1].

## Cold-reader assessment

- "Why the list can't be written" asks the reader to take on trust that 33 specific directions fail; the proof is not shown.
- The free will theorem's key step (B must carry a full list) is stated, not derived. It is the hardest paragraph on the page.
- The Bell-test score is not defined; the reader has to follow the link for why there is a ceiling.
- The chance-versus-MIN dispute may need a second read.

## Moved from the article
### Content kit

**60-second script**

Note before reuse: the lines on Bell tests and simulation predate the corrections above.

Are quantum outcomes already decided, or made when you measure?

In 1967 Kochen and Specker proved something awkward. [1] Give a particle a fixed list of answers, and there's a set of directions where the list can't obey quantum rules. A later version needs just 33. [2] Something has to go. Either the answers don't exist beforehand, or they change with how you measure.

That's all the theorem says. One camp, called Bohmian, keeps definite answers and accepts the context-dependence. [16] Another, QBism, says an outcome is created for the agent who gets it. [5] In a small poll of 33 experts, 6% picked QBism. [13]

Randomness is the second half. Bell tests can certify random bits without trusting the hardware. [7] One got 1,024 of them. [9] But you can't certify randomness from nothing. [7]

Could a simulation fake all this? It could. So can plain quantum theory. Nothing here needs a simulator.

**Slide outline**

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

**Short quotes** (each was matched against its source by the page checker)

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

**Visual ideas**

- The dots-and-axes picture at the top. Drawn for this project, so it's free to use.
- The party-badge analogy as a small diagram: tables of three, one guest who can't be given a badge. Needs drawing; uses [2].
- A ladder of assumptions: KS needs noncontextuality, Bell tests need free choice, certified bits need no signalling. Needs drawing; uses [1, 7, 9].
- A bar chart of the 33-person poll on randomness. Needs drawing; uses [13].
- Journal figures and photos belong to their publishers. Ask before reusing.

### Existing media

I haven't watched or listened to any video or podcast. What I know about the one piece I opened comes from reading it, and none of it is evidence.

Quanta Magazine's 2015 interview "A Private View of Quantum Reality" has Christopher Fuchs explaining QBism to Amanda Gefter. [17] It presents the wave function as a reflection of the observer's beliefs and treats collapse as an update, and it sets QBism against Copenhagen and many-worlds. [17] I read part of it and didn't check it against Fuchs's own papers beyond [5].

Overdone, in my view: "the universe only exists when you look at it", which none of the theorems here say. What I couldn't find in what I opened is a plain-English piece that lines up the free will theorem with the Goldstein reply, or one that explains why Bell-certified randomness still needs some randomness to start. I haven't searched video sites.

### Rabbit holes

- Does a simulator need non-local bookkeeping? My speculation: a single program that holds both particles' states and sees both experimenters' settings can produce the Bell-test correlations without any signal between the "ends". [PHY-3](phy-3-bell-tests.md) covers that, and [PHY-4](phy-4-speed-of-light.md) covers what the no-signalling assumption leans on. I haven't checked this against a published argument.
- Superdeterminism says settings and hidden variables are correlated. [15] Bell's own example sets the measurement by a pseudo-random generator and calls any link to the particle's hidden variables implausible. [15] A simulator that computes both would make that link literal. It's a thought experiment of mine, and [15] doesn't make it.
- Bohmian mechanics gets its randomness from initial conditions distributed as |ψ|<sup>2</sup>, the "quantum equilibrium" hypothesis. [16] Its predictions match orthodox theory as long as that holds. [16] It's the nearest published analogue I know of to a "seeded" world, which is my comparison.
- The 2025 certified-randomness result relies on the assumption that the adversary has limited computing power. [10] A simulator with far more computing power than ours isn't such an adversary. My reasoning, from [10].
- Does QBism's agent have to be conscious? The Stanford entry says its notions of experience and agency cover agents other than individual conscious humans, and that some critics press QBists to define "agent". [6] That bears on [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md), where each agent has its own state. The link is my speculation.
- Which measurement counts? [PHY-1](phy-1-double-slit.md) covers the double slit and what "observation" does and doesn't mean.

### Source access notes

- Abstract-only sources: Pironio (2010), Bierhorst (2018), Liu (2025) and Kirchmair were read as arXiv abstract pages. Methods, error bars and listed loopholes not read. Colbeck and Renner has now been read in part from the arXiv PDF.
- The Stanford KS entry was read for background, escape routes and empirical testing, not the proof sketches. The Stanford QBism and Bohmian entries were read in parts.
- Wikipedia is used for the free will theorem's 2022 proof. It cites papers that weren't opened.
- Conway and Kochen's 2006 paper, Tumulka's comment and their reply were not opened. The 2008 paper and the Goldstein reply were read in full, and both are one side of a dispute.
- The 2013 poll has 33 people from one conference and can't be called representative. No larger poll was found.
- A Quanta URL from 2019 returned 404 (see sources/opn-8.tsv).

### Other

- People: QBism began as a collaboration between Carlton Caves, Christopher Fuchs and Ruediger Schack at the turn of the century, and Caves no longer counts as a QBist. [6] Fuchs is described as its developer and main proponent. [17] N. David Mermin joined later. [6]
- "A test that tells a seeded generator from true randomness using a finite sample" and "a simulation-specific prediction" were listed as not yet run; the notes behind the original page list no simulation-specific prediction.
- The picture-breaks passage of the party analogy ("Picture a party where every guest sits at several overlapping tables of three. Each table must have exactly two guests wearing a '1' badge and one wearing '0'. A guest's badge must be the same at every table. For a handful of guests you can do it. For the 33-direction set, you can't, however you hand out badges. [2]") was replaced by the direct explanation with directions.

## Sources moved here

None

## QC pass

- Phenomenon reason: 'Bell tests' made singular; only one loophole-free randomness experiment is cited [9].
- Removed two pointer sentences ('the page on ...').
- Conway and Kochen's 2006 first publication date (old People section [2, 4]) is not in the article; dropped as history detail.

## Final pass
- US spelling fixes: 2. No consistency changes.
