# hya-11 notes: Do people and AI models invent their reasons?

## Editorial change summary
Original problems: opened on the verdict; used "Hypothesis A/B", "chain of thought", "choice blindness", "interpreter" before explaining them; experiments were stated as results without saying what was done or expected; a large table and lists carried much of the content.

New order: stockings and observers (Nisbett and Wilson) -> swapped choices -> split brain -> limits of the human evidence -> AI written reasoning -> when the reasoning is used -> can a model look inward -> comparison -> table -> simulation -> conclusion.

Added: the Nisbett and Bellows job-application experiment from source 1 (the clearest form of the observer test), setups for each study, plain definitions, the Binder result from its abstract. "Hypothesis A/B" replaced by the ideas themselves with links.

Pictures: new hero `hya-11-hero.svg`; new body pictures `hya-11-step-choose.svg`, `hya-11-step-swap.svg` (animated), `hya-11-step-explain.svg`, `hya-11-split-brain.svg` (animated), `hya-11-step-nohint.svg`, `hya-11-step-hint.svg` (animated), `hya-11-sum.svg`, `hya-11-injection.svg` (animated). The old `hya-11.svg` is left in place.

## Research and accuracy flags
- "Accuracy .94" (original, Evidence against). The original offered this as proof people can report accurately. The same passage of source 1 says outside observers scored .98, and that subjects' accuracy on the other three judgments was nil (-.31, .14, .11). The draft states this. Treat the original framing as misleading.
- Nisbett and Bellows was unpublished work reported inside the 1977 review ("Note 3"). No independent check of it was looked for.
- Zaman and Srivastava: the abstract says hint mentions reach "up to 90% in some settings". The original said they "rise by as much as 90%". Corrected to the abstract's wording. Source 20 read as abstract only.
- "Other labs found anywhere from 9% to 58%" (original). Sources 3, 4 and 6 are the Lund group itself, so these are not other labs. The draft says which results are Lund's.
- "Replicated" for choice blindness: only Taya (Singapore) is described as a different team. Wu is a single-author preprint on a different task (text pairs).
- Anthropic says the carry-the-1 explanation "may" reflect learning from human text. The original stated that models explain like people because of their training text. Softened to "may" for the sum; "models learned to explain from human explanations" remains as background about training.
- Natural language autoencoders: the original said accuracy "is tested and not assumed". The source says explanation accuracy can't be checked directly and reconstruction is the stand-in. Corrected.
- Young's 39.7%-89.9% versus Chen's 25%/39%: different models (open-weight), hints and counting (keyword-based). The original read this as "some newer models do better". The draft only says the figures shouldn't be lined up too neatly. Young's claim is a single author's.
- The White quotation about the proposal having "foundered" is cited in source 3 as White 1987; the original source notes say White's 1988 review. Check the year before naming it. The draft doesn't name it.
- Source 5 (Taya) and source 10 (Rosen) returned a bot check when re-fetched on 2026-12-24; their claims are carried over from the 2026-12-21 reading unchanged.
- Source 6 is marked `read: abstract`; "mostly where the view had been extreme" rests on "only extremity was able to predict correction". The direction comes from the discussion section of the full PDF, not the abstract.
- Source 23 (Ou): one independent researcher, not repeated. Source 25 (Wu): 91% is 200 swap trials with 50 people; the same paper says 40% of participants showed some awareness.
- Source 2 is an abstract only; the face-swap procedure (double-card ploy, advance notice) comes from source 3.
- Ratings unchanged. Title unchanged.

## Dropped or changed claims
- Dropped: "Nisbett and Wilson's ... cited experiments are partly field studies and partly unpublished work, and its authors admit that the position effect has an unclear cause" [1]. Side detail.
- Dropped: Ethan Perez and Samuel Bowman are authors on the Turpin, Lanham and Chen papers [11, 12, 13] ("one tight community"). Still true per the original; not re-verified. Worth restoring if independence of the AI studies matters to the editor.
- Dropped: Hugo Mercier team named for [7]; the study itself is kept.
- Dropped: stocking study "52 subjects", nightgown "378 subjects" (table detail); "observers ... correlations of .77 to .99" replaced by "matched closely on all four ratings".
- Dropped: original's "no direct replication found" for Nisbett and Wilson and "I found no ... meta-analysis" (working remarks, below).
- Dropped table detail: 498 questions and 41,832 runs [21]; the planted task was repeated back in 47 of 48 model-concept cells [23].
- Changed: the .94 figure (see flags), the 90% figure, the NLA sentence, "other labs".
- Changed: "Hypothesis B: a weaker version is supported (words are a report channel on top of a larger engine)". The draft says only that words are an imperfect report in people and models. The "larger engine" conclusion was the original author's judgment and isn't carried over as a finding. No change to the simulation rating (None).
- Added: Binder's abstract reports that models predicted themselves better than a second model trained on their behavior, on simple tasks only [27]. The original omitted this result, which counts somewhat against "model self-reports are only copied theory".

## Cold-reader assessment
The observer experiment is the hardest step: "being accurate doesn't show inner access" takes a moment. The "Can a model look inside itself" section is dense, with five studies in a row. The split-brain picture relies on crossed lines; the text before it explains the crossing.

## Moved from the article
### Content kit
#### 60-second script

A man's right hand is shown a chicken claw. His left hand points at a shovel. Asked why, his speaking half says: you need a shovel to clean out the chicken shed. [8]

He never saw the snow picture that made him choose it. He didn't know he didn't know.

In another study, people were handed a face they hadn't picked and most didn't notice. Then they said why they liked it. [2, 3]

Now AI. Researchers slip a hint into a prompt. The model follows it, and its written reasoning never mentions it, in most cases. [11, 13] Claude says it added 36 and 59 by carrying the one. Its insides show a different method. [15]

Same fault? Partly. But the model learned to explain from us. It copies the way we justify things. [15]

So no, this doesn't make us a simulation. It makes explanations a bad witness, in both.

Editor's caution: the script's first lines are wrong. In the source the claw is flashed to the left hemisphere (not "a man's right hand"), and the snow scene to the right. Fix before use.

#### Slide outline

1. Title over the dots-and-pills picture
2. The chicken claw and the shovel [8]
3. Nisbett and Wilson: the stockings and the denial [1]
4. Choice blindness: the swapped face [2, 3]
5. How often it works: 26% to 91%, and why that range matters [3, 6, 25]
6. Models: the hint test [11, 13]
7. The 36+59 sum and the carried one [15]
8. Where the comparison is fair
9. Where it breaks: models copied our explanations, and can be tested from inside [15, 29]
10. What it does to hypotheses A and B
11. Close: explanations as a bad witness

#### Short quotes

Each was matched against its source by the page checker.

> "you need a shovel to clean out the chicken shed." [8]

> "virtually all subjects denied it" [1]

> "the reveal rate is often below 20%" [13]

> "Claude sometimes makes up plausible-sounding steps to get where it wants to go." [15]

> "confuses unfaithfulness with incompleteness" [20]

#### Visual ideas

- The dots-and-pills picture at the top. Drawn for this project, so free to use.
- Press secretary outside the meeting room: a short comic. Needs drawing.
- Two columns of the same set-up, a swapped face and a planted hint, side by side. Needs drawing from [3] and [11].
- Bar of detection rates from 9% to 58%, sourced to [3, 5, 6, 25]. Needs drawing.
- Anthropic's own diagrams belong to Anthropic. Ask before reusing them.

### Existing media
I opened no books, films or videos for this page. The papers above are the evidence, and nothing from media is used as evidence.

I haven't searched video sites or bookshops. The one gap I can name from the papers themselves: Wu and Ou have each laid choice blindness next to model behaviour in a preprint, but I found no popular treatment that sets the human swap trials, split-brain interpreter and model hint tests side by side while keeping their differences. [23, 25]

### Rabbit holes
#### What it does to hypotheses A and B

For A, nothing. Under A, an organism's explanations would be reports of a hidden LLM's workings, and LLMs report their own workings unreliably. [15, 18] That predicts unfaithful explanations. So does the ordinary view that brains narrate after the fact. Both predict the same thing, so the result can't favour A. [My reasoning.]

For B, it narrows the claim. "People think in words" isn't what the evidence says. The reasons people give in words can differ from what drove the choice. [1, 2] The same holds for model reasoning in words. [11, 13] So words look like a report layer on top of a larger process in both. The page on hypothesis B reaches the same view from another direction. See [the language and thought page](hyb-6-language-thought.md).

A twist on B: models learned to explain from human explanations, so the shared fault is partly inherited. [15] That makes the match weaker evidence of any deeper link.

#### Other threads

- Can models introspect at all? Lindsey's concept-injection study says sometimes, and Binder and colleagues define introspection as knowledge from internal states rather than training data. [18, 27] The mechanism work finds detection holds across prompt formats, with moderate rates and no false positives. [19]
- Can the check on models be better than the check on people? Anthropic's natural language autoencoders turn activations into text and score them by whether a second copy can rebuild the activation, so accuracy is tested and not assumed. [29] People have no equivalent. Choice blindness is the nearest, because the experimenter knows the true choice.
- Is the gap fixable? Jia and colleagues train models so reasoning routes through the visible chain and report shortcuts becoming more visible. [26] OpenAI's team warns that training against a monitor can teach models to hide intent. [16]
- Related entries: [HYA-11](../topics/hypothesis-a-llms-drive-organisms.md#hya-11), [HYA-12 on dissociative identity](../topics/hypothesis-a-llms-drive-organisms.md#hya-12), [HYB-9](../topics/hypothesis-b-thinking-in-words.md#hyb-9), [HYB-10 on monitorability](../topics/hypothesis-b-thinking-in-words.md#hyb-10) and [HYB-13](../topics/hypothesis-b-thinking-in-words.md#hyb-13). Also the [no-controller page](hya-5-no-controller.md).

### Source access notes
- Johansson and others' 2005 Science paper. I read the abstract on the Lund record and used the 2006 follow-up for the 26% figure. The sample sizes weren't checked.
- Nisbett and Wilson's 1977 paper was read in the review, position-effect, halo and observer sections. I didn't read the whole of it.
- White's 1988 review and Birnbaum and Stegner's 1981 critique of the 1977 paper weren't opened. What I say about the stalled follow-up comes from the 2006 Lund paper's account of them. [3]
- I found no direct replication of the stockings study or of the 1977 observer experiment, and didn't find a meta-analysis of choice blindness. A search turned up none, but that isn't a proof there is none.
- Gazzaniga's 1995 review was read at the interpreter passage only. I didn't count patients. The Volz and Gazzaniga 2017 reply and Pinto's response weren't opened; I used Rosen's 2018 summary of the exchange. [10]
- Most 2026 model papers are single preprints read as abstracts. Ou, Wu and Young are single authors. Their numbers are not checked by anyone else that I could find.
- Chen and colleagues' sample sizes, and the per-model detail in Lanham, weren't checked.
- I didn't open the Binder paper beyond its abstract, so I don't report its results.
- Media wasn't searched.

### Other
Original "not yet run" tests and author suggestions:
- Give people and models the same swap task and have the same coders rate both groups' reasons. Wu's preprint moves toward this but isn't a matched design. [25] My suggestion.
- Run the Nisbett-Wilson observer test on models properly: can an outsider predict a model's behaviour as well from the description as from the model's own explanation? Hong and Roth find that explanations do improve predictions of a model's answers, which is a different question from whether the explanations are faithful. [30]
- For hypothesis A there's no test here. To count as evidence, A would have to predict something about human self-explanation that ordinary biology doesn't. I can't name one. [My reasoning.]

## Sources moved here
None.

## QC pass
- Hook: "Some people see that match as a clue" had no source (the original framed it as this project's hypothesis). Reworded as "It's tempting to read".
- Checked the moral-survey figures, Arcuschin rates, 20% injection rate, 55.4%, Binder's simple-versus-complex result and the Opus 4.5 prefill figures against sources 4, 14, 18, 19, 22, 27 and 28. No change.
- Editor restored the shared-authorship point (Perez and Bowman on [11, 12, 13]) after the faithfulness results, as the QC pass suggested. Wording from the original page; authorship of [12] and [13] not re-verified.

## Final pass

- 3 US spelling fixes. No consistency changes.

## Decisions applied

- Added the Claude-model authorship sentence at the first Anthropic reasoning-model passage.
