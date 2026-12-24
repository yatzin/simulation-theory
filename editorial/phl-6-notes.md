# phl-6 notes: Are you more likely a random fluctuation than a simulated person?

## Editorial change summary
The original opened with its verdict, used "entropy", "de Sitter", "prior" and "Bayesian" before building them, split each argument across "Evidence for", "Evidence against", "People and story" and "What people get wrong", and carried first-person working remarks.

New order: unmixing marbles and entropy, Boltzmann's fluke universe, why small flukes dominate (Eddington, Feynman), why dark energy revived the problem, Carroll's count, "Boltzmann you" and cognitive instability, whether a special rule is needed (Page, Elga, Wolpert), ways the brains might never appear, comparison with simulation, history table, conclusion.

Added: the 10 and 100 molecule odds (arithmetic, 2^10 and 2^100), the reason Page and Carroll part ways, Elga's pill-bottle example, Norton's turning-point step, Carroll's July 2026 remark that the vacuum argument is neither widely accepted nor disputed, the vacuum-decay escape.

Pictures: new opening picture phl-6-hero.svg (the old docs/phl-6.svg is unused by the draft and left in place). Body: phl-6-mixing (animated), phl-6-entropy (animated), phl-6-sizes, phl-6-look, phl-6-universes (animated), phl-6-loop (animated), phl-6-dilution.

Ratings, title and rating reasons unchanged.

New sources, fetched with tools/fetch.py (status 200; the fetches are logged in sources/phl-6.tsv): [19] Chalmers, "The Matrix as Metaphysics" (read in part); [20] Birch, "On the 'Simulation Argument' and Selective Scepticism" (read in part). Both replace uncited attributions in the original.

## Research and accuracy flags
- "By my arithmetic the first number is a decimal with roughly 10^66 zeros" (original) was wrong by a factor of about 2.3. e^(-10^66) = 10^(-4.3 x 10^65). The draft says "more than 10^65 zeros".
- "Guth, whose models make brains a near-certainty" (original) is not in Quanta [15]. Quanta says "not even the cosmologists whose models make it a virtual inevitability", without naming Guth's models. Dropped.
- "Ordinary physics can kill a fluctuation theory by looking" (original) conflicts with Carroll section 5.3 [1], which says we can't claim empirical evidence against being a fluke of exactly our present state. The draft limits Feynman's test to Boltzmann's giant-fluke scenario and then explains why checking doesn't dispose of the "Boltzmann you". Carroll's 2008 blog post [18] does say "ruled out by experiment"; the 2017 paper is more careful.
- Who coined the name: Albrecht and Sorbo's 2004 paper [3] says the problem "is sometimes called" the Boltzmann's brain paradox and cites an earlier reference (probably Albrecht's own 2004 chapter, astro-ph/0210527, not opened). Norton [14] and Carroll [16] credit Albrecht and Sorbo, and Albrecht told Quanta [15] it is Albrecht's fault. The draft says "is credited to them".
- Azhar, Guth and Namjoo [11] stays "read: abstract". The draft claims only what the abstract says. Its section IV-C was in the text fetched on this pass, if someone wants to upgrade it.
- Page's argument [2] was posted in 2017; Elga [10] cites a 2024 journal version. The table uses 2017.
- The Page versus Carroll explanation (which observers you compare yourself with) is assembled from Carroll section 5.2 and Page section 2. Neither paper frames it as a head-to-head; Carroll's paper predates Page's reply. A philosopher of probability should check it.
- The "simulated people would belong with the ordinary observers and still be swamped" paragraph is reasoning, labeled as such. It assumes simulators inside a universe like Carroll's B and ignores simulators that themselves arise as fluctuations.
- The dilution chart uses invented round numbers (10 orderly kinds, 1,000 total). Labeled in the picture and caption.
- Feynman's date is given as "1960s" in the table (Lectures, 1964; Carroll [16] says 1960s).
- The title asks a comparison no source puts numbers on. The draft says so in the conclusion. Consider retitling.
- PHY-9 claim that the low-entropy start follows from gravity: no source found (already removed from topics/physics.md).

## Dropped or changed claims
No conclusion about the simulation hypothesis changed. Link rating stays None.

- "Almost certainly not, and no serious cosmologist says you are" (hook): replaced with "Nobody is arguing that you are such a brain" [15]. The "almost certainly not" verdict is not given a probability anywhere in the sources.
- "Nobody argues for it ... Guth, whose models make brains a near-certainty" : second half dropped (flag above).
- "A decimal with roughly 10^66 zeros": corrected.
- "Old test worked once ... kill a fluctuation theory by looking": narrowed (flag above).
- "Boltzmann's point survives every later test": dropped, stronger than any cited source.
- "Alan Guth, who helped invent inflation": "helped invent inflation" dropped, not in a cited source.
- "Dyson, Kleban, Susskind ... recurrence-type paradoxes from holography; Albrecht and Sorbo from the probability of inflation; Bousso and Freivogel from the multiverse" (different routes agree): the framing as independent convergence dropped, since the later papers build on the earlier ones [1, 3, 7].
- "Bousso and Freivogel: in a universe that inflates forever, the number of observers who form spontaneously in a fixed volume is infinite, so a typical observer would be one": reworded as "counting across the whole multiverse leads to trouble with brains". The original omitted that the volume is comoving and the conclusion conditional.
- "Carroll's principle ... Birch's point reach the same worry from different sides": softened to "can return in a narrower form".
- "Wolpert, Rovelli: arguments for and against each fix one moment": restated to match the abstract (brain hypothesis, past hypothesis, second law).
- "Delight in watching ..." was "wrote"/"Late in life": now "speaking in 1899" per [15]. Quanta's use of it as a closer dropped.
- Lucretius (first century BCE) and Zermelo's recurrence objection [1]: cut from the article for length, kept here: "Zermelo attacked Boltzmann's statistical reading of the second law using Poincare's recurrence theorem, and Boltzmann offered several answers that didn't all agree." [1] "The Roman poet Lucretius described a similar world of order arising from random atoms in the first century BCE." [1]
- "Carroll says the first paper he and a student wrote on it was rejected, not for its content but because the referee thought the whole problem a waste of time." [15]: cut, anecdote.
- "Carroll says Boltzmann didn't seem to recognize the flaw": kept. "Carroll took the 'bad' side with Boddy and Pollack": cut.
- "Elga ... 'something in the vicinity of' ... it's a worry": kept.
- Arrow of time: "Feynman says the arrow is why we remember the past" [1]: only in the rabbit hole below.
- Norton's "no place for such ideas in responsible empirical physics" [15]: cut as a repeat of the [14] quote.
- Short quote "It is my fault" kept inline, not as a block quote.

## Cold-reader assessment
The "which observers do you compare yourself with" paragraph is the hardest. "Hilbert space" and "measure" get one plain sentence each and a beginner will take them on trust. The large numbers (e to the 10^122) can't be pictured; the draft relies on "one side wins completely".

## Moved from the article
### Content kit
### 60-second script

Here’s a bad dream from physics. If the universe lasts for ever, and the dark energy in it never changes, then random fluctuations will eventually build anything, including a brain exactly like yours, memories and all. [1]

Run the numbers and those brains outnumber real people by an amount you can’t write down. So why aren’t you one? [1]

The physicist Sean Carroll says that’s the wrong question. The problem isn’t that you might be a brain. It’s that if you are, your memories of physics are noise, and so is your reason to believe the theory. A theory that says you can’t trust it can’t be trusted. [1, 16]

Some physicists say the escape is that empty space doesn’t fluctuate after all. Others say dark energy fades. A few philosophers say ordinary probability already rules the brains out. Nobody’s sure. [5, 10, 16]

And simulations? A simulated person could have perfectly good memories. The brain can’t. So they’re different problems that look alike. [1]

### Slide outline

1. Title over the entropy curve: a flat plateau, one small dip
2. Boltzmann, 1895: maybe we’re a fluctuation
3. Eddington and Feynman: then the rest of the world should look like a mess
4. 1998: dark energy, and an eternal empty universe
5. The count: brains versus evolved observers
6. “The problem is a Boltzmann you”
7. Cognitive instability in one sentence
8. Escape routes: stationary vacuum, fading dark energy, Bayes
9. Brains versus simulated people: whose evidence is worth anything?
10. Where it stands, December 2026

### Short quotes

Each was matched against its source by the page checker.

> "they cannot simultaneously be true and justifiably believed" [1]

> "The problem is a Boltzmann you." [16]

> "If we are Boltzmann brains, science is just simply not possible," [15]

> "It is my fault," [15]

### Visual ideas

- The entropy curve at the top of this page. Drawn for this project, so it’s free to use.
- A shuffled deck with ten cards sorted and the rest a mess. Needs drawing.
- Two observers side by side, one with a library of true memories and one with noise. Needs drawing.
- Photos of Boltzmann, Carroll, Guth or Page need a licence each. Check before posting.
- Quanta’s illustrations belong to Quanta. Don’t reuse them.

### Existing media
I read these as text and haven’t watched or listened to any of them.

- Stephen Ornes’s essay in Quanta Magazine, “What Can We Learn From the Absurdity of Boltzmann Brains?” (7 December 2026), is the most readable current summary. It has an audio version on the Quanta Podcast that runs about 33 minutes by its player. I read only the text. [15]
- Sean Carroll’s Mindscape podcast, July 2026 “Ask Me Anything”, opens with his own account of the problem. I read the transcript of that answer. [16]
- Mindscape episode 345 (February 2026) is Carroll in conversation with the philosopher Adam Elga. I read the opening and the closing exchange about simulations and AI. [17]
- Carroll’s 2008 post on Discover’s site, “Richard Feynman on Boltzmann Brains”, quotes the Feynman Lectures passage. [18]
- John Norton’s web essay “You are not a Boltzmann Brain” is a short sceptical reply from a philosopher of science. [14]
- Quanta’s essay mentions the television series Star Trek: Strange New Worlds, which has a Boltzmann brain in one episode, and a short story by Alan Moore. I know them only from that mention. [15]

Overdone: floating brains in space, and the line that “physics says you’re probably a brain.”

I didn’t find a popular piece that covers the part this page is about: how the same counting argument works for simulated people, and where the stability charge does and doesn’t apply. Elga’s closing remark in episode 345 comes nearest. [17] The arrow of time and past hypothesis get less airtime than the brains, though Feynman’s lecture passage is the best short treatment I opened. [1, 18]

### Rabbit holes
- Does Carroll’s principle sink Bostrom’s argument? See [the PHL-1 page on Bostrom](phl-1-bostrom-multiverse.md), where Birch’s “you trust physics but not your hands” is the closest relative. For the broader question of self-undermining scepticism, see [AGN-12](../topics/case-against.md#agn-12).
- Descartes’ demon is the ancestor. Carroll’s paper opens with it, and Norton quotes the philosopher Wayne Myrvold saying the Boltzmann-brain story, like the original deceiving demon, asks us to think all past experience is illusory. See [PHL-7](../topics/philosophy-and-history.md#phl-7) and [PHL-5](../topics/philosophy-and-history.md#phl-5). [1, 14]
- Is the past hypothesis a law, a boundary condition or a pseudo-problem? The Stanford Encyclopedia discusses whether it could be lawlike and whether it needs explaining at all, and Carroll and Chen propose that eternal inflation makes the universe statistically time-symmetric on ultra-large scales. [8, 9]
- Could memory and the arrow of time be one fact? Feynman says the arrow is why we remember the past and not the future, and Wolpert and Rovelli tie memory to the second law. [1, 12] This is my own speculative link to your hypothesis B: a language model sees only the past in its context, but I have no source connecting the two.
- How many observers does a simulated civilization add? Carroll’s own count allows up to 10<sup>100</sup> ordinary observers per star, and says the figure depends on one’s “attitude toward conscious observers living within computer simulations.” Simulated people would sit on the ordinary side of the ledger. [1]
- The measure problem is the same obstacle in both debates: see [OPN-17](../topics/new-themes.md#opn-17).

### Source access notes
What I couldn’t open or settle:

- The Dogramaci and Schoenfield paper, “Why I Am Not a Boltzmann Brain” (Philosophical Review, 2025), and Dogramaci’s earlier paper. Both blocked (403 and a bot check). I know them only from Quanta’s description. [15]
- The Feynman Lectures chapter on irreversibility. The Caltech site returned 403, so the Feynman wording comes from Carroll’s paper and his Discover post. [1, 18]
- Carroll’s Bluesky thread, which he says he wrote about Boltzmann brains, and any other Mindscape episodes that cover them. I read only the July 2026 AMA and part of episode 345. [16]
- The audio of the Quanta Podcast and Mindscape episodes. I read the text only.
- Only abstracts, or parts, of Albrecht and Sorbo, Dyson–Kleban–Susskind, Boddy–Carroll–Pollack (both papers), Carroll–Chen, Shimon and Azhar–Guth–Namjoo. I didn’t read their technical sections, so what I say about them is limited to what they claim.
- Page’s 2008 “Return of the Boltzmann Brains” and Linde’s 2007 paper, which Quanta mentions. I didn’t look for them.
- PHY-9’s claim that the low-entropy start “follows from gravity’s behaviour in the early universe”. I found no source for it among the pages I opened. [9]

### Other
Original verdict judgment, superseded by the simulation section: "My read: the 'cognitively unstable' charge (a theory that destroys the evidence it came from) is strong against Boltzmann-brain theories and only partly transferable to Bostrom's argument. It bites the simulation argument where the argument has to trust physics it also says might be fake. It doesn't bite where a simulation would simply run faithful physics."

Original "In plain words" card-shuffling analogy:

Picture a deck of cards being shuffled for ever by a machine nobody tends. Once in a very long while it throws up a perfectly sorted run, and the deck falls apart again.

You walk into the room and see ten cards in perfect order. Two stories fit. Either someone set the deck up that way a short time ago, or the machine just happened to throw up this run. For an eternal shuffler the second story gets far more mileage, because there are so many more chances. But the cheapest chance of all sorts only the cards you’re looking at and leaves the rest of the deck a mess. That’s Feynman’s test: turn over a card you haven’t seen. [1]

The picture breaks in two places. A deck has a shuffler and a table, while a Boltzmann brain has neither, so the odds depend entirely on how long “for ever” is. And you’re not looking at the deck from outside. You’re one of the cards, asking whether your own sense of having been dealt properly is itself a fluke.

Correction to the moved content kit: its script says "those brains outnumber real people by an amount you can't write down" and visual ideas refer to "the entropy curve at the top of this page", which the draft no longer uses.

## Sources moved here
None

## QC pass
- Restored a dropped cited point from the original: the problem needs no string theory or multiverse, and may already apply to the leading cosmological model [1].
- The zero count checks out: e^(-10^66) = 10^(-4.3 x 10^65), so "more than 10^65 zeros" in the draft is correct.
- Mindscape transcripts [16, 17] did not load during this check, so claims resting only on them were compared with the original article, not the source.

## Decisions applied
- Title replaced with the editor's text.
- Conclusion sentence that echoed the old title reworded.
