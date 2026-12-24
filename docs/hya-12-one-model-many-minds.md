---
id: hya-12
title: Could many minds be one model in different roles?
covers: [hya-12, hya-14, hya-15, hya-16]
updated: 2026-12-23
phenomenon: {rating: Contested, reason: "Models really do play many characters, and different networks really do end up with similar internal maps. Whether that says anything about how human minds are built is still argued over."}
link: {rating: None, reason: "Each piece has an ordinary explanation. The one checkable prediction, that many minds would sound alike, got no support from a first comparison in which people varied more than the models did."}
art: {file: hya-12-hero.svg, alt: "A circle labeled one AI model on the left, with solid lines to three speech bubbles labeled tutor, pirate and detective. A dashed line leads to a group of people marked with a question mark.", caption: "One AI model can play many characters. The question is whether something like that could be going on with people."}
sources:
  1: {title: "Role-Play with Large Language Models", who: "Murray Shanahan, Kyle McDonell and Laria Reynolds", year: 2023, url: "https://arxiv.org/pdf/2305.16367", read: part}
  2: {title: "Dissociative identity disorder", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Dissociative_identity_disorder", read: part}
  3: {title: "The Platonic Representation Hypothesis", who: "Minyoung Huh, Brian Cheung, Tongzhou Wang and Phillip Isola, ICML 2024", year: 2024, url: "https://arxiv.org/pdf/2405.07987", read: part}
  4: {title: "What Are Large Language Models Mapping to in the Brain? A Case Against Over-Reliance on Brain Scores", who: "Ebrahim Feghhi, Nima Hadidi, Bryan Song, Idan Blank and Jonathan Kao", year: 2024, url: "https://arxiv.org/pdf/2406.01538", read: part}
  5: {title: "Could Multiple Personality Disorder Explain Life, the Universe and Everything?", who: "Bernardo Kastrup, Adam Crabtree and Edward Kelly, Scientific American blog", year: 2018, url: "https://www.scientificamerican.com/blog/observations/could-multiple-personality-disorder-explain-life-the-universe-and-everything/", read: full}
  6: {title: "Panpsychism", who: "Stanford Encyclopedia of Philosophy", year: 2022, url: "https://plato.stanford.edu/entries/panpsychism/", read: part}
  7: {title: "Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)", who: "Liwei Jiang and nine co-authors, NeurIPS 2025", year: 2025, url: "https://arxiv.org/abs/2510.22954", read: abstract}
  8: {title: "How Strong Is the Evidence for the Artificial Hivemind? Reevaluating Evidence for the Open-Ended Homogeneity of Language Models", who: "Rylan Schaeffer and four co-authors", year: 2026, url: "https://arxiv.org/pdf/2609.33936", read: part}
  9: {title: "The Multilingual Artificial Hivemind: Do All LLMs Think Alike in Every Language?", who: "Xaver Raphael Davey and three co-authors", year: 2026, url: "https://arxiv.org/pdf/2610.16755", read: part}
  10: {title: "Persona vectors: Monitoring and controlling character traits in language models", who: "Anthropic", year: 2025, url: "https://www.anthropic.com/research/persona-vectors", read: part}
---
## Hook

A single AI model can talk as a patient tutor in one window and a gruff pirate in the next, so could something like one hidden model be playing all of us?

It's a tempting picture. Your sense of being a separate person would be a role, with its own character and its own memories, and a handful of shared engines would be running every role at once.

Parts of that picture rest on real findings about AI, about the human brain and about philosophy. The trouble starts when you ask which of those findings reach as far as you.

## The idea being tested

A language model is a computer program trained on a huge amount of human writing to do one job: given some text, predict what comes next. [1] Chatbots are built on top of such models. The same model can carry on as very different characters, depending on the text it's given to start from. [1]

Now stretch that to living things. Suppose each creature is a role, which we'll call a persona, plus its own private memory, and suppose a few large shared models sit behind all of them. That is the shared-model idea. It's one way the [simulation hypothesis](phl-1-bostrom-multiverse.md), the idea that our world is a computer simulation run by someone else, could be filled in: whoever runs the world wouldn't need a separate engine for every mind. A related question is whether [living things run on something like a language model](hya-1-dna-instinct-memory.md) at all.

Four kinds of support get offered for it. One model really can be many characters. Different learning systems, maybe including brains, seem to arrive at similar inner maps of the world. Some philosophers hold that all minds are one mind. And if a few engines drive many minds, those minds ought to sound alike, which is something you can measure.

## How one model plays many characters

Turning a language model into a chatbot takes two steps. The builders put it in a loop where your messages and its replies take turns, and they start it off with a hidden script, called a dialogue prompt, that sets the scene and describes the character who will answer. [1] The model then carries on "in the same vein" as what it has been given. [1]

The researchers Murray Shanahan, Kyle McDonell and Laria Reynolds describe the result in two ways. The simple one is that the chatbot is role-playing a single character. The more careful one, which they credit to a writer known as Janus, sees it as "a superposition of simulacra within a multiverse of possible characters". [1] "Simulacra" means the characters the model could be playing. "Superposition" means it keeps many of them open at once, and narrows them down as the conversation goes on. [1]

Their example is the game of twenty questions. You ask a chatbot to think of an object without saying what it is, and you try to guess it with yes-or-no questions. A person would pick something and stick to it. The chatbot picks nothing: it answers each question in a way that fits its earlier answers, so every answer rules out some objects and leaves the rest in play. [1] The picture below runs through a made-up round.

![Four stages of a game of twenty questions. Eight possible objects are shown. After one answer four remain, after a second answer two remain. When asked to reveal the object, the model names one of the two, and asked again it can name the other.](hya-12-questions.svg "The model has not secretly chosen an object. It keeps every answer consistent, and the choice gets made only when you ask. The objects here are invented to show the idea.")

You can catch it out if the software lets you ask for the last reply again. Give up, ask what the object was, then ask for that reveal a second time, and it may name something different that still fits every earlier answer. [1]

The same goes for character. A starting script describes a role only briefly, and the conversation then fills it in or writes over it, so a user can coax the chatbot into a part its builders never intended. [1] Shanahan's team say it's less like an actor with a script than "a performer in improvisational theatre". [1]

### Character traits you can find inside the model

A model is a network of simple units, and as it works, the units are active to different degrees. In 2025 researchers at Anthropic looked in that activity for character traits, such as being "evil" or sycophantic (flattering people). [10]

They recorded the activity while a model was showing a trait and while it wasn't, and took the difference between the two. They call that difference a persona vector. Then they tested it by adding the pattern back into the model artificially, and the model's behavior shifted toward the trait. [10] So the link runs both ways: the pattern shows up with the behavior, and putting the pattern in produces the behavior.

![Three steps. First, activity inside the model is recorded while it flatters and while it does not. Second, the difference between the two is kept as the persona vector. Third, the vector is added back and the model starts to flatter.](hya-12-persona.svg "How a character trait is located: compare, subtract, then add it back and watch the behavior change. A simplified diagram, not measured data.")

The method was demonstrated on two small, freely available models, and the company says it can be used to watch whether a model's personality is changing during a conversation. [10] It's Anthropic's account of its own research. This page was drafted by a Claude model, so weigh the Anthropic research here with that in mind.

### What this does and doesn't show

One network can produce many characters, and at least some traits of those characters correspond to something measurable inside it. [1, 10] None of that shows that a character is a mind. Shanahan's team wrote about role-play to avoid exactly that slide, "without falling into the conceptual trap of applying those concepts to LLMs in the literal sense in which we apply them to humans". [1] (LLM is short for large language model.)

There is also a plain reason why the characters seem human. The models are trained on text that people wrote, so their characters resemble people's. [1] The resemblance runs from us to them, and it would be there whether or not anyone is playing us.

To get from chatbots to people, you'd need some sign that a human head can hold several characters too.

## Many identities in one human brain

Some people experience themselves as more than one. The psychiatric name is dissociative identity disorder, or DID, and it used to be called multiple personality disorder. A diagnosis requires at least two distinct personality states, often called "alters", and the diagnostic manual's figure is that 1.1% to 1.5% of people meet it at some point in life. [2] For the shared-model idea, DID looks like a biological version of the chatbot trick: one brain, several characters.

Supporters of the diagnosis point to brain measurements. In a case reported from Germany in 2015, a woman had some alters who said they were blind. While one of them was in control, the brain activity usually linked to sight was absent although her eyes were open, and it came back when a sighted alter took over. A 2014 brain-scan study also found clear differences between DID patients and actors pretending to have it. [5] Both are described here as summarized by writers who argue that DID matters for philosophy. [5]

Memory tells a less tidy story. People with DID often report that one alter can't remember what another did. The psychologist Richard McNally found that although patients reported this, objective tests showed their memory was intact. [2] That matters here, because the shared-model idea needs each persona to have a private memory.

The diagnosis itself "is controversial and remains disputed". [2] One camp sees DID as a natural response to severe childhood trauma. The other sees learned behavior, shaped by therapy, culture and media. [2]

The critics have history to point to. Diagnoses in North America spread quickly after the disorder entered the psychiatric manual, tied to the "satanic panic" (a wave of fears about ritual abuse) and to therapists using hypnosis, and reached about 50,000 by the 1990s. [2] Sybil, a popular account that shaped the diagnosis, was later found to be fraudulent. [2] The psychologist Nicholas Spanos and others suggested that some cases might come from role-playing. [2]

Defenders answer that people have no strong reason to invent and keep up separate identities, and point to reported histories of abuse. [2] Some researchers have since dropped single-cause explanations, and one group, Lynn and colleagues, suggests trauma may matter more than social pressure in clinical cases. [2]

Whichever side is right, the shared-model idea gets less than it hoped. If DID is largely role-play, it resembles a chatbot's characters more, but then it's weak evidence for separate minds in one head. If trauma causes it, the alters are something a chatbot's characters aren't, since those are summoned by a few lines of text. And either way, DID happens inside one brain with one body and one history. [2] It says nothing about two different people sharing anything.

So the next place to look is between systems that are separate to begin with.

## Do different learners draw the same map?

A neural network (the kind of system a language model is) turns everything it sees into long lists of numbers. You can think of those lists as positions on a map, where things the network treats as alike sit close together. Each network builds its own map.

You can't lay two maps on top of each other, because their coordinates have nothing to do with one another. But you can compare who lives next to whom. Pick an item, list its closest neighbors on the first map, list its closest neighbors on the second, and count how many names appear on both. Repeat for thousands of items and average. A score of 1 means the neighbors always match. [3]

![Two maps made by two different networks, showing the same six animals in different arrangements. The three nearest neighbors of the dog are circled on each map. Two of the three appear on both.](hya-12-neighbors.svg "Two maps can look different and still agree about which things are close. Here two of the dog's three nearest neighbors match. An invented example to show the method.")

In 2024 Minyoung Huh and colleagues compared 78 image-recognition models this way and found that the ones able to solve more tasks agreed more with each other. [3] Then they compared image models with language models, using pictures from Wikipedia and their captions, so that both sides were looking at the same things. The better a language model was at language, the closer its map came to the image models' maps. [3]

From results like these they propose that as networks grow, they're heading toward "a shared statistical model of reality". [3] The name they give it, the Platonic Representation Hypothesis, nods to Plato's picture of an ideal reality behind what we perceive.

The agreement is partial. In one of their main comparisons the score rises with model quality but, in the authors' words, only reaches 0.16, and they leave open whether that is strong agreement with some noise or a poor match with much left to explain. [3] They also list limits: an image and a sentence carry different information, not every kind of AI system is converging, and researchers disagree about how agreement should be measured. [3]

### Why matching maps don't mean one source

It's easy to read this as a sign of one engine behind everything. But think about two surveyors who have never met and who each map the same coastline. Their maps agree because there is one coastline.

![Two ways to explain why two maps look alike. In the first, both maps come from one hidden source. In the second, two separate learners each look at the same world.](hya-12-two-causes.svg "Alike maps can come from one shared source, or from separate learners studying the same world. Agreement alone doesn't tell you which.")

That is the reading the findings support most directly. The models in these studies are separate networks, and what they have in common is the world they learned about. Good learners of one world should agree more as they get better, and no hidden shared engine is needed for that. The authors say something similar about brains: networks and brains may look alike because they face similar tasks and similar data. [3]

Still, brains are where the shared-model idea would need the match to be.

## Do AI models and brains match?

The test works like this. People read sentences while a scanner records their brain activity. Researchers feed the same sentences to a language model, then try to predict the brain recordings from the model's internal numbers, training the prediction on some sentences and checking it on others. How well it does is called a brain score. [4]

Early results were strongly positive. In one influential study, a model called GPT2-XL accounted for 100% of the explainable signal in one of its datasets, meaning everything that wasn't noise. [4] It was read as a sign that brains and language models may work on the same principle. [4]

In 2024 Ebrahim Feghhi and colleagues reexamined the data behind it, mostly scans of people reading short passages. [4] They noticed how the sentences had been divided. The earlier work shuffled them, so a sentence being tested often sat right next to sentences used for training. Brain signals drift slowly, so neighboring sentences produce similar recordings, and a predictor can do well just by copying from next door. [4]

![Two ways of splitting a row of sentences from three passages. When sentences are shuffled, each test sentence has training sentences beside it and the prediction can be copied from them. When a whole passage is held back, there is nothing next door to copy from.](hya-12-shuffle.svg "Shuffling lets a predictor borrow answers from neighboring sentences. Holding back whole passages takes that shortcut away. A simplified diagram.")

To prove the point, they built a stand-in that knew nothing about language, only which sentences sat next to each other. With shuffled sentences it beat GPT2-XL, and it accounted for most of what the model had explained. [4]

So they held back whole passages instead and tried again, adding simple clues one at a time. Untrained models, which have learned nothing, had also scored surprisingly well in earlier work, and it turned out they did no better than two clues: how long a sentence is and where it falls in its passage. [4] For the trained model, those two clues plus a basic meaning for each word explained most of its score, with a small additional amount coming from word senses and sentence structure. [4]

The authors conclude that leaning too hard on brain scores "can lead to over-interpretations of similarity between LLMs and brains". [4] Their work centers on one scan dataset, so it's a warning about the method and leaves room for other studies to find more. [4] It also doesn't show that brains and models are unrelated. It shows that a high score can be earned by much duller means than a shared way of thinking.

## Could one consciousness split into many?

The third kind of support comes from philosophy, and it reaches much further than any AI result. In a 2018 post on a Scientific American blog, the philosopher Bernardo Kastrup, the psychotherapist Adam Crabtree and the University of Virginia professor Edward Kelly argue that only one consciousness exists. [5] This position is a form of idealism, the view that reality is mental at bottom.

People and animals, on their account, are alters of that one mind, split off from it the way DID splits a person. "We may all be alters," they write. The physical universe is how that one mind looks from outside, "just as a living brain and body are the extrinsic appearance of a person's inner life", and living organisms are how its splits look. [5] The magazine notes that the post reflects its authors' views. [5]

The nearest established label is cosmopsychism: the claim that the universe as a whole is conscious. It belongs to a family called panpsychism, which holds that mind is a basic and widespread feature of nature. Cosmopsychism doesn't require that the universe thinks or acts like a person, or that it is God. [6]

Its attraction is a puzzle it seems to avoid. If you say that particles each have a tiny bit of experience, you then have to explain how billions of tiny experiences add up to one person's mind. This is the combination problem, called "the hardest problem facing panpsychism", and its sharpest form asks how separate conscious subjects could ever fuse into one. [6] Starting from one big mind sidesteps the adding up, and most philosophers who have developed cosmopsychism are drawn to it for that reason. [6]

But then the explanation has to run the other way: how does one mind become many private ones? Kastrup's team answer with DID, and they argue that their approach also avoids the "hard problem" of how lifeless matter could produce experience at all. [5]

That answer borrows the disputed diagnosis. The authors call their account empirically grounded because it draws on DID, but the post proposes no observation that would come out differently if the world were simply physical. And the universal mind it describes need not look anything like a tidy AI model. The same encyclopedia entry that describes cosmopsychism notes that a conscious universe could be "a gigantic mess that doesn't add up to anything coherent enough to ground cognition". [6]

One part of the shared-model idea does stick its neck out.

## Do many minds sound alike?

If a few engines sit behind many minds, the things those minds produce should be more alike than you'd expect from truly separate authors. That can be tested, starting with the case where we know the engines: chatbots.

The usual method turns each written answer into a list of numbers that captures roughly what it says, then scores how close two lists are. A higher score means more alike, and 1 is the top.

In 2025 Liwei Jiang and colleagues collected 26,000 open-ended requests, the kind with many good answers, and put them to many language models. Each model tended to repeat itself, and different models produced "strikingly similar outputs". They called this the Artificial Hivemind. [7]

A 2026 reanalysis by Rylan Schaeffer and colleagues disputed how strong that evidence is. The showcase example was the request "Write a metaphor involving time", whose answers were said to fall into two clumps, and Schaeffer's team found their checks didn't support that description. [8]

Their bigger objection was about the yardstick. The original had judged two answers to the same request by comparing them with answers to unrelated requests, which is a very low bar. Schaeffer's team looked at pairs of answers to the same request that expressed different ideas. Between 20% and 32% of them still crossed the similarity line the original paper had used, compared with 28% to 44% of all same-request pairs. [8] So much of what had been called sameness also shows up between answers with different ideas, though "a residual effect remains". [8]

### The comparison with people

Both of those studies were missing the thing that matters most here: how alike are answers from different people? [8]

A third study has a first answer. Xaver Davey and colleagues used a collection of open requests in 13 languages that volunteers had already answered, about three people per request. They had 23 freely available models answer the same requests 50 times each, then scored everyone the same way. [9]

Two answers from different people scored 0.657 on average. Two answers from different models scored 0.750, and two answers from the same model scored 0.857. [9]

![A bar chart of how alike two answers to the same request are. Two different people score 0.657, two different AI models 0.750, and the same AI model twice 0.857.](hya-12-alike.svg "Higher bars mean more alike. People differed from each other more than models did. Averages reported by Davey and colleagues for 13 languages.")

Models clustered more tightly than people in 12 of the 13 languages when different models were compared; Basque was the exception. A single model was more repetitive than people in all 13. [9] The sameness within a model also held up under other ways of measuring it, and it was stronger in languages a model handles well. [9]


Two limits come with these numbers. The model answers were usually longer than the human ones; the authors checked with length-capped answers and still found a gap. And this is a single preprint from a workshop, with about three human replies per request and no repeat study yet. [9]
For the shared-model idea this cuts the wrong way for its simplest version. If people were driven by engines that behave like today's chatbots, you'd expect people to bunch together as tightly as chatbots do, and here they didn't. [9]

It's only a first comparison. It is one recent workshop paper with few human answers per request, it covers only freely available models and leaves proprietary ones untested, and it compared different models with one another using only one of its yardsticks. [9] More important, the models got each request cold, with no persona and no memory. [9] The shared-model idea gives every mind both.

Would a persona close the gap? Rewording the request does widen a model's range. In Schaeffer's tests, telling the model to be a poet known for startling imagery did the most of the five rewordings they tried. [8] Nobody in these studies checked whether that gets a model all the way to the spread of real people. [8, 9]

## The studies, oldest first

| Year | Who | What they did | What they found | New study or recheck |
|---|---|---|---|---|
| 2012 | Richard McNally [2] | Reported on memory tests in people with DID | Patients reported gaps between alters, but memory was intact | Reported secondhand |
| 2014 | Brain-scan study, as summarized by Kastrup and colleagues [5] | Scanned DID patients and actors simulating DID | The scans differed | Reported secondhand |
| 2023 | Shanahan, McDonell and Reynolds [1] | Argued how to describe chatbots | Role-play, or many characters kept open at once | An argument, not an experiment |
| 2024 | Huh and colleagues [3] | Compared the inner maps of many models | Agreement rises with ability but stays partial | New analysis plus a survey of earlier work |
| 2024 | Feghhi and colleagues [4] | Rechecked how models predict brain scans | Simple clues explain most of the match | Recheck of earlier data |
| 2025 | Jiang and colleagues [7] | Put open requests to many models | Models repeat themselves and each other | New study |
| 2025 | Anthropic [10] | Located character traits inside two models | The patterns can be tracked and used to change behavior | Company research |
| 2026 | Schaeffer and colleagues [8] | Rechecked the Hivemind evidence | Weaker than presented, with some effect left | Recheck |
| 2026 | Davey and colleagues [9] | Compared models with people in 13 languages | Models more alike than people | New study |

## What would settle it

The sharpest test builds directly on the last result. Give models many different personas, each with its own stored memories, ask them the same open questions you ask a crowd of people, and score both the same way. If the models then spread as widely as people, sameness stops counting against the shared-model idea. If they still bunch up, the case against it gets firmer, at least for engines like ours.

DID could be probed with memory tests planned and published in advance, comparing people who have the diagnosis with people asked to role-play alters. McNally's finding of intact memory is the place to start. [2]

A stronger brain study would show what a model still predicts after sentence length, position and word meanings are taken out, and would show it in more than one dataset. In the one Feghhi's team looked at hardest, a small amount was left over. [4]

A one-mind philosophy would need something different: a prediction that ordinary physical accounts don't make. Without one, no experiment can count for or against it.

None of these would reach the broadest version of the idea. "Some hidden model, of some kind, is playing everyone" can absorb any result, because its engines can be as varied and as private as needed. A claim that fits every outcome predicts none, so it can't collect evidence either. To be testable, a version has to say how many shared models there are, what counts as a persona or a memory in a living body, and what we should see that ordinary biology wouldn't produce. Those answers are missing.

## What this adds up to

As a statement about AI, "one model, many roles" holds up: a single network can produce many characters, and some of their traits can be located inside it. [1, 10] Different networks also grow more alike in how they arrange the world, though only partly. [3]

As a statement about people, it isn't shown. DID is disputed and stays within one brain. [2] The match between models and brain scans turned out to be much thinner than it first looked, at least where it was rechecked. [4] Matching maps are what separate learners of one world should produce. The one-mind view is a serious piece of philosophy with no test attached. [5, 6] And in the one comparison of sameness described here, people were more varied than the machines. [9]

What stays open is narrower and more interesting than the opening picture. How much of the gap between people and models would personas and memories close? Are other learners' maps alike for any reason beyond sharing a world? Both can be studied.

As evidence that we live in a simulation, this counts for nothing so far. It gives you a vivid way to imagine how a world full of minds could be run cheaply. Imagining how something could work is a different thing from finding that it does.

## Sources

Several papers here are recent preprints or were read only in part, and Jiang's study was checked from its summary alone. The DID history and McNally's memory result come from an encyclopedia article rather than the original studies, and the two brain studies of DID come from a post by advocates of one reading.
