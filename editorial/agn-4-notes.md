# agn-4 notes: Did physicists prove in 2025 that we can't be in a simulation?

## Editorial change summary
The original opened with "No." and a verdict, used Godel, algorithm, formal system and hypercomputation before explaining them, split one argument across "theory", "plain words" and "evidence for/against", and carried first-person remarks. New order: the headlines, what a simulation is, what Godel showed, the paper's chain, proof vs running (Game of Life), what nature would have to do, Penrose, Wolpert, testability, conclusion and table. Added explanations of algorithm, formal system, the Godel sentence, undecidable, general-case vs particular-case, premise. New pictures: agn-4-hero.svg (replaces agn-4.svg as art), agn-4-godel.svg, agn-4-life.svg (animated), agn-4-chain.svg (animated), agn-4-chain-gap.svg. docs/agn-4.svg is now unused by the draft.

## Research and accuracy flags
- Chaitin: the paper states that any sentence with complexity above a constant is undecidable in the system. As I understand the standard theorem, it says a system can't prove that particular strings have complexity above a constant, which is narrower. The draft attributes the reading to the paper. A logician or a Chaitin source would settle it; none was opened.
- Big Think article: the original said the 2021 charge "is that the idea can't be tested". The article's stated complaints are faith, no explanation of how, and difficulty reproducing known physics. It does not use "unfalsifiable". The draft says what the article says. Falsifiability is raised in the 2025 video [8] and in topics/case-against.md AGN-10, which may need the same correction.
- "Bullshit meter": the transcript [8] says only "on the meter"; the meter's name comes from Skeptophilia [9]. The draft quotes the transcript wording.
- Hossenfelder transcript is caption-generated (it has errors such as "good's theorem"). Check the quotes against the video before wide publication.
- Science Reader [15] states it used an AI assistant for research and drafting. It is cited only for the Santa Fe affiliation and the point that the two papers rest on different assumptions.
- General-case vs particular-case undecidability: cited to the paper's own "in full generality" [1] and Blumberg [16], a self-published post. It is standard computability theory, but a stronger source would help.
- Paper's "empirical backing" claim: not checked against the full review [13] (abstract only).
- topics/case-against.md AGN-4 says the simulation conclusion is "one sentence in the abstract and one passage"; consistent with the paper.
- The ratings reason "its argument fails" is a judgement and is stronger than "unproven premise". Worth a human look; left unchanged.

## Dropped or changed claims
- "A finite, consistent set of rules that can do arithmetic has true statements it can't prove" [11]: now "can neither prove nor disprove", with mechanically applicable rules, matching the SEP. The "true" step is shown with a simplified sentence, marked "roughly" [3, 11].
- "Redden's proof of concept" [6], "Similar objections in [9] and [16]" [9, 16]: moved from the table into prose.
- "In her 2021 piece..." [10]: the "can't be tested" framing softened as described above.
- Table columns "Size" and "Replicated?" dropped (13 pages [2], 3 pages [6], 7 minutes [8], 47 pages [14]); nothing here is a replication. "No independent confirmation found" moved here.
- "I don't know how widely that journal is read; the main rebuttals I found are arXiv comments, a video and blogs" [6, 8, 9]: working remark, moved here.
- "The paper has a long reference list of earlier work by Faizal and colleagues" [1], Hawking acknowledgement [1], Krauss's Origin Project Foundation affiliation [1, 3], Redden's use of Google Gemini and personal-project statement [6]: dropped as not needed to follow the argument. Penrose acknowledgement kept.
- Press quote "must follow programmed rules ... cannot be, and could never be, a simulation" [3]: covered by the headline paragraph and the paper quote; full quote in the content kit below.
- "My view: both are conditional...": now stated plainly.
- Added from already-cited sources: the black-hole example and thermalisation step [1], Turing completeness and halting [12], Hossenfelder's "amounts to assuming we aren't simulated" point [8].
- "The press release carries quotes from both" Faizal and Krauss [1, 3]: dropped, no quote used from it beyond "has mathematically proven".
- No conclusion about the simulation hypothesis changed.

## Cold-reader assessment
"What Godel showed" is the hardest section: the self-referring sentence takes a second read for some people. The "truth predicate" paragraph is abstract because the paper's idea is. The energy-gap example asks the reader to accept a term they can't picture.

## Moved from the article
### Content kit
### 60-second script

Did physicists prove we're not in a simulation? A university said so. The paper says less.

The paper uses Gödel's theorem. Any rule set has true things it can't prove. So it says no computer could ever run the universe.

Here's the catch. Conway's Game of Life is a grid game. It's full of questions no one can answer from the rules. It still runs fine. Not being able to prove something isn't the same as not being able to run it.

For the argument to work, nature itself has to do something uncomputable. Nobody has ever measured that. Sabine Hossenfelder gave the paper nine out of ten on her bullshit meter.

So are we in a simulation? This paper doesn't tell us.

### Slide outline

1. Title over the two panels
2. The claim and the headline
3. What Gödel actually proved
4. The paper's step from proof to simulation
5. The Game of Life: unanswerable and running
6. The missing premise: uncomputable things in nature
7. The Penrose parallel
8. "Not science": what Hossenfelder says
9. Status in late 2026
10. Close: provable versus runnable

### Short quotes

> "Since it is impossible to simulate a complete and consistent universe, our universe is definitely not a simulation." [1]

> "Hence, this universe cannot be a simulation." [3]

> "It sounds like a clever argument. Unfortunately, it assumes its major premise." [8]

> "I give this paper a 9 out of 10 on the meter because I think it's just logically wrong." [8]

> "That we live in some kind of computation in and by itself is not unscientific." [10]

### Visual ideas

- The two panels at the top: a rule list with a question mark, and a glider moving through three frames. Drawn for this page.
- A headline wall: "proven" in three outlets next to the paper's own word "implies". Quote the headlines only.
- A thumbnail of Hossenfelder's video belongs to her channel, so check rights before using.

### Existing media
I haven't watched any video. I read transcripts and articles.

- Hossenfelder's video "Physicists Prove That Universe is not a Simulation", 7m 37s, November 2025. I read a transcript on a third-party site, generated from captions, so wording may be slightly off. It's the clearest short rebuttal. [8]
- Hossenfelder's Big Think article, "Why the simulation hypothesis is pseudoscience", from a video transcript, first published 2021, updated 2023. [10]
- Skeptophilia's post "The incomplete algorithm", a blogger's reaction. [9]
- Science Reader's "Can Math Finally Prove We Live in a Simulation? It's Complicated", which sets Wolpert's paper beside this one. [15]
- The UBC Okanagan press release, which is the source of most of the headlines. [3]

Overdone: "scientists prove" headlines. Not covered in anything I found: a plain explanation of why the Game of Life already answers the argument, with a picture. That would make a short video.

### Rabbit holes
- Could the simulator live in a universe with different physics? See [AGN-11](../topics/case-against.md#agn-11).
- Undecidability that physicists have actually proved, the spectral gap. See [AGN-5](../topics/case-against.md#agn-5). [13]
- Tests people have proposed, and what they found: [Could we test whether we're in a simulation?](phy-12-tests.md)
- Whether a simulation costs too much energy: [AGN-1](../topics/case-against.md#agn-1), and the tests page above.
- For your two hypotheses: neither [A](../topics/hypothesis-a-llms-drive-organisms.md) nor [B](../topics/hypothesis-b-thinking-in-words.md) needs this paper. A claim that reality has a non-algorithmic base says nothing about language models or thinking in words. That's my view.

### Source access notes
What I couldn't find, open or settle:

- The journal's own pages (jhap.du.ac.ir) wouldn't open with the logging tool because of a certificate error. I read the paper on arXiv, and the arXiv listing gives the journal reference. [2]
- A search turned up two 2026 commentary letters in the same journal, one by Aatif Kaisar Khan (March 2026) and one by Weicheng Cui (June 2026). I read their abstract pages with another tool that doesn't log, so I haven't cited them. By that reading, both are supportive in broad terms, and one wants to drop the "complete" requirement. I did not read the full text.
- No reply from the authors to Redden or Hossenfelder turned up.
- The Phys.org copy of the press release and a philosophy-archive paper by Benjamin James returned 403. A Preprints.org paper returned a blank page.
- I read Hossenfelder's video only through a third-party transcript made from captions. I haven't watched it. [8]
- Blumberg's piece is a self-published Substack post. I read only part and used it as a third voice making Redden's point. [16]
- I didn't check how the 2026 revision of Redden's comment differs from the first version, beyond the abstract text. [6, 7]
- I couldn't check the claim in the paper that undecidability results have "empirical backing", beyond reading the review's abstract. [13]
- I didn't read Wolpert's full paper. [14]

### Other
The paper is in the Journal of Holography Applications in Physics [2]. How widely it is read among physicists is unknown. The main rebuttals found are arXiv comments, a video and blogs [6, 8, 9]. No independent confirmation of the paper's result was found.

Note: "Visual ideas" in the content kit refers to the old agn-4.svg.

## Sources moved here
None

## QC pass
- Replaced two pointer sentences ("The article on ... covers/goes through") with links inside subject sentences.
- Checked against [6], [8], [10] and [14]: the hypercomputation point, Hossenfelder's premise and turned-round argument, the 2021 complaint and Wolpert's abstract hold up. No change to claims.

## Final pass

- 7 US spelling fixes. No consistency changes.

## Decisions applied

- Link reason now gives both readings: the authors say undecidable results support the premise [1]; Redden [6] and Hossenfelder [8] say the argument fails. Rating unchanged.
