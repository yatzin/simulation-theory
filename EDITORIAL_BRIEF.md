# Editorial brief

One agent rewrites one article. The prompt gives the file name and page id.

The pages in `docs/` hold good research but read like research notes poured into a fixed 14-section form. Your job is to turn one of them into a real article that teaches. The test: a reader who knows nothing about the subject starts at the top, follows it without outside help, and finishes able to explain to a friend what is known, what is disputed and what is unknown.

You are editing research, not writing fiction. Accuracy beats narrative every time.

## The reader

- Intelligent and curious adult, no background in physics, philosophy, computer science or religion.
- Wants the real arguments, not entertainment, and doesn't want to be talked down to.
- May land on this page first, from a search or a social post, without reading any other page.

## Read first

1. This brief, all of it.
2. Your original article `docs/NAME.md`, all of it, before changing anything.
3. `editorial/PAGE_MAP.md`, for cross-references.
4. The approved model article `drafts/phy-1-double-slit.md`: read its first three sections (through "What changes when the path is recorded") for tone, paragraph length and how pictures are introduced, and open `docs/phy-1-step-buildup.svg` and `docs/phy-1-step-waves.svg` as examples of animated step pictures. Where `tools/ANIMATION.md` disagrees with this brief (it says only the top picture animates), this brief wins.
5. Only if a claim in your article is unclear: the covered entries in `topics/` and your source log `sources/ID.tsv`. Don't read other articles beyond a quick look at one you link to.

## What you write

Two files. Touch nothing else.

- `drafts/NAME.md`: the rewritten article (same file name as the original).
- `editorial/ID-notes.md`: the companion file (ID is the page id, e.g. `phy-1-notes.md`).

You may also add new SVG pictures to `docs/` (see Pictures). Don't edit any existing file in `docs/`, or anything in `topics/`, `sources/`, `TOPICS.md` or `tools/`. Don't run git or `tools/index.py`.

## Method

1. Read the original. Write down, in your scratch folder, the one question the article answers and what a newcomer must know before that question makes sense.
2. List every concept and term the article relies on. Order them so each one is explained before it's used.
3. Outline the new article in that order. Discard the old section order; nothing stays where it is only because it was there.
4. Write the draft in several steps (it is long; write a few sections, save, continue).
5. Make an accuracy ledger in your scratch folder: every sentence in the original that carries a citation or a number, and where it went (kept in the draft with the same citation, moved to the notes file, or dropped and why). Nothing cited may vanish without an entry.
6. Paragraph pass. For every paragraph ask: what is its one point; does the reader have the background for it; is it concrete; is there jargon it doesn't need; is it longer than it needs to be; does it follow from the paragraph before; does it move the reader forward. Rewrite any paragraph that fails. A scientifically accurate paragraph is not automatically a good explanatory one.
7. Section pass. At the end of each section, check that the reader now knows enough to follow the next one. If not, add the missing step.
8. Reader test. Read the whole draft as someone who has never studied the subject (not as the researcher). Does the opening interest without confusing? Does every picture make sense when you reach it? Can you follow without stopping to work things out? Does any sentence sound like a note to self, an instruction or AI filler? Does every table make sense? If any answer is no, revise and read again.
9. Build and check (see Finish).

## Article format

Front matter stays as it is, with these exceptions:

- Set `updated: 2026-12-23`.
- Keep `id`, `title`, `covers` and both ratings unchanged. If you think a title or rating is wrong, say so in the notes file. You may rewrite the short reason text that goes with each rating, but only to remove first-person working remarks ("I found", "my read") or to stop it claiming more than the sources show; keep it in plain third person and log the change in the notes file.
- `art` is the picture under the opening. See Pictures below; you may replace it.
- Keep every source that the article still cites. A source cited only by material you moved to the notes file comes out of the front matter and goes, with its full entry, into the notes file. Keep the numbering of the remaining sources as it is; gaps in the numbers are fine.

Sections:

- `## Hook` comes first. It is the opening: one to three short paragraphs that pose the question and say why a newcomer should care. Its first sentence is used alone as the teaser on the index card, so make it a full, intriguing sentence, never "No." or "Yes.". The hook may hint at the answer but must not deliver the whole verdict before the background exists.
- Don't write a `## Verdict` section. The ratings box under the title is built from the front matter on its own.
- Then the body: usually 5 to 10 `##` sections, in teaching order. Headings in plain language that say what the section covers ("What happens when the path is recorded", not "Evidence"). Use `###` only where a section is long enough to need it.
- If the case for and the case against really read best side by side, you may use an adjacent `## Evidence for` and `## Evidence against` pair; they render as two panels. Otherwise argue it in prose sections.
- The last body section is the conclusion: what the evidence establishes, what it doesn't, what is still open, and how strong the simulation connection really is. It follows from the article. It's not a repeat of the hook.
- `## Sources` comes last. One short paragraph at most, and only about limits the reader should know about (for example that most papers were read in part). The numbered source list is added by the build script.

`tools/check.py` rejects an article that doesn't start with Hook and end with Sources, repeats a heading, or contains Verdict, In plain words, Existing media, Rabbit holes, Content kit or Sources and gaps.

## What stays and what moves

Weave these into the article where they teach best: the theory, the plain-words explanation, the evidence on both sides, existing studies, misconceptions ("what people get wrong" is often the best teaching material), the people and history, and how the idea could be tested or proved wrong.

Move these to the notes file, intact: the content kit (slides, scripts, posts), existing media, rabbit holes, picture or illustration suggestions, notes on which sources wouldn't open or were read only in part, and remarks to the author or editor. Don't delete any of it.

## Teaching rules

Write for the person who knows nothing about the subject, not for the person who wrote the research. The article should feel like a good science writer walking a curious friend through it: guided every step, never dropped into the middle, never bored.

- Describe the situation first, then name it. Defining a term is not the same as the reader understanding it: show the physical situation, the argument or the practice, and only then give its name.
- For each experiment, study or practice, the reader should be able to answer, before moving on: what did they build or do, what did they expect, what actually happened, what changed between setups and why, what it establishes and what stays unexplained. For arguments: what is claimed, on what grounds, and what follows. If a section leaves one of these open, the section isn't done.
- If a reader would need a later section to make sense of an earlier one, the order is wrong.
- Prefer familiar, concrete language to compressed shorthand. Write full, natural sentences a person would say out loud when explaining something to a friend. No clipped or telegraphic phrasing that makes the reader fill in the missing words: "Electrons work, and so do photons" should be "The experiment can be done with electrons, with photons, and even with whole molecules." Also no inverted or would-be clever phrasing: "Stripes like these are what waves make" should be "Waves produce stripes like these"; "The pond is a guide with one catch" should be "The pond comparison helps, but it has one limit." Plain subject, verb, object. Tell the reader what to picture. Explain cause and effect, not only results.
- A question can open curiosity now and then; don't overuse it.
- Say what actually happened first, in concrete steps (what the scientists built, what they did, what they saw). Bring in an analogy only after that, to reinforce it, and say where the analogy stops working. An analogy never replaces the real explanation.
- Simple to complex. Each section builds on what the reader already has, and supplies any missing step before it's needed.
- Say why each result matters and what it does and doesn't let you conclude. Don't just report that an experiment happened.
- Let transitions come from the subject itself: end a section on the question the next one answers, or open the next one with the thing that follows. Never use scaffolding such as "The next section explains why", "As discussed earlier", "This brings us to", "Now let's turn to", "In this section", "The following section examines", "I'll explain this later", "This article uses...", "The important point here is...". Don't keep telling the reader what the article is about; just explain it. No summary paragraph at the end of every section.
- Don't repeat yourself or re-explain a concept; a brief reminder is fine when it helps.
- Keep the simulation question as the thread, but don't let it outrun the evidence.

## Reasoning about the simulation link

Treat the simulation connection as a skeptical but fair reviewer would. Reassess the original's reasoning; don't just reword it.

- Keep apart what the evidence shows about the world, what a popular version of the idea claims, and what a hypothetical simulator might do. Physics can test the first two. It says nothing direct about how a simulator would be built. Example: experiments show a conscious observer isn't needed for a quantum effect, which defeats the popular "it reacts when a person looks" story. They don't rule out a simulator that uses some other trigger, such as a physical record. Don't treat the defeat of the popular version as the defeat of every version.
- Equally, don't rescue the idea with unlimited untestable variations. A possibility is not evidence. Explain the difference between a hypothesis that is possible and one that has evidence for it.
- Ask the concrete questions a version of the idea must answer (what exactly would be saved, what counts as a trigger, what result would differ from ordinary physics) and say plainly which are unknown. Don't invent answers.
- A hypothesis flexible enough to fit any rule makes no prediction, so these experiments can't support it. Unless a version predicts something different from standard science, the comparison is an analogy, not an explanation. Say so.
- Give the strongest fair case for the link and the strongest objections. Don't build a weak opposing argument for the look of balance.

## Keep it short and easy

The reader should never have to reread a paragraph to get its basic point.

- One main idea per paragraph. Most paragraphs 2 to 4 sentences.
- Break up any paragraph that introduces several experiments, findings or terms. One experiment, one paragraph.
- Prefer short sentences. Move qualifications out of the middle of an explanation to the end of the paragraph or its own sentence.
- Keep a technical detail (a measurement, a molecule name, a mass) only if it helps the reader understand. Detail that only shows the research was done goes to the notes file or the table.
- Cut sentences that restate the previous one.
- Same depth, less effort. Don't strip out substance to get there.

## Pictures

- When an explanation goes in steps (an experiment, a setup and its variations, an argument's chain, a process over time), give each step its own simple diagram, drawn as a matching series: same layout, same colours, same labels, changing only what the step changes. A reader should be able to follow the story from the pictures alone. Skip this for subjects that aren't visual.
- Never show a picture, chart or table before the reader has what they need to read it. For each one ask: has the reader met the subject, will they know what it shows, can they read it without jumping ahead, does it help explain something? If not, move it, redraw it or remove it.
- The picture under the opening (`art` in front matter) must make sense to someone who has read only the hook. If the current one shows an advanced result, move it into the section that explains it and draw a simpler opening picture of the basic idea (new SVG next to the page in `docs/`, named `ID-hero.svg`, following `tools/ANIMATION.md`). Add the new file to your report.
- Animate a body picture only where motion teaches a process or a sequence (dots arriving, waves overlapping, a part moved in or out). Leave layouts and other stills still.
- With animation off, the picture must show the complete final state. Put all animation CSS inside `@media (prefers-reduced-motion: no-preference)`.
- Body pictures share one HTML page, so start every class, id and keyframe name with a prefix unique to the file (`bu-`, `wv-`).
- Loop gently: play over 6 to 12 seconds, hold the result about 3 seconds, restart. Waves may run continuously. Nothing fast or flashing.
- CSS or SMIL inside the SVG only. No JavaScript.
- A picture inside the body goes on its own line: `![alt text](file.svg "Caption.")`. Put a sentence just before it that tells the reader what they are about to see.
- Captions are for readers: what the picture shows and why it matters. No production remarks ("drawn by me", "not plotted from data"). If a drawing is a diagram rather than real data, say it plainly, e.g. "A simplified diagram, not measured data."

## Tables

- Order studies and experiments by year, oldest first. Same year: a sensible secondary order (for example by the order the article discusses them). Apply the same to timelines and histories unless another order clearly reads better.
- Column headings a general reader understands ("What they found", not "Result (σ)"). Results in a short plain phrase. Leave out measurements the reader doesn't need.
- Say which entries are original experiments and which are replications. Never imply an independent replication that didn't happen.
- Keep each citation on its own row.
- A table is a reference for after the reading, so the article must make sense without it.

## Accuracy rules

- Don't invent research, experiments, quotes, numbers or sources.
- Don't change what a finding means to make the story better, and don't make a claim stronger than its source.
- Keep the line between established findings, competing interpretations, open questions and speculation. Say which one each claim is.
- Correlation is not causation; philosophy is not physics. Keep them apart.
- Keep the uncertainty, the qualifications and the counterarguments. Rearrange them, but don't drop them.
- Every claim keeps its citation `[n]`. When you merge or reword sentences, carry the citations with them.
- Quotes in `>` blocks must stay word for word, with their citation. `check.py` checks them against the source.
- A source marked `read: abstract` supports only what its abstract says. Don't use it for details of its argument.
- If the original simplifies something in a way that would mislead a beginner, correct it (within what the sources support) and record the change in the notes file.
- If a claim in the original looks wrong, unclear, unsupported or contradicts another part, don't quietly fix it. Keep it as written or soften it to what the citation shows, and list it under flags in the notes file.
- Don't add new research by default. If a gap makes the article misleading and you can close it, open the source with `python -I tools/fetch.py ID URL`, cite it only if it logs status 200, mark its `read:` truthfully, and list it as new in the notes file.
- Keep judgment visibly separate from fact, but without process language. Write "The link is weak, for two reasons: ..." with the reasons, not "my read is" or "my reading of this is".
- No working remarks in the article. Anything about how the article was put together ("I flag this in the notes", "that's my gloss", "a result I haven't traced", "I only read the abstract", "I haven't found a recent poll", "the details are on another page") goes in the notes file only. If a claim is too shaky to state plainly, soften the claim itself or leave it out and record that under flags.
- Link other pages inside a sentence that is about the subject ("Campbell's proposed [test](phy-12-tests.md) ..."), not with a pointer sentence.

## Voice

One author across the whole publication: clear, calm, confident, plain English, like a good popular-science book. Address the reader as "you" where it helps; keep "I" rare.

- US spelling (color, behavior, skepticism, analyze), except inside quotations and titles, which keep their original spelling.

- Prose over bullet lists when explaining ideas and arguments. Tables are fine for data that is a table.
- Vary sentence and paragraph length. Use contractions.
- At most one em dash per section.
- No "Bold term: explanation" lists. No rhetorical questions as filler, no drama, no hype.
- Never use: delve, dive into, navigate (figurative), underscore, bolster, foster, harness, leverage, unpack, shed light on, pave the way, pivotal, groundbreaking, cutting-edge, transformative, game-changing, innovative, robust, comprehensive, seamless, intricate, nuanced, vibrant, multifaceted, holistic, testament, landscape (figurative), realm, "it's important to note", "it's worth noting", "when it comes to", "at its core", "let's break it down", "not just X, it's Y".
- No pronouns for a real person whose pronouns you haven't seen stated; use the name.

## Shared terms

Use these meanings everywhere so the articles agree. Explain each one briefly when your article uses it, and link to its home page for more.

- Simulation hypothesis: the idea that our world, including us, is a computer simulation run by someone else.
- Simulation argument: Nick Bostrom's 2003 argument that at least one of three things is true: almost no civilisations like ours reach a "posthuman" stage; almost none that do run many simulations of their ancestors; or we are almost certainly living in a simulation. It does not claim we are simulated. Home: `phl-1-bostrom-multiverse.md`.
- Observer and measurement (quantum physics): any physical interaction that leaves a record of a quantum system's state, such as a detector, a stray photon or an air molecule. It doesn't mean a conscious person. Home: `phy-1-double-slit.md`.
- The phenomenon rating says how well the thing itself is supported (Established, Contested, Anecdotal, Speculation). The link rating says how much it tells us about the simulation hypothesis (None, Weak, Moderate, Strong). The two are separate: a solid finding can have no link at all.

When your article relies on an idea that has its own page, give the reader a two- or three-sentence version in your own article and link to the page for the full story. Don't reproduce the other page's long explanation.

## The notes file

`editorial/ID-notes.md`, in this shape:

```
# ID notes: TITLE

## Editorial change summary
Original problems, the new progression, sections reorganised or rewritten, explanations added, material moved. Short.

## Research and accuracy flags
One bullet per issue: the claim, why it is doubtful, what would settle it.

## Dropped or changed claims
From the accuracy ledger: anything cited that you dropped, softened or changed, with the reason. Call out separately any conclusion that changed materially, especially about the simulation hypothesis. Write "None" if none.

## Cold-reader assessment
A few lines from the reader test: which sections might still confuse a beginner, and why.

## Moved from the article
### Content kit
### Existing media
### Rabbit holes
### Source access notes
### Other
(paste the moved material intact under the right heading; leave out headings with nothing under them)

## Sources moved here
Full front-matter entries of sources no longer cited by the article, or "None".
```

## Finish

1. `python tools/build.py drafts/NAME.md`
2. `python tools/check.py drafts/NAME.md` until it prints `clean`. It can report "source did not open" at random for a quote; rerun up to 3 times before treating it as real.
3. Open `drafts/NAME.html` in headless Chrome or Edge (`C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe`) at desktop width with `--virtual-time-budget=6000`. Anchors don't scroll in headless mode; to see a lower section, save a trimmed copy of the html in your scratch folder. Check every picture where it sits, and fix anything that looks broken. Scratch files go in your scratch folder.

## Report back

Under 250 words, no article text: the question the article now answers, the new section headings in order, how many flags and the most serious one, how many claims dropped or changed, check output, and anything you're unsure of.
