---
id: opn-1
title: Why does maths describe the universe so well, and is that a sign it's code?
covers: [opn-1, opn-2]
updated: 2026-12-22
phenomenon: {rating: Established, reason: "Physical laws are short and their maths predicts to many decimal places, and nobody disputes that record. Why it works is the contested part."}
link: {rating: Weak, reason: "A short-program universe predicts what we see, but so does a plain lawful one. The 'it's code' reading adds a runner without adding anything we could check."}
art: {file: opn-1.svg, alt: "Two lines across a violet picture: a jagged random-looking line on top, and a smooth wave below it that a short rule could redraw.", caption: "Drawn for this page. The jagged line has to be copied out point by point. The smooth wave can be regenerated from a short rule, which is what 'compressible' means."}
sources:
  1: {title: "The Unreasonable Effectiveness of Mathematics in the Natural Sciences", who: Eugene Wigner, year: 1960, url: "https://www.maths.ed.ac.uk/~v1ranick/papers/wigner.pdf", read: part}
  2: {title: "The Unreasonable Effectiveness of Mathematics", who: Richard Hamming, year: 1980, url: "https://math.dartmouth.edu/~matc/MathDrama/reading/Hamming.html", read: part}
  3: {title: "A Computer Scientist's View of Life, the Universe, and Everything", who: Jürgen Schmidhuber, year: 1997, url: "https://arxiv.org/pdf/quant-ph/9904050", read: part}
  4: {title: "Kolmogorov complexity", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/Kolmogorov_complexity", read: part}
  5: {title: "Solomonoff's theory of inductive inference", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/Solomonoff%27s_theory_of_inductive_inference", read: part}
  6: {title: "Algorithmic probability", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/Algorithmic_probability", read: part}
  7: {title: "The Unreasonable Effectiveness of Mathematics in the Natural Sciences", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/The_Unreasonable_Effectiveness_of_Mathematics_in_the_Natural_Sciences", read: part}
  8: {title: "The Mathematical Universe", who: Max Tegmark, year: 2007, url: "https://arxiv.org/pdf/0704.0646", read: part}
  9: {title: "Mathematical universe hypothesis", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/Mathematical_universe_hypothesis", read: part}
  10: {title: "Platonism in the Philosophy of Mathematics", who: Stanford Encyclopedia of Philosophy, year: 2023, url: "https://plato.stanford.edu/entries/platonism-mathematics/", read: part}
  11: {title: "PhilPapers Survey 2020: Abstract objects, Platonism or nominalism?", who: PhilPapers, year: 2020, url: "https://survey2020.philpeople.org/survey/results/4818", read: part}
  12: {title: "Large Language Models as Computable Approximations to Solomonoff Induction", who: Jun Wan and Lingrui Mei, year: 2025, url: "https://arxiv.org/pdf/2505.15784", read: abstract}
  13: {title: "Large Language Models are Shannon Lossy Compressors Not Solomonoff Induction Estimators", who: "Hector Zenil, Abicumaran Uthamacumaran and Luan Ozelim", year: 2026, url: "https://arxiv.org/pdf/2601.05280", read: abstract}
  14: {title: "The Reasonable Ineffectiveness of Mathematics in the Biological Sciences", who: Seymour Garte and Perry Marshall, year: 2025, url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11941032/", read: abstract}
---
## Hook

A handful of short equations predict the behaviour of atoms, planets and light to many decimal places. In 1960 the physicist Eugene Wigner called that "something bordering on the mysterious". [1] One tempting answer is that the universe is the output of a short program, so of course maths fits. It's a fair idea with real names behind it. But a lawful universe with no programmer fits the same facts, and nothing yet separates the two.

## Verdict

The observation is solid. The world has regularities, we've written them as short maths, and the maths keeps working on cases it wasn't built for. Wigner's own examples include a calculation of the helium atom's lowest energy that agreed with experiment to one part in ten million. [1]

The leap to "so it's code" is much weaker. Two serious versions exist. Jürgen Schmidhuber argues that one short program running every computable universe is cheaper than one program for ours alone. [3] Max Tegmark argues the universe is a mathematical structure, so maths fitting it is no surprise. [8] Both are arguments about what is simplest to assume. Neither has made a prediction that tells a program apart from a universe that simply has laws.

My read: compressibility is a fact about our world, and "code" is one of several stories about it. I rate the link Weak because it's consistent with the facts but adds nothing testable.

## The theory

### Wigner's puzzle

In his 1959 lecture, published in 1960, Wigner noted that mathematics built for its own sake keeps turning out to fit physics. [1, 7] Complex numbers are his best case: he says "nothing in our experience suggests" them, and mathematicians took them up for the beauty of the theorems they allowed. [1] Heisenberg's rules of calculation turned out to be the matrix algebra that mathematicians had worked out long before. [1] He ends by calling it "a wonderful gift which we neither understand nor deserve". [1]

Wigner also points at an earlier and deeper surprise, one Schrödinger had already named: that the world has regularities at all. [1] A rock dropped in Pisa and a rock dropped here fall alike, and always did. [1] Wikipedia notes that Einstein and Whitehead had both called the success of maths in physics a mystery before Wigner. [7]

### Compression: the idea in one line

The Kolmogorov complexity of something is the length of the shortest computer program that produces it. [4] A string of a million ones can be produced by a few words of code, so its complexity is tiny. A string of a million coin flips has no shortcut, so the shortest program is about as long as the string itself. (That example is mine.) Complexity is not computable by any general method, but it can be bounded, and changing the programming language shifts it only by a fixed amount. [4]

Ray Solomonoff turned this into a rule for reasoning. His induction gives more prior weight to theories that have a shorter description, a formal version of Occam's razor. [5] Its prior gives every computable theory some weight, and the whole procedure can be approximated but not run exactly. [5, 6]

### Schmidhuber's "Great Programmer"

Schmidhuber's 1997 paper starts with a playful assumption: a "Great Programmer" wrote a program that runs all possible universes, where "possible" means computable. [3] Then he counts. Almost all possible histories are random, because there are far more strings than short programs. [3] So the few lawful universes are special, and he notes: "Apparently, we live in one of the few highly regular universes." [3]

His main claim is that "all universes are cheaper than just one". The program that enumerates and runs everything is very short, while one particular universe with its noise "tends to be very expensive" to specify. [3] He puts it as "More is less!" [3] His conclusion is that, by adopting the Great Programmer's point of view, "classic problems of philosophy go away". [3] The paper is a short, partly tongue-in-cheek essay. I'd read it as a thought framework rather than a worked-out theory.

### Tegmark's mathematical universe

Tegmark's 2007 paper (published 2008) runs the other way. If there's an external reality, he argues, a full description of it has to be free of human "baggage", which leaves mathematical structure. [8] So the Mathematical Universe Hypothesis (MUH) says "our physical world is an abstract mathematical structure". [8] He says that explains Wigner: maths fits because the world is maths, and "we are simply uncovering this bit by bit". [8] He also proposes that only computable structures exist, which "may help explain why our physical laws appear so simple". [8] For the longer story of this idea, see [Is the universe made of information or mathematics?](phy-10-digital-physics.md).

### Where "code" comes in

Schmidhuber's version literally has a programmer and a computer. Tegmark's has neither, since a simulation is just another structure inside his mathematical world. [8] My distinction: "short laws" is a fact, "short program" is a model of it, and "someone ran it" is an extra claim on top. Most of this page is about the gap between the second and the third. For the simulation argument itself, see [Are we living in a simulation?](phl-1-bostrom-multiverse.md).

## In plain words

Think of a zip file. A page of repeating text shrinks to almost nothing, and a page of random characters barely shrinks at all. The universe is like the first kind: a little rule unfolds into a huge amount of structure. The "code" reading says the zip file exists because someone zipped it.

The analogy breaks where it counts. A zip file is made from a bigger file by someone who had the original. Nothing says our laws were compressed from anything. The shortness may just be how this universe is, with no earlier, longer version and no one who packed it.

## Evidence for

### Short laws, long reach

The record is real. Wigner's cases include Newton's law of gravitation, drawn from "very scanty observations" and then right for planets, and matrix mechanics, which a few months later matched hydrogen. [1, 7] Quantum electrodynamics' Lamb shift is "a purely mathematical theory" whose agreement with calculation Wigner puts at better than one part in a thousand. [7] A few equations generating most of the structure we see is exactly what a short generating program looks like.

### Counting says lawful universes are rare

Schmidhuber's counting argument is plain mathematics. Short programs are scarce and random histories are plentiful, so a universe with simple laws is a very special case. [3] It's a fair point that our world belongs to the special case. It doesn't say why.

### Occam's razor has a formal version

Solomonoff's induction gives a precise reason to prefer shorter theories, and it's the base for a body of work on prediction. [5, 6] That the same preference keeps working in physics is, in my reading, one more way the universe behaves like a short-description world.

### The mathematical-universe route predicts a kind of future finding

Tegmark says the MUH makes one testable prediction: more mathematical regularities remain to be found in nature. [8] That's weak, but it does say what would count as success, and physics has so far kept finding them.

### Recent work connects compression and AI

A 2025 paper argues that training a large language model approximately implements Solomonoff induction. [12] I read only the abstract and it is a theory paper, not a result about physics. It shows that compression as a principle is still being taken seriously, which isn't the same as showing it describes the universe.

## Evidence against

### The plain explanation needs no programmer

A universe with simple laws is compressible whether or not anyone wrote the laws. Kolmogorov complexity measures how short a description can be. [4] It says nothing about where the thing came from. Take the lawful world as a bare fact and every observation on this page follows. So "short laws" doesn't favour "it's code" over "it's just lawful". That's my reasoning, and I don't know of a source that argues otherwise. Schmidhuber himself notes that rules which hold for creatures inside a universe need not hold outside it, so the inside view can't settle what lies beyond. [3]

### Observers can only live in a regular world

A world with no regularities would give no observers anything to notice, let alone write down. We ask the question from inside one of the few lawful universes, which is the point of Schmidhuber's own counting. [3] That alone doesn't make the lawfulness a selection effect, because something still has to make the lawful world exist. It does mean "we find short laws" is less surprising than "short laws exist". (My reasoning.)

### We pick and shape the maths to fit

Hamming's 1980 reply gives four partial explanations. First, "we see what we look for": we approach the world with tools that only find certain things. [2] He argues the inverse square law falls out of conservation of energy plus three-dimensional space, so measuring its exponent is partly a test of whether space is Euclidean. [2] Second, we choose the maths for the job. When scalars failed for forces, people invented vectors and then tensors, and it's "simply not true that the same mathematics works every place". [2]

Wikipedia adds that Ivor Grattan-Guinness thought the effectiveness "eminently reasonable", partly because much mathematics was motivated by science in the first place. [7] That cuts against Wigner's picture of maths invented in a vacuum. Michael Atiyah turned the title around, arguing physics is unreasonably effective for mathematics. [7]

### The fit is patchy outside physics

Hamming's third point is that science answers comparatively few questions, such as what truth, beauty and justice are. [2] A 2025 paper by Seymour Garte and Perry Marshall argues biology has "resisted the formulation of precise mathematical laws". [14] I read only the abstract, and the authors argue from a particular view of evolution that others dispute. The general point still holds: the success has been uneven, and we remember the wins.

### Evolution may have tuned us to a lawful world

Hamming's fourth explanation is that evolution gave us minds suited to reality. He gives it "some truth" but doesn't think survival alone explains long chains of reasoning. [2] Wigner is also doubtful, calling it "hard to believe" that natural selection produced such reasoning power. [1] So the two people who raised the puzzle aren't convinced by this answer either, but they don't rule it out. It's one of the open parts.

### The program idea leans on contested assumptions

Schmidhuber assumes the universe is computable, that is, discrete steps and finite bits. [3] That's an assumption, not a finding. Kolmogorov complexity can't be computed in general, so "the shortest program for our universe" is not something anyone could look up. [4] Solomonoff's prior is only approximable. [5, 6] Schmidhuber objects to Tegmark that with infinitely many mathematical objects you can't weight them all equally. [9] His own paper reaches for a universal prior over programs for that reason. [3]

### Claims that AI models do Solomonoff induction are disputed

One 2025 paper says training approximately implements Solomonoff induction. [12] A January 2026 paper says the opposite, that next-token training "cannot alone implement" it, and calls models Shannon compressors. [13] I read only both abstracts. Whichever is right, this is a question about AI, and it isn't evidence about the cosmos.

### Maths may be partly ours

Philosophers are divided on whether maths exists independently of us. [10] In the 2020 PhilPapers survey of 1,639 philosophers, 38.4% accepted or leaned toward Platonism (numbers exist apart from us) and 41.9% toward nominalism (they don't). [11] A standard objection is Benacerraf's: if numbers are outside space and time, how could mathematicians reliably know about them? [10] If maths is a human tool, Wigner's puzzle shrinks, and so does the idea that maths is the universe's source code.

## Existing studies

Mostly arguments and calculations. No lab experiment tests this question.

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Wigner [1] | 1960 | Essay with worked examples | A handful of cases | Maths fits physics well, with "no rational explanation" | Not applicable |
| Hamming [2] | 1980 | Essay | One author, engineering cases | Four partial explanations, "unanswered" | Not applicable |
| Schmidhuber [3] | 1997 | Counting argument on programs | None | A short program for all universes is cheaper than one | Not tested |
| Tegmark [8] | 2007 | Philosophical argument | One paper | MUH predicts more regularities | Not applicable |
| PhilPapers [11] | 2020 | Survey | 1,639 philosophers | 38.4% Platonism, 41.9% nominalism | The survey's own 2009 comparison shows a similar split |
| Wan and Mei [12] | 2025 | Theory and text-classification tests | One paper | LLM training approximates Solomonoff induction | Disputed by [13] |
| Zenil and others [13] | 2026 | Theory and 26 model checkpoints | One paper | LLMs are not Solomonoff estimators | Not checked |
| Garte and Marshall [14] | 2025 | Review essay | One paper | Biology resists precise mathematical laws | Not checked |

## What people get wrong

### "Compressible means someone computed it"

Compressible means a short description exists. [4] A snowflake pattern has a short description and no author. Schmidhuber's own paper is a thought experiment with a Great Programmer as its premise, not a measurement that found one. [3]

### "Wigner proved the universe is mathematical"

He didn't. He called the fit a mystery and said we have "no rational explanation" for it. [1] He ends by calling it a gift. [1] Tegmark is the one who turns the puzzle into a claim about what exists. [8]

### "Maths always works on nature"

It works very well in physics and unevenly elsewhere. [2, 14] Hamming adds that we choose the maths to suit the problem. [2]

### "Tegmark says we're in a simulation"

His paper treats a simulation as one more mathematical structure, so the question of a builder stops mattering. [8] I covered that in [Is the universe made of information or mathematics?](phy-10-digital-physics.md).

### "Short laws mean the universe is cheap to simulate"

Short laws are a different thing from cheap to run. A short program can take enormous time to run, and Schmidhuber admits his all-universes program takes time. [3] Cost of running is a separate problem, covered in [Could a universe be cheap enough to simulate?](opn-5-learned-worlds.md).

### "Fine-tuning and compressibility are the same puzzle"

They're related but separate. One asks why the laws are lawful and short. The other asks why their constants allow life. See [Why are the constants of nature just right for life?](phy-8-fine-tuning.md).

## People and story

Eugene Wigner gave the lecture in 1959 as the Richard Courant Lecture at New York University, and it was published in 1960. [7] Wikipedia says Einstein and Whitehead had already puzzled over the same thing. [7]

Richard Hamming, a mathematician and Turing Award winner, answered in 1980. [7] He said he left part of Wigner's title out and didn't feel he could improve on Wigner's examples. [2] His summary: after all his explanations, "the residue is still so large as to leave the question essentially unanswered". [2]

Andrey Kolmogorov first published his complexity measure in 1963, and Wikipedia records that he acknowledged Solomonoff's earlier priority. [4] Solomonoff developed the inductive method around 1960. [5]

Jürgen Schmidhuber wrote his Great Programmer essay in 1997, and it was later posted to arXiv in 1999. [3] Max Tegmark's 2007 paper came out as a sequel to one he wrote in 1996, and his 2014 book *Our Mathematical Universe* took the idea to a general audience. [8, 9] Piet Hut and Mark Alford questioned it on Gödel grounds, and Tegmark answered by limiting existence to computable structures. [9]

## Existing media

I haven't watched or listened to anything for this page, so I name no videos or podcasts. What I opened and read:

- Wigner's 1960 essay. Short, clearly written, and it is the original. [1]
- Hamming's 1980 reply. Plain and sceptical, with engineer's examples. [2]
- Schmidhuber's 1997 essay. Light in tone and easy to follow in the first pages. [3]
- Tegmark's 2007 paper. Technical in places, but the introduction is readable. [8]
- The Stanford Encyclopedia entry on Platonism, for the philosophy side. [10]

Overdone: the "universe is made of maths" line, often presented as Wigner's own view. Not covered in anything I found: a side-by-side of Hamming's four explanations against Wigner's examples, case by case.

## What would prove it wrong

### Already tried

Nothing has been aimed at the idea directly. The record so far is that physics keeps finding regularities, which is what both a program and a plain lawful universe predict. The partial failures are in other fields. [2, 14]

### Could still be done

- Show that nature has truly random behaviour. Schmidhuber says an infinite universe with true randomness couldn't come from a finite algorithm that computes only it. His reply is that the program runs every noisy branch too. [3]
- For Tegmark's MUH: say what a result against it would look like. He offers only "more regularities". [8]
- Count the cases. Take mathematics invented for its own sake, and check how many turned out to fit physics against how many never did. Nobody has published a base rate that I found. That's the cleanest test of whether the "unreasonable" is real or a memory effect.
- For the Solomonoff-and-AI claims: check them against each other with the same tests. [12, 13]

## Rabbit holes

- Is a lawful universe with no short description possible? Schmidhuber says truly random noise could not be produced by a finite algorithm that computes only that universe. [3] Quantum randomness is one place this might bite. See [Is the universe made of information or mathematics?](phy-10-digital-physics.md) and [Could we test whether we're in a simulation?](phy-12-tests.md).
- What does a Gödel-style limit on mathematics mean for a computable universe? See [Did physicists prove in 2025 that we can't be in a simulation?](agn-4-godel-proof.md).
- Hamming's view that the foundations of maths are better called "the top battlements" of it. [2]
- What if the question is backwards, and physics is unreasonably effective for maths? [7]
- Is "compressible" the right word for quantum randomness, chaotic systems and other places where short rules give long unpredictable results? (My question; I found no source.)

## Content kit

### 60-second script

Why does maths describe the universe so well?

In 1960 physicist Eugene Wigner called it "a wonderful gift which we neither understand nor deserve". [1]

One answer: the universe is the output of a short program. Computer scientist Jürgen Schmidhuber pointed out that almost every possible universe is random, and ours isn't. A short program that runs them all is cheaper than one for ours alone. [3]

Another: Max Tegmark says the universe is maths, so of course maths fits. [8]

But a lawful universe needs no programmer. A short description is not a sign someone wrote it. Mathematician Richard Hamming gave four plain reasons the fit may be less amazing than it looks: we see what we look for, we invent the maths to match, science only answers some questions, and evolution tuned our minds. [2]

So is it code? Nothing so far can tell code from law.

What would you bet on?

### Slide outline

1. Title over the jagged line and the smooth wave
2. Wigner, 1960: the puzzle
3. What "compressible" means (zip file picture)
4. Schmidhuber: the cheaper program
5. Tegmark: the universe is maths
6. Hamming's four reasons it's less amazing
7. Biology as the counter-case
8. Do philosophers think maths exists? (41.9 vs 38.4)
9. Why a lawful universe fits equally well
10. Close: nothing tells code from law yet

### Short quotes

> "something bordering on the mysterious" [1]

> "a wonderful gift which we neither understand nor deserve" [1]

> "the residue is still so large as to leave the question essentially unanswered" [2]

> "More is less!" [3]

> "our physical world is an abstract mathematical structure" [8]

### Visual ideas

- The jagged line against the smooth wave drawn for this page. Free to reuse.
- A zip file icon, full of repeated pattern, next to one full of noise. Needs drawing.
- A bar showing 38.4 versus 41.9 for Platonism and nominalism. Needs drawing.
- Portraits of Wigner, Hamming, Schmidhuber and Tegmark: check each image's licence before use. I haven't looked at any.

## Sources and gaps

What I couldn't find, open or settle:

- Most sources were read in part, with the sections on the key claims, not cover to cover. Items 12, 13 and 14 were abstract only.
- Wigner's essay and Hamming's essay are the original texts. The Wikipedia pages were used for summaries and for the Grattan-Guinness and Atiyah points, and I didn't open those authors' own papers.
- I didn't open Ellis's criticism of the MUH or Hut and Alford's Gödel paper. Both are as Wikipedia reports them. [9]
- Schmidhuber's essay is a short opinion piece from 1997. I found no peer-reviewed test of the "all programs run" idea.
- The PhilPapers numbers are for all respondents. The survey page says they shouldn't be compared directly with 2009. [11]
- The full PhilPapers paper (Bourget and Chalmers) returned a 403, so I used the survey results page.
- I didn't find the base rate of mathematics that fit physics against mathematics that didn't. If it exists, it would be the key figure.
- No video, podcast or film was opened.
- The most recent items I read are the January 2026 Zenil paper and the 2025 Wan paper. I found no 2025 or 2026 result that changes the core argument.
