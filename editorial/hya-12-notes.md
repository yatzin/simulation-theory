# hya-12 notes: Could many minds be one model in different roles?

## Editorial change summary
Original problems: opened on a verdict; split the same four pieces across seven form sections; named "superposition", alignment, brain scores and the combination problem before showing what they are; contained a wrong central claim about human comparisons.
New order: the idea, one model in many roles, DID, matching maps, brain scores, one-mind philosophy, sameness (now with the human comparison), study table, tests, conclusion.
Added from sources already cited: the twenty-questions example [1], the improv-performer correction [1], how persona vectors are found and tested [10], how neighbor alignment is measured [3], the shuffled-split problem [4], the human baseline [9], prompt rewording widening model output [8].
Pictures: hya-12-hero.svg (new opening), questions (animated), persona, neighbors (animated), two-causes, shuffle (animated), alike (bar chart of reported averages). docs/hya-12.svg is now unused.

## Research and accuracy flags
- MOST SERIOUS. The original said, in the hook, link-rating reason, both sides, tables and script, that sameness had not been measured against people. The multilingual study [9] does measure it (same prompts; 0.657 people, 0.750 different models, 0.857 same model). The original had read only its abstract. The draft corrects this. Check the other places that repeat the claim: topics/hypothesis-a-llms-drive-organisms.md HYA-16 ("the papers I opened measure no human baseline"), and docs/hya-12.svg.
- I changed the text of link.reason (rating value "None" unchanged) because it stated the false claim. Needs editor approval.
- [9] is a single workshop preprint (NeurIPS 2026 LP4FM, per its PDF): about 3 human replies per prompt, open-weight models only, no system prompt, model answers usually longer than human ones (their length-capped check still shows a gap). No replication known.
- [9] and [8] were read in part from the PDFs; front matter URLs for 8 and 9 now point to the PDFs and read: part. The [8] and [9] PDF fetches are logged in sources/hya-12.tsv via tools/fetch.py, which also logged one failed fetch of the Jiang PDF (file over the fetcher's size cap).
- [7] is still cited as abstract only. A local read of parts of its current PDF (v2, not logged) shows it says unrelated prompts are only a scale reference, not a matched baseline, and no human-written baseline was found by text search. Jiang was revised 6 Oct 2026 and Schaeffer 6 Dec 2026; I did not compare versions.
- 0.16: the original called it the best/strongest language-to-vision score. The paper's figures and appendix show higher values in other panels and metrics. Draft now says "one of their main comparisons". A specialist could confirm which figure the sentence refers to.
- McNally (2012) is known only through Wikipedia; it may be a review of tests rather than one experiment.
- The 2015 EEG case and 2014 scan study are known only through Kastrup and colleagues. Clinical review of the DID section is advisable (sensitive diagnosis).
- Wikipedia says DSM-III recognized multiple personality disorder in "1975"; DSM-III is usually dated 1980. The draft gives no year.
- Platonic hypothesis page: the neighbor method is described simply ("list closest neighbors, count overlap"); the paper's main metric is mutual k-nearest neighbors.
- Rating reason for the phenomenon says it is "argued in all four pieces"; fine, but "pieces" is project shorthand a cold reader may not follow.

## Dropped or changed claims
Conclusion changed materially: the sameness prediction has had a first human comparison, and it counts against the simplest version of the shared-model idea (not against persona-plus-memory versions, which were not tested). Simulation link stays None.
- Dropped as false: "no study I found compares people with models", "nobody has run the same test on people", "no measured sense in which people look more varied".
- Changed: actor-in-a-play analogy replaced with the paper's improv-performer comparison; "whatever the text makes most likely" softened to a spread of characters.
- Changed: "persona states aren't only a metaphor" narrowed to character traits.
- Changed: Sybil "fictionalized" to "fraudulent", as the source has it.
- Changed: the Kastrup "just as a living brain and body..." quote had been attached to organisms being alters; in the post it describes the physical universe as the outward look of universal mind. The draft now attaches it to the physical universe and states the organisms claim separately.
- Changed: table combining/splitting "hardest problem" now says combination only, as [6] does.
- Changed: "best" alignment score (above).
- Dropped as own speculation: "if models keep converging, a few main models behind many things looks less odd".
- Moved to this file: Jiang's 31,250 ratings, dataset counts, "Time is among the least diverse of twelve topics" (kept here), Schaeffer's "we do not resolve whether the Artificial Hivemind is real", posting dates and NeurIPS oral status [7, 8], author biography details (Kastrup's two PhDs and CERN work, Crabtree's 30 years of DID practice, Kelly's research focus) [5].

## Cold-reader assessment
The philosophy section is the hardest: idealism, cosmopsychism, panpsychism and two "problems" arrive close together. "Map" for representations works but is a simplification. The brain-score section asks the reader to follow a train/test split; the picture carries most of it.

## Moved from the article
### Content kit
#### 60-second script

Is every mind around you one AI model in a different costume? Here's what the four best arguments actually show.

One. A language model can play many characters at once. Researchers call it "a superposition of simulacra". [1] Real, but the same paper warns against treating that as a human mind. [1]

Two. Dissociative identity disorder looks like the human version. The diagnosis is still disputed, and patients' reported memory gaps between identities didn't show up in memory tests. [2]

Three. Different AI models and brains seem to land in the same place. The brain match mostly came down to sentence length and position. [3, 4]

Four. If one model sat behind many minds, they'd sound alike. Models do repeat themselves and each other. [7] Nobody has run the same test on people. [8]

So the answer is "possible, not shown". The idea is true of models and unproven for us.

#### Slide outline

1. Title over the one-model picture
2. Hypothesis A in one line: a persona plus a memory
3. One network, many characters [1, 10]
4. The warning in the same paper [1]
5. DID: the human version, and the dispute [2]
6. Models converge, 78 vision models [3]
7. The brain match and the simple features [4]
8. One consciousness, many alters [5]
9. The combination problem [6]
10. The hivemind claim and its re-analysis [7, 8]
11. The missing human baseline [8]
12. Rating: Contested, simulation link None

#### Short quotes

Each is matched against its source by the page checker.

> "a superposition of simulacra within a multiverse of possible characters" [1]

> "the conceptual trap of applying those concepts to LLMs in the literal sense" [1]

> "The diagnosis is controversial and remains disputed." [2]

> "over-reliance on brain scores can lead to over-interpretations of similarity between LLMs and brains" [4]

> "we may all be alters" [5]

> "the hardest problem facing panpsychism" [6]

> "strikingly similar outputs" [7]

> "a residual effect remains" [8]

> "pervasive but uneven in its extent" [9]

#### Visual ideas

- The one-model picture at the top. Drawn for this project, so it's free to use.
- A cast list: one model, a dozen persona prompts, a dozen different voices. Needs drawing; uses [1, 10].
- A spread chart of models against people on the same open question. Can't be drawn yet, because the human baseline doesn't exist. [8]
- A four-row scorecard of what each piece supports and doesn't. Needs drawing; uses the Verdict table.
- Journal figures and the Anthropic post's images belong to their publishers. Ask before reusing.

### Existing media
I opened no film, video or podcast, and I haven't watched any. What follows comes from two articles I read, which are not evidence.

Kastrup, Crabtree and Kelly's Scientific American post is the most accessible statement of the dissociation view, written by its advocates. [5] Anthropic's persona vectors post explains, in lay terms, how traits inside a model can be found and moved. [10] It's a company blog about its own work, so I treated it as a description and not as outside confirmation. [10]

Overdone, in my view: casual talk that treats "the AI has many personalities" and "DID" as the same thing. I haven't surveyed how often it appears. What I couldn't find is a piece that sets the DID dispute, the role-play paper's warning and the sameness argument side by side. I haven't searched video sites or podcast feeds.

### Rabbit holes
- HYA-12 says one model can be anyone, and HYA-16 says models sound alike. Both can be true of a model: a wide range, a narrow default. My speculation: the page's real question is whether a persona prompt is enough to move a model from the default to the range people show.
- If a model's personality can shift mid-conversation, as the persona vector work says, is that closer to DID switching, or to an actor changing costume? [10] I found no study that compares the two.
- The idealist route replaces hardware with metaphysics. It gives the same "one source, many personas" shape and gives up the testable part. See [REL-34](../topics/religion-and-spirituality.md#rel-34) for the family of one-source views.
- [HYA-11](hya-11-made-up-explanations.md) covers fluent explainers attached to processes they can't see, which is the other half of the "people are like models" talk. [HYA-5](hya-5-no-controller.md) covers flocks with no controller, which pulls the other way.
- [MND-2](mnd-2-simulated-minds.md) asks whether a simulated mind would feel anything, which this page assumes without answering. [MND-9](../topics/mind-and-perception.md#mnd-9) asks whether one brain can hold two narrators.
- Many-agent simulations are the closest real experiment on "one model, many roles". They are covered in [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md#hya-13), and I haven't opened the papers for this page.

Note: the content kit's script point four ("Nobody has run the same test on people"), slide 11 and the spread-chart idea are now wrong or outdated; see flags.

### Source access notes
What I couldn't open or settle:

- I read the role-play paper, the Platonic paper and the brain-score paper from their PDFs in parts: the abstract, introduction and the sections I quote. I didn't read their appendices or all of their experiments. The Platonic figures (78 models, 0.16) come from the figure captions and text I read, and I didn't check the underlying data.
- The three sameness papers were read as abstracts only. Jiang's headline numbers, the re-analysis's detail and whether the multilingual paper compares with people are all unchecked. I don't know whether the revised Jiang paper answers the rebuttal.
- Kastrup's 2014 patient-versus-actor scan study and the 2015 blind-alter EEG case are known to me only through the Scientific American post by their advocates. I didn't find or read the originals, and I don't know whether they've been repeated.
- The Wikipedia DID page is secondary. McNally's memory finding, the Spanos suggestion and the diagnosis counts come from it and not from the original papers. I read only parts of a long page.
- I read the Stanford Encyclopedia entry on panpsychism in parts. I didn't read its cosmopsychism sections in full, so I don't say how the entry treats the combination problem for the cosmic view, beyond the line I quote. I didn't open Kastrup's own academic paper or any reply to it.
- The Anthropic post is a company blog read in part. I didn't open the paper behind it.
- The "human diversity is greater" half of HYA-16 isn't in any source I read. I found no paper that measures it against the same prompts.
- Many-agent simulations (HYA-13) are linked, not read. Media was limited to two articles and no film, video or podcast was opened.

### Other
The original verdict table:

| Piece | What it supports | What it doesn't |
|---|---|---|
| HYA-12, DID against role-play | One network can hold many characters, each with its own history [1] | That a person is such a network. The DID diagnosis is disputed [2] |
| HYA-14, convergence and brain match | Different models converge as they improve [3] | A common source. Similar maps are what learners of one world should reach [3, 4] |
| HYA-15, one mind behind many | A view where one consciousness splits into many [5] | Any test. It borrows DID, and combining or splitting minds is its hardest problem [5, 6] |
| HYA-16, sameness against diversity | Models repeat themselves and each other [7, 9] | That people are more varied. The papers I read measured no human baseline [8] |

Jiang and colleagues: 26,000 prompts, 31,250 human ratings [7]. Posted October 2025, oral at NeurIPS 2025; Schaeffer and colleagues posted 27 September 2026 [8].

## Sources moved here
None

## QC pass
- Checked 0.657 / 0.750 / 0.857, 12 of 13 languages (Basque) and 'all 13' against the full PDF of [9]; all match.
- 'can't test proprietary ones' changed to 'leaves ... untested', the paper's wording.
- Added that the model-to-model comparison was run in one embedding space only (paper section 4.3), since the link rating reason rests on the people comparison.
- Editor: added the length and single-preprint limits of [9] to the article after the sameness results; phenomenon reason "argued in all four pieces" changed to "still argued over".

## Final pass

- 2 US spelling fixes. No consistency changes.

## Decisions applied

- Added the Claude-model authorship sentence where the Anthropic persona-vector research appears.
