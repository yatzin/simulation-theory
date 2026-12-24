# hya-1 notes: Is a living thing run by something like a language model?

## Editorial change summary
The original sorted four studies into the fixed template, assumed the reader knew "hypothesis A", genomes and language models, repeated the same results in five sections and gave the flatworm numbers before the experiment. The new order: what a language model and prompt are and the two versions of the claim; DNA models; the cell as reader; the genome-size argument; the mouse study; the flatworm study in three steps; whether any of it needs an outside model; conclusion with two tables.

Added: plain explanations of genome, system prompt, the genome-size arithmetic, epigenetics and methylation, the flatworm method and savings, the older planarian history (from source 14), the no-shock-control gap and the Dias quote on sensitivity (source 10). New pictures: hya-1-hero, -predict, -transplant, -size, -mice, -worm-train, -worm-regrow, -worm-refresh. Animated: predict, transplant, mice, worm-regrow (hero uses the page's fade). The old hya-1.svg is no longer used by the draft.

## Research and accuracy flags
- **Flatworm times were mislabelled (corrected).** The original called 10.15/10.33 and 7.17/8.30 "average" times. Figure 3B and Table 2 of source 14 give these as medians. The means are 12.93/12.60 (regrown, plain test; trained worms slightly slower on the mean) and 8.53/9.55 (after refresher). The draft says "middle (median)". The paper's prose says trained fragments had "slightly shorter" latency, which holds for medians only.
- Source 14 disagrees with itself on group sizes for the plain regrown test: Figure 3 legend says familiarized n=164, unfamiliarized n=171; Table 2 says 171 of 201 familiarized and 164 of 199 unfamiliarized. The draft gives no group sizes. Checking the published version would settle it.
- The original said the paper leaves "a brain-based explanation" open. The alternatives the authors name involve the peripheral nervous system. Draft follows the paper.
- Zador's "at least six orders of magnitude" doesn't match the paper's own figures: 3.7e15 bits against 1 GB (8e9 bits) is about 4.6e5, and against 3e9 letters at 2 bits (6e9) about 6e5. The draft states the quote and the arithmetic. The conclusion is unaffected.
- The one-tailed p = 0.027 is the only support for the savings result on medians. The draft says the one-sided test makes the bar easier to clear; a two-sided value isn't reported.
- The mouse IVF offspring were tested for brain anatomy only, not behaviour (source 10, quarantine rules). The original implied IVF supported the behavioural transmission. Source 9's abstract says IVF, F2 and cross-fostering "revealed" inheritance via gametes. Reading the full paper would settle what each control tested.
- "Partial repeat" for Liff and others (source 13) rests on an abstract.
- Source 2's cited search record returns both the 2024 preprint and the Science version; the front-matter title says "preprint record". The draft uses "functional" from the Science abstract.
- Source 10 was marked read: part; the page text was read through in this edit. Marking left unchanged.
- The link rating reason reads awkwardly ("predicts anything a hidden model would and evolution wouldn't"). Suggest: "none of them shows anything a hidden model predicts that evolution and cells don't". Left unchanged. Title and ratings otherwise look right.
- "Tail fragments keep the rest of the nervous system" is background knowledge; the draft says only that the worm has nerves running through its body, next to the authors' remark about the peripheral nervous system. A planarian anatomy reference would settle it.
- Plain-language background with no source in the list: DNA letters, how cells read DNA into proteins, what neural networks and system prompts are.
- The "nearest neighbours" wiring rule is an illustration, not a known genetic rule.

## Dropped or changed claims
- "Partly in shape, and not at all in mechanism" (old Hook verdict): dropped from the opening; the same judgment is in the last two sections.
- "Average" flatworm times changed to median (see flags).
- "A brain-based explanation is still open" changed to the peripheral-nervous-system alternative.
- "Roughly a million times more" softened to "roughly half a million times", with Zador's own wording quoted.
- 7 billion parameters and 131 kb context: left out of the article as detail a newcomer doesn't need (sources 1, 2 still cited).
- Flatworm group sizes 164/171 and 106/104: left out (inconsistency above). Mouse F1/F2 labels replaced by children and grandchildren.
- Scorecard wording "each piece fails at the same place": restated plainly.
- "I found no independent repeat" and search remarks: moved here. The article says only that none of the later studies cited repeats the test.
- "Olfr151 receptor pathway was larger" restated as more wiring that detects the chemical.
- Shimojo's 96.8%, 22.0% and 99 responses, and Koulakov's quote on pre-training performance: paraphrased or left out.
- Kevin Mitchell's quotes, Bestor's "just not as dynamic as people think" and Hughes's "Hell if I know": left out of the article (kept below, source 10).
- "As of late 2026 the newest items found are the eLife mouse paper and the Biomolecules flatworm paper": moved here.
- Conclusions about the simulation hypothesis: no material change. Link stays Weak; the draft adds that an infinitely flexible outside model can't be tested.

## Cold-reader assessment
The genome-size arithmetic is the densest passage (billions, trillions, bits). The mouse section carries the most names and caveats. "Median" is glossed as the middle value, which some readers may still want spelled out. The animated pictures start mostly empty for a second or two on each loop.

## Moved from the article
### Content kit
### 60-second script

Your DNA is about 1 GB. Your brain has about 100 trillion connections. [7] Spelling out every connection would take roughly a million times more space than the genome has. [7]

So the genome can't be a blueprint. It has to be a short set of rules that your cells run. That's the "genomic bottleneck", and it's the best match anyone has found to "a short prompt that a big model expands". [7, 8]

Now the memory stories. Mice trained to fear one smell had pups, and the pups startled more at that smell. [9] A reporter at the time called the behaviour solid and the mechanism gauzy. [10] And flatworms that lost their heads kept a habit in a retraining test. [14] But the plain test wasn't significant. [14]

Is something outside the body running us? None of this needs it. The rules, the sperm and the worm's leftover body already explain what was measured. That's a story, not a result.

### Slide outline

1. Title over the size-gap picture
2. What a language model and a system prompt are
3. Evo: DNA read as text, 7B parameters [1, 2]
4. 16 viable designed phages [4]
5. The cook already in the kitchen: the 2010 synthetic genome [6]
6. 1 GB against 3.7 million billion bits [7]
7. Compressing a network through a bottleneck [8]
8. Mice, smell and sperm: Dias and Ressler [9, 10]
9. The objections: Bestor and Bird [10, 11]
10. Flatworms: the null test and the retraining test [14]
11. Two later flatworm papers [16, 17]
12. Rating: Contested, simulation link Weak

### Short quotes

Each is matched against its source by the page checker.

> "no more than about 1 GB of information" [7]

> "must instead specify a set of rules for wiring up the brain" [7]

> "can approach that of the fully-trained network" [8]

> "do not scale as well" [1]

> "limited contextual awareness" [5]

> "gauzy by comparison" [10]

> "could easily be a statistical fluke" [10]

> "controversial for over 150 years and remains so" [11]

> "this effect was not statistically significant" [14]

> "store memory outside their brains" [15]

### Visual ideas

- The size-gap picture at the top. Drawn for this project, so it's free to use.
- A table of the four pieces with one row each: what's established, what's contested, where the memory sits. Needs drawing; uses the Verdict.
- A two-column "prompt and cook" graphic: genome on the left, cell on the right, with the 2010 transplant as the arrow. Needs drawing; uses [6].
- A bar chart of the flatworm results: regular test (average 10.15 against 10.33 minutes) and savings test (7.17 against 8.30 minutes). Needs drawing; uses [14].
- Journal figures and photos belong to their publishers. Ask before reusing.

Note: the script's "a million times more" and the bar chart's "average" labels are wrong; see flags.

### Existing media
The articles below are the ones I opened. I haven't watched or listened to any video or podcast on these topics, and I haven't searched for them, so I name none.

Virginia Hughes's 2013 National Geographic piece is the clearest account of the mouse study and the objections to it. [10] It reads as an honest "I can't tell yet", and it gives the sceptic the last technical word. The Tufts press release is the origin of "memory stored outside the brain", and it states the paper's interpretation more firmly than the paper does. [14, 15] The Arc Institute post is a lab's own explainer for Evo and is promotional by design. [1]

Overdone, in my view: "scientists can now read the code of life like text" and "trauma passes down in your genes." What I couldn't find is any piece that sets all four stories side by side and asks the same question of each: where would the memory sit?

### Rabbit holes
- If Zador is right, the "weights" an animal inherits are a rule set, not a list. That raises a question I couldn't answer: is development itself the model, and could a smaller rule set than the real one produce the same animal? [7, 8]
- Evo 2 learned exon and intron boundaries by itself, so the model has found structure the cell uses. [3] Whether it found any structure that biologists hadn't named I couldn't tell from the abstract.
- The 2026 flatworm paper's dopamine result suggests a chemical pathway for memory in fragments. [16] Whether that pathway is in nerve cells, other cells, or both isn't something the abstract says.
- Compare with [HYA-5](../docs/hya-5-no-controller.md), where hypothesis A fails because a flock needs no controller, and see [HYA-11](../docs/hya-11-made-up-explanations.md) in the same set.
- Hypothesis B (thinking in words) is a separate idea: see [HYB-1](../docs/hyb-1-inner-voice.md) and [HYB-6](../docs/hyb-6-language-thought.md).
- See [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md) for the full list of its claims.

### Source access notes
What I couldn't open or settle:

- I couldn't open Zador's paper at its Cold Spring Harbor record (the connection failed) or on the Nature Communications site (the page was blocked). I read the full text through Europe PMC's feed, in part, and didn't read the whole paper.
- The bioRxiv page for the bottleneck preprint returned a rate-limit error. I used the abstracts of the preprint and the 2024 PNAS paper from Europe PMC's search tool, so I haven't read the methods or results.
- Dias and Ressler's full text didn't open (Europe PMC returned a server error), so sample sizes, effect sizes and the methylation figures come from the abstract and from Hughes's article. I haven't read the paper's own tables.
- Hughes's article is from 2013, the week the paper came out. I found no later commentary by the same experts.
- The Evo papers, the Evo 2 paper and the phage paper were read as abstract records in Europe PMC, and the Evo 2 and phage records are preprints. I haven't read their methods, and I don't know how many designed phages were tested to get the 16 viable ones.
- The 2026 mouse, 2026 flatworm and 2022 flatworm items were read as abstracts. I haven't read their methods, sample sizes or controls. The 2022 item is a preprint, and I don't know whether it was published.
- The Genome Biology benchmark was read as an abstract. It names Evo 2 among models that did worse than the largest multi-species models at one task, which isn't a verdict on genomic models in general.
- Shomrat and Levin's paper was read as the accepted author manuscript, in part, and the final published version may differ.
- I searched for independent repeats of the mouse and flatworm studies in Europe PMC only. A gap there could be a gap in my search, not in the literature.
- The claim "tail fragments keep the rest of the nervous system" is background knowledge I haven't sourced, apart from the authors' own remark about the peripheral nervous system. [14]
- I found nothing that tests the strong form of hypothesis A (a model outside the animal) on any of these four pieces. I opened no film, book or video.

### Other
#### Verdict section
Hypothesis A says organisms are run by something like a language model. I scored each of the four pieces on two questions: does the biology hold up, and does it need a model behind the organism?

DNA as text (HYA-1). The modelling is Established: Evo reads and writes genomes, and 16 of its designed phage genomes were viable in the lab. [1, 4] The "reader" is still the cell, and the Arc post says generated sequences still need experimental validation. [1]

The cell is where a genome runs: a 2010 team's synthetic genome worked only after transplant into an existing cell. [6]

The genome-size limit (HYA-2). Established, and the strongest fit. The compressed rules are run by the animal's own development. [7, 8]

Inherited odour fear (HYA-3). Contested. The first behaviour results were called solid and the mechanism thin, and a 2026 paper by other authors found a partial echo. [10, 13]

Flatworm memory after decapitation (HYA-4). Contested. The headline test was not significant, one retraining test passed, and two later papers by other groups report related results. [14, 16, 17]

Over the four, the weak form of A (compressed inherited priors plus stored experience) survives as an analogy. The strong form (a model outside the organism) gets nothing from any of them. My read: the useful result is the scorecard, since each piece fails at the same place. Every "memory" or "instruction" turns out to sit in the body or the lineage.

As of late 2026 the newest items I found are two 2026 papers: the eLife mouse paper and the Biomolecules flatworm paper. [13, 16] Both were read as abstracts only.

#### In plain words
Picture a one-page note handed to a cook who's already in the kitchen: "make it like Gran's, a bit less salt." The note is tiny because the cook already knows how to cook. Hypothesis A reads the genome as that note and a big model as the cook.

The picture breaks at the cook. In biology the cook is the cell, made of the same material and passed down with the note. A 2010 team built a bacterial genome from a computer file and it ran only after they transplanted it into an existing cell of a related species. [6] So the note never worked alone, and the cook is local. My reasoning: this fits "short prompt plus big process" fine, and it's the reason the analogy can't tell you the big process is outside the animal.

#### People and story
Anthony Zador is a neuroscientist who wrote the 2019 paper that named the "genomic bottleneck", and who then worked with Alexei Koulakov and others to test the idea on artificial networks. [7, 8] Zador's own framing is a lesson for AI, and nothing in the paper proposes a model outside the animal. [7]

Brian Dias, then a postdoctoral fellow in Kerry Ressler's lab at Emory University, first showed the odour-fear data at a neuroscience meeting, and Virginia Hughes wrote it up before the paper came out. [10] Some geneticists reacted with disbelief. Kevin Mitchell wrote "My instinct is deep skepticism" and "If true, would be revolutionary." [10] Ressler said the sperm methylation was "a very precise signal". [10] Bestor said the idea of epigenetic inheritance was "just not as dynamic as people think". [10] Hughes ended the piece with a rare admission: asked what to take away, the answer was "Hell if I know". [10]

Tal Shomrat and Michael Levin built an automated training rig because earlier planarian work used small groups and manual scoring. [14] The authors note that such results "have been received with skepticism" before. [14] A 2016 paper co-written by Levin argues that planarian regeneration blurs the line between inheritance and development. [18]

#### What would prove it wrong (author suggestions)
### Already tried

- Check whether the mouse effect is social: in vitro fertilization and cross-fostering controls were run. [9]
- Look for the mechanism in sperm DNA methylation. Hughes reports a methylation difference near Olfr151, and an expert disputed its meaning. [10]
- Repeat the odour work in other hands: a 2026 paper found more odour neurons in offspring and subtle behaviour changes. [13]
- Test whether tail halves keep a learned response before a head regrows: a 2022 preprint and a 2026 paper report that they do. [16, 17]
- Compress artificial networks through a bottleneck and see whether pre-training survives. [8]

### Not yet run

- Which part of a trained flatworm fragment carries the trace? Remove nerve tissue from the fragment, or block signalling, before testing. My suggestion; [14] lists the possible routes.
- Same-design repeat of Shomrat and Levin's regrown-worm test by a lab with no tie to Levin's group, preregistered. My suggestion.
- Test the odour effect at the F2 and F3 generations with a full list of controls and a pre-set analysis, in a mouse strain used for the original, plus a second strain. My suggestion. Bird's review lists the standard worries. [11]
- A prediction that separates "compressed rules run locally" from "prompt read by an outside model": the first predicts the inherited code and the animal's cells together are enough, so the compressed code must be readable by a cell alone. Transplant tests like the 2010 one are already the nearest thing. [6] My reasoning, not a published test.
- Whether a DNA model can predict an animal's innate behaviour from its genome. I found no such study.

## Sources moved here
None

## QC pass
- "travels inside sperm" was stated as settled for a result rated Contested; both places now attribute it to the study [9].
- Checked flatworm times and group descriptions, the bottleneck "complex but not simple" point and the reprogramming point against sources 14, 8 and 12. No change.

## Final pass

- 14 US spelling fixes. No consistency changes.
