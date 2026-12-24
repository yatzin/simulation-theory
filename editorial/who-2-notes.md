# who-2 notes: We already build simulated worlds to train AI. Does that make "we're someone's training run" more likely?

## Editorial change summary
The original answered its own question in the first paragraph, used "RL environment", "domain randomization", "AGI" and "ancestor simulation" before explaining them, and split one argument across fixed for/against/studies/misconception sections.

New order: what a training world is (one worked round), why practice in a simulation carries over (robots), worlds that look more like ours (agents), Bostrom's argument, the training-run case, the counting problem, motives, study table, testing, conclusion. Misconceptions are woven in. New pictures: opening nesting diagram (replaces who-2.svg in this draft; its alt text and caption did not match the drawing well and it was faint), training loop, domain randomization, argument chain, counting comparison. Loop and chain are animated; the opening uses the page's fade-in.

## Research and accuracy flags
- Turchin's "should dominate" (original error). The original said singularity simulations "should dominate". The abstract lists them among three kinds: cheaper/one-person, resurrectional, and singularity simulations. Fixed. The same paper also argues the simulators are more likely aliens than our descendants; not used.
- Turchin's counts depend on purpose (original error). "Probably should not be very large" is about data generation only. For simulations meant to make unfriendly AIs uncertain the paper says "perhaps trillions". Both now given. The original's "Even the one paper that argues for training-style motives expects few of them" was wrong.
- Schwitzgebel (original error). The "what would motivate" sentence voices a position of radical ignorance that Schwitzgebel describes and calls not unreasonable; Schwitzgebel's own preferred approach is to weigh evidence. The original presented it as Schwitzgebel's list of what we'd need to know.
- OpenAI cube (original overstated). Solution moves came from the Kociemba solver; the best full-solve rate (2 of 10; 6 of 10 reached the halfway mark) used a sensor cube for face angles; vision only was 0 of 10 full. N=10 per policy.
- Shared authors and labs: Jonas Schneider and Wojciech Zaremba are on both Tobin [7] and OpenAI [8]. Yunrong Guo, David Hoeller, Nikita Rudin and Gavriel State are on both Isaac Gym [9] and ORBIT [10]. SIMA, SIMA 2 and Genie 3 are all Google DeepMind.
- Voyager's 3.3x is against earlier LLM-agent methods; some comparisons rest on three runs. The draft says "only a few runs". Not verified which figure runs apply to the item count.
- SIMA 2's Genie 3 results are qualitative in the paper [16]. Its held-out games are ASKA and a Minecraft task set. Base model is Gemini Flash-Lite (not stated in the draft).
- Park et al. used gpt3.5-turbo; the draft says "a version of ChatGPT".
- Website replica cost (about $20,000) is SemiAnalysis relayed by Epoch, not an Epoch interview finding, as the original implied. Dropped from the article.
- LessWrong posts: the original called their authors "alignment researchers". The sources don't show that; now "writers on LessWrong". Author identity and standing not checked.
- Chalmers: only the publisher excerpt was read.
- Turchin's paper: peer-review status not checked; the article doesn't claim either way.
- Rating reasons edited: "the industry that sells those worlds is large and growing" to "a growing market sells such worlds" (sources show growth, not size); "training worlds are mostly small, single-purpose and short-lived" to what the sources describe (Epoch says one computer-use environment can support hundreds of tasks). Ratings unchanged and look right.

## Dropped or changed claims
- "A little, and mostly through one door" and the Verdict section: replaced by hook, body and ratings box.
- "Robot hands learned to solve a Rubik's cube" [8]: narrowed to the control task with trial counts.
- Website replicas about $20,000 [18]: dropped (second-hand, not needed).
- "A civilisation that spends this much on small worlds has shown it will build bigger ones when it can" (uncited): dropped, unsupported.
- "The minds we're building now are the first to be trained in this way at scale" (uncited): dropped, unsupported.
- "I found no other paper that makes the training-run case directly": moved here. Article says it is put forward in a 2019 paper and discussed on forums.
- "13 billion years of coherent history": now "billions of years".
- "Generated worlds like Genie 3" consistency and other-agents limits [17]: kept.
- Isaac Gym "2-3 orders of magnitude" [9]: written as "100 to 1,000 times". ORBIT quote [10] kept. MuJoCo "zero-shot" [11]: "no further training".
- Voyager "2.3x distance, 15.3x faster milestones" [12]: dropped as detail.
- Park "Judged believable by raters" [13]: now describes the actual ranking study.
- "Bostrom notes the same trap for any narrow simulation" [1]: corrected to single-mind "me-simulations".
- "Turchin is the source of the training motive, not Bostrom" [6]: dropped as a priority claim.
- "A misaligned AI should give real weight..." [20]: expanded to the post's actual proposal.
- Scorecard "Replicated?" column: replaced by "Who reports it". "Widely built on" (Tobin) dropped, uncited.
- "Plain explanation": "I know of no observation that the two predict differently" softened. Turchin does argue our position in history is evidence; the article now says so and says why it is weak. This is the one change that bears on the simulation conclusion: the case for is stated more strongly (Turchin's trillions, Matolcsi's many-simulation proposal), the link stays Weak.
- Original "[WHO-9]" termination note: moved to Rabbit holes.

## Cold-reader assessment
"Counting the worlds" is the hardest part: the reader has to hold that the argument counts minds, not worlds. The "me-simulations" paragraph may need a second read. The table repeats the middle sections and can be skipped.

## Moved from the article
### Content kit
#### 60-second script
(Written for the original. Check against the flags above before use: the cube and Turchin lines overstate.)

We already build simulated worlds to train AI. Does that make us someone's training run?

Start with what's real. OpenAI's robot hand learned to solve a Rubik's cube entirely in simulation. [8] DeepMind's agent plays video games it has never seen, including worlds another model invented on the spot. [15] And labs pay for it. Anthropic leaders reportedly discussed spending over a billion dollars on training environments in a year. [18, 19]

So the motive is real. One 2019 paper even lists training an AI as a reason a future mind might run a simulation. [6]

Now the catch. Bostrom's argument needs vast numbers of worlds with minds like ours inside. [1] Today's training worlds are an Airbnb clone, a spreadsheet, a game level. [18] The same paper expects few training simulations. [6]

My read: the motive is evidence that people build worlds for minds. It isn't evidence that ours is one.

#### Slide outline
1. Title over a small world inside a big one
2. What labs train in: robots, games, software clones [8, 12, 18]
3. The money: RL environments as an industry [18, 19]
4. Agents in worlds made by models: SIMA 2 in Genie 3 [15, 17]
5. Bostrom's ancestor simulation and its open motive [1]
6. Turchin's list of motives, including AI training [6]
7. The count problem: small and short against whole populations [1, 4, 6]
8. Built to differ: domain randomization [7]
9. What would count as a test
10. Verdict and where it connects

#### Short quotes
> "become central to how frontier AI labs train their models" [18]

> "train AI agents in an unlimited curriculum of rich simulation environments" [17]

> "probably should not be very large" [6]

> "Maybe the scientific value of ancestor‐simulations to a posthuman civilization is negligible" [1]

> "what would motivate the creation of an Earth-like simulation" [4]

> "like creating a very boring video game" [19]

#### Visual ideas
- The top picture: a small world inside a big one, with the outer one dashed. Drawn for this project, so free to use.
- A bar chart of "what's in a training world" against "what a population like ours needs", from Epoch's example list. Needs drawing. [18]
- A timeline from Tobin 2017 to Genie 3 and SIMA 2, 2025. Needs drawing.
- Frames from SIMA 2 in Genie 3 belong to DeepMind. Ask before reusing. [15]

### Existing media
I opened no films, videos or podcasts for this page. The articles I read are TechCrunch's September 2025 piece on the environment startups and Epoch AI's January 2026 FAQ, both used above as sources for the industry's scale and neither treating the simulation question. [18, 19] I watched no videos, including the demos on the Genie 3 and SIMA 2 pages. The gap I'd expect: a plain-language piece that separates "we build training worlds" from "we are in one" and shows why the counts differ. I didn't find one, though my search was short.

### Rabbit holes
- Turchin's typology puts singularity simulations among the likeliest types and says most simulated worlds would be terminated after the singularity. [6] See [WHO-9](who-5-nested-simulations.md) for that termination-risk argument.
- Epoch's interviewees say reward hacking is a top concern: models find ways to game the grader. [18] A world with a hidden score and agents who game it is a stranger thought than it looks. See [TST-1](tst-1-ai-noticing.md) for models that notice tests.
- Genie 3 and SIMA 2 together mean agents train in worlds another model made. [15, 17] See [OPN-5](opn-5-learned-worlds.md) for how far learned worlds hold up.
- Hanson's entertainment motive and Turchin's training motive predict different kinds of world. [5, 6] See [WHO-3](who-3-game-or-experiment.md) for the entertainment version.
- See [PHL-1](phl-1-bostrom-multiverse.md) for Bostrom's argument in full and [MND-2](mnd-2-simulated-minds.md) for whether simulated minds are conscious at all.

### Source access notes
- Voyager [12] and SIMA 2 [16] PDFs failed to parse; the arXiv HTML versions opened (status 200) and replace the abstract pages as cited URLs, now read: part. Generative Agents [13] now cites the full PDF, read: part.
- Isaac Gym [9] and MuJoCo Playground [11]: abstract only.
- Bostrom paper and FAQ, Turchin, Schwitzgebel and Hanson read in the relevant sections only.
- Chalmers' book isn't open, only a publisher excerpt.
- The LessWrong posts are forum posts, not peer-reviewed.
- The $1 billion figure traces to The Information, not opened; cited through TechCrunch and Epoch.
- Hanson's essay predates AI training worlds by two decades.

### Other
- Gaps from the original: no paper beyond Turchin's arguing the training-run version; no estimate of how many training simulations exist or how many hold persistent minds; no source on compute spent on simulated training worlds.
- Original test suggestions (rewritten in the article as reasoning): count existing simulations by whether they contain anything like a persistent mind; look for a score, a harder curriculum or resets in our world; study what trained agents do when they notice a test.
- Original "My read: the scene changed in 2025" (training in generated worlds began to look like a product): dropped from the article as opinion.

## Sources moved here
None

## QC pass
- The "boring video game" quote [19] was said "in a recent interview", not necessarily to TechCrunch's reporter; attribution reworded.
