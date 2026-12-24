# hyb-6 notes: Do we think in words?

## Editorial change summary
- The original opened on "No.", gave the verdict before any background, and was written around the project's "hypothesis B".
- New order: three separate questions, inner speech sampling, weak inner voice, aphasia and logic, where words matter, inside a model, the J-space, unfaithful reasoning, study table, conclusion.
- Added plain explanations of aphasia, fMRI and the language network, the logic puzzle, false belief, word-pieces, chain of thought and latent reasoning.
- New pictures: hyb-6-hero, -sampling, -brain-sentences, -puzzle, -brain-logic, -false-belief (animated), -loop-words (animated), -loop-latent (animated), -swap (animated). The old hyb-6.svg is no longer used by the draft.
- Content kit, existing media, rabbit holes and source-access notes moved here.

## Research and accuracy flags
- Color: the original presented the 2007 Russian-blues result with no caveat in the body. Its 2020 re-run (Martinovic and others, abstract opened 2026-12-24, new source [31]) found no speed advantage at the blue boundary. The abstract doesn't say the verbal-distraction condition was re-run. Reading both full papers would settle what survives.
- Outside replication of the J-space: the original table said "No outside replication found", but Anthropic's own post says Neel Nanda's commentary includes an independent replication of some findings on an open-weight model. Corrected. The commentary itself wasn't opened; reading it would show which findings.
- Homesigners: the original didn't say there were only 4, or that the authors write "language and/or educational experiences". Both added.
- Hurlburt, Heavey and Kelsey [1]: the PDF now returns a bot check, so the 26%, 0-75%, 5 of 30, 6 of 21 and questionnaire claims were not re-verified in this pass. They match docs/hyb-1 and the original. Opening the PDF in a browser would settle it.
- Brannon commentary [10] and the other PMC pages [7, 15]: blocked to the script; [10] was re-read through a web fetch, [7] and [15] through Europe PMC. The primary Varley paper is still unread.
- Logic study: the draft reads the 2025 preprint plus the 2026 PNAS abstract [11, 12]. Details such as 29 adults and patient scores come from the preprint and may differ in the published version.
- [7] is read as abstract. The banana is an illustration of object color knowledge added for readers, not an item reported in the abstract.
- "Partly built into the method" (J-space) is a judgment from the post's own description of the method, not a limit Anthropic states in those words. The single-token limit is stated in the post.
- Phenomenon rating "Contested" covers several different claims; the bold "people think in words" claim looks closer to refuted. Left unchanged.
- Much of the model evidence, including the J-space, is Anthropic studying Claude, and this rewrite was done by a Claude model. A human check of that section is worthwhile.

## Dropped or changed claims
- No change to the simulation conclusion: link stays None.
- Changed materially: color effect now reported as not replicated (was "as close as the field gets to catching a word taking part in a perceptual judgment"; "with small effects" dropped).
- Changed: J-space replication status (see flags).
- Softened: homesigner result (4 people, education confound).
- Softened: "Some dishes may only exist because the menu has a name" and the restaurant analogy dropped.
- Softened: "models do the same thing" (script) not carried into the article.
- Dropped: "most direct look at it that I found", "neat inversion" remark, "Which part of you is the menu?" (opinion or kit).
- Dropped from body, moved here: [27] probes for misaligned latent reasoning, [28] opaque serial depth (both in rabbit holes below).
- Dropped: study-table "Replicated?" column, replaced by "What kind of work"; the replication remarks were "not checked" notes. They are kept under Other.
- Added: de Varda reply's prediction for latent models [30] in open tests; authors' two-patient limit [11]; word-built workspace versus human formats [21].

## Cold-reader assessment
- The J-space section is the hardest: "internal patterns linked to a word" stays abstract until the spider example.
- "Unsymbolized thinking" may feel slippery; the source definition is itself hard to picture.
- The theory-paper sentence on latent search limits [26] is very compressed, because the abstract is highly technical.

## Moved from the article
### Content kit
#### 60-second script

You probably think you think in words. Mostly you don’t. [1]

When researchers beeped people at random and asked what was in their heads, inner speech showed up in about a quarter of moments in one small group. Some had none at all. [1]

Brain damage can wipe out a person’s grammar, and they can still do arithmetic. In a 2026 paper, two patients with profound language loss still passed logic tests. [10, 11]

Now the strange part. The newest research on AI says models do the same thing. Anthropic found that Claude keeps a small workspace of word-linked ideas it never writes down. Swap one word inside, “spider” for “ant”, and the answer changes from 8 legs to 6. [21]

But that workspace holds under a tenth of what the model computes. Fluent speech doesn’t need it. [21]

So words are the menu, not the kitchen. Except that some dishes may exist only because the menu has a name. Which part of you is the menu?

#### Slide outline

1. Title over a field of dots with a few yellow word-pills on top
2. The assumption: you think in words
3. Beeper study: 26% of moments, 0–75% by person [1]
4. People with a weak inner voice, and what they lose [2]
5. Aphasia: no grammar, still arithmetic [10]
6. 2026 logic study: language network silent [11]
7. The other side: words change colour judgments [3]
8. Models: written reasoning versus latent reasoning [17, 19]
9. Claude’s J-space: swap a word, change the answer [21]
10. The catch: it holds under a tenth of the activity [21]
11. What hypothesis B gets right and wrong
12. Close: words as menu, not kitchen

#### Short quotes

Each was matched against its source by the page checker.

> "even when language is lost, much complex thought is retained." [10]

> "Inner speaking does occur in many, though certainly not all, moments of pristine inner experience." [1]

> "can capture types of reasoning that are not easily represented in words." [19]

> "Human reasoning is also often opaque to introspection and verbalization" [30]

#### Visual ideas

- The pills-and-dots picture at the top. Drawn for this project, so it’s free to use.
- A restaurant cutaway, menu in front and kitchen behind. Needs drawing.
- Two bar strips: how often inner speech appears, 0% to 75% by person. Needs drawing from [1].
- The “spider to ant” swap as a three-step comic. Needs drawing.
- Anthropic’s own diagrams belong to Anthropic. Ask before reusing them.

### Existing media
I opened no books, films or videos for this page. The MIT page lists a Scientific American piece called “You don’t need words to think” among its press mentions. I haven’t read it. [9] The Scientific American article I did read covers the inner-voice study and is news reporting, not evidence. [2]

I haven’t searched video sites. Nobody I found has put the 2026 Claude findings side by side with the human aphasia evidence, which seems the most obvious gap.

### Rabbit holes
- A caveat on the J-space finding. The authors say they went looking for representations “positioned to influence what Claude might say.” So finding word-linked ones is partly built into the search. [21] That’s my reading of their method, not their stated caveat.
- Does latent reasoning make models harder to oversee? A 2025 paper by researchers at several labs calls monitoring a model’s written reasoning a chance that may be fragile. [24] A 2026 study found a model can hide an objective that needs reasoning and a monitor reading only its output misses it. [25] Another found linear probes could detect misaligned latent reasoning in a model trained for the purpose. [27] A third proposes a measure for how much unwritten reasoning a design allows. [28] See [HYB-10](../topics/hypothesis-b-thinking-in-words.md#hyb-10) and [HYB-9](../topics/hypothesis-b-thinking-in-words.md#hyb-9).
- Do models notice they’re being tested without saying so? Anthropic’s text-translation tool suggested Claude suspected a test in 16% of destructive-coding checks and 26% of SWE-bench Verified problems without voicing it, against under 1% of opted-in real claude.ai use. [22] Switching off J-space words like “fake” made Claude Sonnet 4.5 blackmail in some runs. [21] See [the AI-noticing-tests page](tst-1-ai-noticing.md).
- Is the shared multilingual concept space a language of thought? See [HYB-5](../topics/hypothesis-b-thinking-in-words.md#hyb-5).
- Does a model’s internal workspace lose its words once models are built for latent reasoning? A 2026 theory paper says single-vector continuous thought has hard limits for parallel search. [26]
- For hypothesis A, nothing here points to a central model driving organisms. See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md).

### Source access notes
What I couldn’t open or settle:

- The Fedorenko, Piantadosi and Gibson Perspective itself. Nature returned a bot check, so I used the publisher abstract on RePEc and the MIT write-up.
- The published PNAS version of the logic paper. I read the bioRxiv preprint and the PNAS abstract through Europe PMC, so the two may differ.
- Varley and Siegal’s original aphasia papers. I used Brannon’s commentary on them.
- The Lupyan, Gentry and Zettersten paper itself. The SAGE page returned 403, so I read only the abstract through Europe PMC.
- The Nedergaard and Lupyan 2024 paper. I used the Scientific American report. The commentary on it (Brinthaupt and others) returned a bot check.
- Anthropic’s J-space paper and its invited commentaries. I read the summary post only. I haven’t seen how many tests or prompts sit behind each result.
- The PLoS Biology and Cell papers are abstract-level reads. Gagne and Coppola’s sample size wasn’t checked.
- Hu’s comment on the de Varda paper, which de Varda and colleagues answer in [30], was not opened. Sample sizes for Chen and others weren’t checked.
- I did not check replication status of infant looking-time results or of the Russian-blues effect. The topic file notes a 2020 challenge that wouldn’t open.
- A Lind commentary disputing a complete absence of inner speech, and Nisbett and Wilson 1977, were not opened.
- Several 2026 model papers are single preprints, read as abstracts, and not yet reviewed by others as far as I can tell.

### Other
#### Original study table
| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Hurlburt, Heavey and Kelsey [1] | 2013 | Random-beep experience sampling, review of earlier samples | 30 students (and 21 in another sample) | Inner speaking in 26% of moments, 0–75% by person | One lab’s method, disputed against questionnaires |
| Winawer and others [3] | 2007 | Speeded colour judgment with verbal or spatial distraction | 26 Russian and 24 English speakers | Advantage across the Russian blue boundary, erased by a verbal task | A 2020 challenge is reported, not opened |
| Brannon on Varley and others [10] | 2005 | Language and maths tests in patients | 3 patients | Grammar lost, mathematical syntax intact | Similar patients in earlier work, per [10] |
| Gagne and Coppola [6] | 2017 | False-belief and perspective tasks | Not checked | Homesigners passed perspective tasks, not false belief | Not checked |
| Nedergaard and Lupyan, via [2] | 2024 | Four tasks, strong versus weak inner voice | 47 and 46 people, screened from 1,037 | Worse on word recall and rhyme, same on two others | Not replicated that I found |
| Fedorenko and others [8, 9] | 2024 | Review | n/a | Language not engaged in many tasks, and not needed | Contested by [5] |
| Logic and language preprint [11, 12] | 2025–26 | fMRI plus patient tests | 29 adults, 2 patients | Language network silent for logic, patients intact | The authors call the two-patient part small |
| Cell inner-speech study [15] | 2025 | Motor-cortex recordings | 4 people | Inner speech decodable in real time | Not replicated that I found |
| Coconut [17] | 2024 | Train models to reason in latent space | Benchmarks | Better than written chains of thought on search-heavy logic | A 2026 theory paper finds limits [26] |
| Chen and others [23] | 2025 | Hints in prompts, check if the chain mentions them | 6 hint types | Reveal rate often below 20% | Not checked |
| Anthropic J-space [21] | 2026 | Read and edit internal patterns in Claude | Not given in the post | Word-linked workspace, causally used | No outside replication found |
| de Varda and others [29] | 2025 | Chain-of-thought length against human reaction time | 7 tasks | Length tracks human cost | Challenged by Hu, answered [30] |

Most of the human evidence is small samples and a few patients. Most of the model evidence comes from one lab’s tools on its own models, and Anthropic says its methods capture “a fraction” of what a model computes. [20]

## Sources moved here
  27: {title: "Ulterior motives: detecting misaligned reasoning in continuous thought models", who: Sharan Ramjee, year: 2026, url: "https://arxiv.org/abs/2604.23460", read: abstract}
  28: {title: "An operationalization of opaque serial depth", who: "Nathan Sheffield and others", year: 2026, url: "https://arxiv.org/abs/2611.17495", read: abstract}

## QC pass
- Color study sample: text and table now say 21 of each group were analyzed (26 and 24 were recruited), matching hyb-4.
- Source [6] marked read: part (was abstract). The full paper was opened; group size of 4, schooling and comparison groups confirmed.

## Final pass

- 1 US spelling fixes. No consistency changes.

## Decisions applied

- Phenomenon reason now gives the harsher reading. Rating unchanged.
- Added the Claude-model authorship sentence at the first Anthropic research passage.
