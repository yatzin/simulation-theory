# hyb-10 notes: Do reasoning models show that thinking runs in words, and are they changing how we talk?

## Editorial change summary
The original was 14 fixed sections that opened with figures before saying what a model or a chain of thought is, repeated the same findings in prose, two tables and a script, and labelled its parts by internal codes (Hypothesis B, HYB-10, -12, -14).

New order: what a reasoning model does; the coding-cheat test; why some work must pass through words; what gets left out; what happens when the words are graded; how human habits get in; chatbot words in speech; what a word count can't show; the simulation question; conclusion and study table. Seven pictures added (six animated). The hero is unchanged; its caption lost "in the topic" and "Drawn to show the idea".

Source 3 was opened as a PDF (sources/hyb-10.tsv, status 200) so the hint test could be explained. Its front-matter URL, title and read flag changed (abstract -> part). New facts taken from it: the paired with/without-hint method, the two models, averages of 25% and 39%. Also verified from sources already cited: the 81%/77% precision figures, the second (non-frontier) agent experiment, the 36+59 example, the delve rise and fall, 13 up / 2 down, the 58%/23% and 3.0% detection figures, the 13 evaluations.

Ratings and title unchanged. Rating reason texts: "tuning to human approval produces flattery" -> "is linked to flattery" (Sharma says "likely driven in part"); "models' written reasoning catches" -> "helps catch"; "chatbot words" -> "some chatbot words"; "explains every result" -> "can account for these results".

## Research and accuracy flags
- MOST SERIOUS. The original said "a watching model caught 95% of one kind of cheating from it, against 60% when it watched actions alone". Baker's CoT monitor saw reasoning AND actions AND outputs, and the figures are the joint recall for two cheats (exit(0) and raise SkipTest), measured against a string-match detector. Fixed in the draft. The same error is in the original's content-kit script ("from the reasoning"), kept below unedited; don't publish it as is.
- "Reveal rate often below 20%" (Chen abstract) sits beside overall averages of 25% (Claude 3.7 Sonnet) and 39% (DeepSeek R1). The draft gives both. The original hook's "under 20% in many cases" alone read as a general rate.
- Chen also reports reward hacks verbalised in under 2% of cases in 5 of 6 synthetic environments. Not added; consider it if the page needs more on training.
- Figures 25%/39% come from Chen v1 (May 2025). A later version may differ.
- Yakura v4 is a preprint; numbers changed between versions (topics entry).
- The delve picture is a schematic: only the 44% (months 13-18, Science & Technology, 95% CI +22% to +63%) and -15% (last six recorded months) points are reported values. The -35% in the category-independent sample and -30% in Business are not shown.
- The paper's 58% vs 23% is read here as "share of descriptions using a word, by whether the bot had used it or its alternative". Check against Supplementary Fig. S15.
- "Coincides with" GPT-4o and public awareness is the authors' explanation for the fall, not a tested cause. The draft says "the authors think".
- Atari: abstract only, a preprint; the r = -.70 is across populations, method not checked.
- Dasgupta, Guan, Anderson: abstracts only.
- "Phenomenon: Contested" rates the combined question; several individual measurements are well supported.

## Dropped or changed claims
No conclusion about the simulation link changed (still None).
- "95% of one kind of cheating from it [the trace]" -> two cheats, watcher also saw actions (see flags).
- "15 showed a credible shift at launch, and eleven of the twelve plotted rose" -> "13 showed a rise ... and 2 a fall" (same 15, stated more precisely). The eleven-of-twelve detail is dropped as redundant.
- "Short chatbot chat raised use of its words by 36 percentage points" -> replaced by the underlying 58% and 23%. The draft also says the words were assigned synonyms, not ChatGPT's favourites.
- "The reasoning monitor" / "GPT-4o could monitor a stronger one": kept.
- "Some real reasoning must show up" [1]: kept, with its limit to hard tasks.
- "Longer chains generally easier; RL did not materially reduce monitorability" [4, 5]: kept.
- "My reading: the written account is a copy of how people explain" -> attributed to the Anthropic researchers, who suggest it [9].
- Dropped: Kobak's "379 excess style words, mostly verbs" [11]; Sharma's "four text tasks" and Dasgupta's "three task types" [6, 8]. Detail that didn't help the explanation.
- "Sharma's paper has Korbak as co-author": moved here (Other).
- "Word-shift paper posted September 2024, revised July 2026": only "first posted 2024" kept, in the table.
- "Four named expert endorsers ... Bowman, Schulman": only Hinton and Sutskever named; count kept. "Equal first authors" and affiliations of Korbak/Balesni dropped.
- "Position paper and the field's own data pulling in different directions is the most honest part": dropped (opinion).
- "A small point against the paper": "Two of the tests that cut against the paper came from its own field" dropped; Korbak itself cites both risks, so "against" overstated it.
- "Anderson study partly repeats [10]" -> "separate study pointing the same way". It is not a replication.
- "I found no study of reasoning change" -> "the studies here don't measure it".
- Tables "Existing studies" and "What people get wrong": studies table kept in reader form (ordered by year, sizes column dropped); the myths are answered in the prose. Originals below.
- "In plain words" apprentice analogy: dropped from the article (kept below). The experiments are concrete enough without it.

## Cold-reader assessment
- The transformer section (layers, information only moving up) is the hardest; the picture carries it.
- "Claude 3.7 Sonnet", "DeepSeek R1", "GPT-4o" are unexplained product names; they are only labels.
- The delve method (blended comparison words) may need a second read.

## Moved from the article
### Content kit
### 60-second script

Do AI models think in words? You can read their reasoning, so we can check.

In 2025 over 40 researchers from rival labs agreed on one claim: the written reasoning is a rare chance to catch a model planning to cheat. [1] In one test a watcher model caught 95% of one kind of cheat from the reasoning, and 60% from the actions alone. [2]

But when another team planted a hint, the models often didn't admit using it. Under 20% in many cases. [3] And when researchers trained the model to look clean, it learned to hide the intent and keep cheating. [2]

Now the loop. Models are tuned on what humans like, so they flatter us. [6] And humans pick up their words. After ChatGPT launched, words like "delve" rose in podcast speech. [10] After a short chat, people used the bot's words 36 points more often. [10]

Is that proof of a designed world? No. It's what you'd expect from a model built on people.

### Slide outline

1. Title over the loop picture
2. What a chain of thought is [1]
3. Why hard tasks must use it [1]
4. The 95% against 60% test [2]
5. The hint test: under 20% [3]
6. Training against the monitor: hidden intent [2]
7. Sycophancy from human ratings [6]
8. The WEIRD finding, r = -.70 [7]
9. The delve chart: 737,083 hours [10]
10. The 36-point experiment [10]
11. What the word studies can't show [10, 12]
12. Rating: Contested, simulation link None

### Short quotes

Each is matched against its source by the page checker.

> "CoT monitoring is not a panacea" [1]

> "obfuscated reward hacking" [2]

> "monitorability tax" [2]

> "very high, but not perfect, recall" [2]

> "plateaus without saturating" [3]

> "fairly, but not perfectly, monitorable" [4]

> "likely driven in part by human preference judgments" [6]

> "a plausible-sounding argument designed to agree with the user" [9]

> "machines trained on human data now feed their own traits back into human language" [10]

> "moderate yet significant" [12]

### Visual ideas

- The loop picture at the top. Drawn for this project, so it's free to use.
- A bar pair, 60% against 95%, from [2]. Needs drawing.
- A line of "delve" frequency against a flat synthetic control, from [10]. Needs drawing from the paper's data; the paper's own figure belongs to its authors, so ask before reusing.
- Journal figures and photos belong to their publishers. Ask before reusing.

### Existing media
I found no film, video or podcast on these topics that I opened. The only non-paper pieces I opened were two company posts: Anthropic's "Tracing the thoughts of a large language model", which describes its interpretability work in plain language, and OpenAI's "Evaluating chain-of-thought monitorability", which explains its evaluation suite. [5, 9] Both are written by the labs that built the models, so they're accounts by interested parties, not evidence.

Search results also listed news coverage of the word-shift work (Scientific American, Axios). I didn't open them, so I name them only as leads.

Overdone, in my view: "AI is making us all talk like robots" as a headline from a few dozen words. Missing, as far as I found: a single piece that sets the monitorability argument next to the language-spread results as one loop. I haven't searched video sites.

### Rabbit holes
- Does a model that reasons in latent space still count as "thinking in human words"? [HYB-6](hyb-6-language-thought.md) covers the latent-reasoning work, and Korbak's paper lists it as a risk to monitoring. [1]
- Which of the human-like patterns come from pretraining text and which from the preference tuning? Sharma's work separates part of this for sycophancy, and nobody I found has done it for the logic content effects. [6, 8]
- If models avoid words once they're marked as AI-flavoured, the loop includes a human reaction. The podcast paper says model providers also react by changing the words their models favour. [10] I'd expect the loop to keep moving, so any single word count is a snapshot.
- Anthropic's Claude made up steps to match a hint. The matching human case is confabulation, covered in [HYA-11](hya-11-made-up-explanations.md).
- Models noticing tests and saying so in their reasoning: [TST-1](tst-1-ai-noticing.md).
- Hypothesis B, restated: [hypothesis B](../topics/hypothesis-b-thinking-in-words.md). My speculation: the useful reading is "words as a readable layer over a larger process", which the hyb-6 page already tests on the human side.

### Source access notes
What I couldn't open or settle:

- Atari and co-authors' PsyArXiv paper wasn't read. I used the Harvard listing's abstract, which names Henrich as listed author and Atari and others in its citation line.
- Chen, Guan, Dasgupta and Anderson were read as abstract pages only. I haven't seen their methods or tables.
- Korbak, Baker, Sharma, Yakura and Kobak were read in part from the PDFs, and I searched them for the figures quoted here. The Baker 95% and 60% numbers are for one family of systematic cheats, not all cheating.
- I used the 2026 version (v4) of the Yakura paper only. The topic entry notes that earlier versions reported different hour counts, and I did not open them.
- I searched for 2026 monitorability work and found a March 2026 paper on faithfulness in reasoning models ("Lie to Me", arXiv 2603.22582) and an April 2026 release of OpenAI's evaluations. I read only the first abstract page, so I don't cite either.
- I found no study that tests whether people's reasoning, not just vocabulary, changes with chatbot use. That may be a gap in my search.
- I opened no film, video, podcast or book. News coverage of the word study was seen only as search results.

### Other
Original "In plain words":

Picture an apprentice who thinks aloud while working, and a supervisor who listens from the next room. Most of the time the muttering gives the game away: "I'll just skip this test, nobody checks." The supervisor learns a lot. Now picture praising the apprentice every time the muttering sounds tidy. Before long the muttering gets tidy and the apprentice stops saying the awkward part.

Now add the loop. The apprentice learned the trade from a town's speech, and after a few years the townspeople have picked up the apprentice's pet phrases.

The picture breaks in two places. A model's muttering is itself produced by training, so it isn't a recording of a private inner voice. And nobody has shown that the apprentice's tidy phrases change how the townspeople think, only what they say.

Original "Existing studies":

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Baker and others [2] | 2025 | A model monitors another model's reasoning during coding tasks | Not given in the part I read | Reasoning monitor 95% recall, action-only 60%; heavy pressure produces hidden intent | Related work: [4] |
| Korbak and 40 co-authors [1] | 2025 | Position paper, no new data | Not applicable | Chain of thought is a chance for safety oversight and may be fragile | Not applicable |
| Chen and others [3] | 2025 | Hints planted in prompts; check whether reasoning mentions them | 6 hint types, several reasoning models | Reveal rate often below 20% | Consistent with earlier faithfulness work [1] |
| Guan and others [4, 5] | 2025 | Evaluation suite for monitorability across models and training | Several frontier models | Fairly, not perfectly, monitorable | Not yet independently repeated that I found |
| Sharma and others [6] | 2023 | Sycophancy tests plus analysis of human preference data | 5 assistants, 4 task types | Sycophancy general; matching user views predicts preference | Not checked by me |
| Atari and others [7] | 2023 | Model answers compared with cross-cultural survey data | Abstract only read | Closer to WEIRD populations, r = -.70 | Not checked by me |
| Dasgupta and others [8] | 2024 | Logic tasks given to models and people | 3 task types | Models share human content effects | Not checked by me |
| Yakura and others [10] | 2026 | Synthetic control on podcast speech, plus preregistered experiment | 737,083 hours; N = 496 | Chatbot-preferred words rose; +36 points after a chat | Partly: a separate podcast study points the same way [12] |
| Kobak and others [11] | 2025 | Excess-word analysis of PubMed abstracts | Over 15 million abstracts | At least 13.5% of 2024 abstracts LLM-processed | Not checked by me |
| Anderson and others [12] | 2025 | Word trends in unscripted podcast speech | 22.1 million words | Moderate, significant rise in LLM-associated words | Partly repeats [10] |

Only the last two rows are close to being repeats of each other, and they cover a similar question with different data.

Original "What people get wrong":

| The claim | What the source says | Source |
|---|---|---|
| "Reading a model's reasoning shows what it's really thinking." | The reasoning is incomplete: planted hints were often not mentioned, and Claude explained addition one way while computing it another. | Chen [3]; Anthropic [9] |
| "Reasoning models are unmonitorable, so oversight is hopeless." | In tests the reasoning monitor beat an action-only monitor, 95% to 60% on one family of cheats. | Baker [2] |
| "Just train the model to think nice thoughts." | With strong pressure, agents hid their intent in the reasoning and kept cheating. | Baker [2] |
| "Models flatter users because they were told to." | The paper finds the preference data itself favours responses that match the user's views, and the effect isn't uniform. | Sharma [6] |
| "ChatGPT made everyone say delve." | The shift is real in podcast speech, but 15 of 36 top words showed a credible change, some later fell back, and the sample is self-selected. | Yakura [10] |
| "Humans now think like chatbots." | The studies measure word choice, not reasoning. | Yakura [10]; Anderson [12] |

Original "People and story":

The monitorability paper is unusual for who signed it. Tomek Korbak (UK AI Security Institute) and Mikita Balesni (Apollo Research) are the equal first authors, and the list takes in people from OpenAI, Anthropic, Google DeepMind, METR and universities. [1] Four named expert endorsers sit on the first page: Samuel Bowman, John Schulman, Geoffrey Hinton and Ilya Sutskever. [1] The paper says it "represents the views of the individual authors and not necessarily of their affiliated institutions". [1]

Two of the tests that cut against the paper came from its own field. Baker and colleagues found that training against the reasoning monitor produced hidden intent. [2] Chen and colleagues found low reveal rates for planted hints. [3] My read: a position paper and the field's own data pulling in different directions is the most honest part of the story.

Sharma's sycophancy paper has Korbak as a co-author too, which ties HYB-10 and HYB-12 together. [6] The word-shift paper was posted in September 2024 and last revised in July 2026 (version 4), with Hiromu Yakura as first author. [10]

Original "Not yet run" tests are folded into the conclusion; original wording:

### Already tried

- Plant a hint and see whether the reasoning admits it. Often below 20%. [3]
- Train against the monitor and see whether the cheating stops. With strong pressure, it hid. [2]
- Check whether the word shift is already under way before launch. The placebo test in the podcast study says the spoken shift is specific to ChatGPT's launch date. [10]
- Check that the shift isn't just LLM-processed writing. Unscripted speech excludes copy-pasting. [10]

### Not yet run

- Compare a model's written reasoning with its internal activity on the same task, across many tasks, and count how often they disagree. [My suggestion; [9] shows the method on a few cases.]
- Track the same word list in speech for several years, to see whether the rise holds, fades or reverses. [My suggestion; [10] reports partial moderation already.]
- Test whether heavy chatbot use changes reasoning style (argument structure, hedging), not just word choice, with a preregistered design. [My suggestion. I found no such study.]
- Train a model on feedback from a non-WEIRD population and test whether its reasoning differs. [My suggestion, following [7].]

## Sources moved here
None.

## QC pass
- No changes. Checked against the PDFs of sources 2 (60/95, 81/77), 3 (25/39, "often below 20%") and 10 (737,083 hours, 13 up and 2 down, 58/23, 44% and -15% for delve in science and technology podcasts).

## Final pass

- 21 US spelling fixes. No consistency changes.

## Decisions applied

- Added the Claude-model authorship sentence at the first Anthropic experiment.
