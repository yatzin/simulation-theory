---
id: opn-1
title: Why does math describe the universe so well, and is that a sign it's code?
covers: [opn-1, opn-2]
updated: 2026-12-23
phenomenon: {rating: Established, reason: "Short physical laws have predicted results to many decimal places. Why that works is the contested part."}
link: {rating: Weak, reason: "A short-program universe predicts what we see, but so does a plain lawful one. The 'it's code' reading adds a runner without adding anything we could check."}
art: {file: opn-1-hero.svg, alt: "A dropped object drawn at five equal moments of time. It has fallen 0, 1, 4, 9 and 16 steps. A box beside it reads: one short rule, distance grows with time times time.", caption: "One short rule gives the position of a falling object at every moment. A simplified diagram that ignores air resistance, not measured data."}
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
  14: {title: "The Reasonable Ineffectiveness of Mathematics in the Biological Sciences", who: "Seymour Garte, Perry Marshall and Stuart Kauffman", year: 2025, url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11941032/", read: abstract}
---
## Hook

A few short equations predict how atoms, planets and light behave, in some cases to many decimal places. In 1960 the physicist Eugene Wigner called the usefulness of mathematics in science "something bordering on the mysterious". [1]

One tempting answer is that the universe is the output of a short computer program, so of course math fits it. Serious people have argued along these lines. The difficulty is that a universe that simply has laws, with no programmer anywhere, would look the same from inside.

## What is so surprising

Start with the fact that there's anything to describe. Drop two heavy rocks from the same height at the same moment and they land together. That's true in Pisa and everywhere else on Earth, today and last century, rain or shine. Wigner pointed out, citing the physicist Erwin Schrödinger, that it's remarkable such regularities exist in a world this complicated, and that people can find them. [1]

A law of nature is a statement of one of these regularities, and in physics the statement is mathematical. It lets you work out what will happen before it happens.

What struck Wigner was how far the math reaches beyond the evidence it was built on. His first example is Newton's law of gravity. Newton based it on very thin observations and could check it to about 4 percent. By Wigner's time it had proved accurate to better than one ten-thousandth of a percent. [1]

His second is quantum mechanics, the physics of atoms. Werner Heisenberg had worked out some odd rules for calculating, and Max Born noticed they were the same as the rules for matrices (grids of numbers) that mathematicians had developed long before. [1] The theory also reached the helium atom, a case where Heisenberg's original rules made no sense. The calculated lowest energy of helium agreed with experiment to one part in ten million. [1] "Surely in this case we 'got something out' of the equations that we did not put in," Wigner wrote. [1]

His third is a tiny shift in the energy levels of hydrogen called the Lamb shift. The theory of it is purely mathematical, and it agreed with measurement to better than one part in a thousand. [1, 7]

The math that turns up is often math that was developed for other reasons. Wigner's best case is complex numbers, which involve the square root of minus one. He wrote that "nothing in our experience suggests" them, and that mathematicians pursued them for the beauty of the theorems they led to. [1] Quantum mechanics, he argued, comes close to requiring them. [1]

Wigner gave this as a lecture in 1959 and published it in 1960. Albert Einstein and the philosopher Alfred North Whitehead had already treated the success of math in physics as a mystery, but Wigner's essay became the classic statement. [7] He said there was "no rational explanation" for it, and ended by calling it "a wonderful gift which we neither understand nor deserve". [1]

## What "short description" means

The code idea rests on one observation: a huge amount of what happens can be captured by something very small. Computer scientists have a precise way of saying this.

Look at two strings of 32 characters. The first is "ab" repeated sixteen times. You can describe it completely with the instruction "write ab 16 times", which is 17 characters long. The second is a jumble with no visible pattern, and the only obvious way to describe it is to write "write" followed by the whole jumble, 38 characters. [4]

![Two 32-character strings. The first is rebuilt, letter by letter, from the short instruction "write ab 16 times". The second has to be quoted in full inside its instruction.](opn-1-compress.svg "A patterned string can be rebuilt from an instruction shorter than itself. A jumbled one can't, as far as anyone can see. The two strings are Wikipedia's example.")

The length of the shortest computer program that produces something is called its Kolmogorov complexity. [4] A million ones in a row has very low complexity, because a few lines of code print it. A million coin flips will almost always have no shortcut, so the shortest program has to be about as long as the list of flips. Something with a much shorter program than itself is called compressible.

Choosing a different programming language changes the length only by a fixed amount, so the idea doesn't depend much on the language. There's also a catch: there is no general method a computer can follow to find the shortest program. [4] You can always show that something is compressible by compressing it, but if you fail you can't be sure nobody else will succeed. [4]

Ray Solomonoff turned this into a rule for reasoning around 1960. When several theories fit what you've observed, give more weight to the ones that can be written as shorter programs. [5] It's a mathematical version of Occam's razor, the advice to prefer the simpler explanation. Every theory that a computer could calculate keeps some weight, and the full method can only be approximated, never run exactly. [5, 6]

The idea is still in use, including in arguments about AI. A 2025 paper argues that training a large language model (the kind of system behind chatbots) approximately carries out Solomonoff's method. [12] A paper first posted in January 2026 argues that this kind of training "cannot alone implement" it. [13] That dispute is about AI. It tells you nothing about the universe.

A law of physics does for observations what "write ab 16 times" does for the string. Instead of listing where the rock was at every instant, you write one rule. The question is what follows from the fact that the world allows this.

## Three claims that are easy to blur

The first claim is that the world has short laws. That's an observation, and the record above supports it.

The second is that the world can be treated as the output of a short program. This is a model: a way of describing the facts, which assumes that everything in them can be calculated by a computer.

The third is that somebody actually ran that program. This is an extra claim about what exists outside the world. A short description doesn't need an author. A salt crystal repeats one simple arrangement over and over, and nobody typed it in.

A zip file is a useful comparison up to a point. A page of repetitive text shrinks to almost nothing when zipped, and a page of random characters barely shrinks. The universe's observations seem to be more like the first page. But a zip file was made by someone who had the long version first. Nothing shows that our laws were compressed from anything.

## Schmidhuber's case: run every universe

The computer scientist Jürgen Schmidhuber published a short, playful essay in 1997 that takes the program idea all the way. It begins: suppose that long ago a "Great Programmer" wrote a program that runs every possible universe on a big computer. [3] By "possible" Schmidhuber means computable: time moves in separate steps, and the state of a universe at any step can be written down with a finite number of bits, the 0s and 1s of computing. [3] That is an assumption the essay starts from, not something anyone has found out.

A universe here is just the long string of symbols recording its states one after another. Some strings follow rules. Almost all don't, because there are vastly more long strings than short programs to produce them. [3]

Here is the counting with small numbers. There are 1,024 different strings of ten 0s and 1s. Each program produces at most one string, and there are only 31 programs shorter than five bits (1 + 2 + 4 + 8 + 16 = 31). So at least 993 of the strings can't come from any program that short.

![A grid of 1,024 small squares, with 31 of them highlighted.](opn-1-count.svg "Short programs are scarce. Even if each produced a different string of ten bits, they would cover only 31 of the 1,024. A simplified illustration of the counting argument.")

The gap gets far more extreme as the strings get longer. So a universe with simple laws is a very unusual one, and Schmidhuber writes: "Apparently, we live in one of the few highly regular universes." [3]

His main claim is about cost, measured as the amount of information you need to specify something. You might think that making one universe is cheaper than making all of them. He argues the opposite. The instruction "run every program" is very short. Picking out one particular universe, with all its random-looking details, "tends to be very expensive". [3] In the small example, "print every string of ten bits" is an easy instruction, while asking for one particular patternless string means writing it out.

The big program doesn't have to finish one universe before starting the next, which it couldn't do if a universe ran forever. It takes turns. It gives every second step to the first program, every second one of the remaining steps to the second program, and so on. [3] Every step of every computable universe is reached eventually. [3]

![Four rows of boxes filling in one at a time. The first universe gets every other turn, the second every fourth, the third every eighth.](opn-1-dovetail.svg "The turn-taking schedule. One short procedure eventually reaches every step of every program. A diagram of the method described in the essay.")

The running time would be enormous. Schmidhuber's answer is that the Programmer is in no hurry, and that people inside a universe couldn't tell, since they only experience their own time steps. [3] So short laws don't mean a universe is cheap to run, which is [a separate question](opn-5-learned-worlds.md).

Real physics also contains what looks like chance: quantum theory gives only odds for many outcomes. If those outcomes were truly random and the universe went on forever, no finite program could produce just that one history. [3] The all-universes program gets around this by running every branch. [3] Schmidhuber also notes that outcomes that look random to us could come from a short rule we haven't spotted. [3]

Is our own universe run by a short program? Schmidhuber's answer uses a weighting like Solomonoff's: since our history so far has been regular, the odds favor a short program behind it. [3] He concludes that the future is then likely to stay at least partly predictable. [3] A universe that simply has stable laws would lead you to expect the same thing.

## Tegmark's case: the universe is mathematics

The physicist Max Tegmark reaches a related place by a different road, in a 2007 paper published in 2008, with no programmer in it. [8, 9]

He starts by assuming that there is a physical reality that exists independently of us. A complete description of it, he argues, couldn't depend on human words and intuitions such as "particle" or "observation", which he calls "baggage". [8] Strip all of that away and what's left is pure structure: things and the relations between them.

He gives a small example. Take the rules 0+0=0, 0+1=1, 1+0=1 and 1+1=0. Now write "even" for 0, "odd" for 1 and "and" for plus, and you get rules such as "odd and odd make even". The words changed and the pattern didn't. [8] That bare pattern is what mathematicians call a structure.

Tegmark's conclusion is that "our physical world is an abstract mathematical structure". [8] This is the Mathematical Universe Hypothesis. If it's right, Wigner's mystery dissolves: math fits the world because the world is math, and "we are simply uncovering this bit by bit". [8] More on this family of ideas is in [Is the universe made of information or mathematics?](phy-10-digital-physics.md).

He names two predictions. One is that physics will keep finding mathematical regularities. The other is that a vast collection of other structures also exist as universes, so we should find ourselves in a fairly typical one, though he says testing this requires solving a hard problem about how to count them. [8]

Computer simulations fit inside the picture as just more mathematical structures. [8] Tegmark questions whether it makes any difference to a world's existence whether anyone actually runs it on a computer. [8] So his idea doesn't say that someone is running us.

He also suggests that only computable structures exist, which "may help explain why our physical laws appear so simple". [8] He admits a serious problem with this addition: virtually all historically successful theories of physics break the rule, mostly because they use continuous numbers that would take infinitely many digits to write down. [8]

The wider hypothesis is disputed. Schmidhuber objects that with infinitely many mathematical objects, you can't give them all an equal, non-zero probability. [9] The physicists Piet Hut and Mark Alford have suggested it clashes with Gödel's theorem, a result about the limits of formal proof, and Tegmark's reply leans on the computable version. [9]

## Reasons the fit may be less amazing

In 1980 Richard Hamming, a mathematician who had spent decades using math in industry, answered Wigner with four partial explanations. [2, 7]

The first is that "we see what we look for". [2] Hamming borrows a parable from Arthur Eddington about people who fish with a net, examine the catch and conclude that there is a smallest size of fish in the sea. [2] The limit they found belongs to the net. Hamming argues that some laws are like this, put there by the tools we use to look. [2]

![Fish swimming toward a net. Small fish pass through the holes and large ones are stopped. Only large fish appear in the catch.](opn-1-net.svg "The net decides what can be caught, so the catch alone misleads about the sea. Eddington's parable as Hamming retells it.")

One of his examples is the inverse square law: gravity at twice the distance is a quarter as strong. Picture something spreading evenly from a point, with none lost on the way. At twice the distance it has to cover four times the area, so each patch gets a quarter as much.

![A source with areas at three distances: one square at distance 1, four at distance 2, nine at distance 3, each with strength 1, 1/4 and 1/9.](opn-1-spread.svg "The same amount spread over 1, 4 and 9 squares. A diagram of the geometry, not measured data.")

Hamming argues that if you accept conservation of energy and a three-dimensional space with ordinary geometry, this is how such a force has to fall off. [2] Measuring the exponent is then largely a test of the geometry of space. [2] The argument still depends on those starting facts, and they had to be found out about the world.

His second explanation is that we choose the math to fit the job. When ordinary numbers couldn't describe forces, which have a direction, people developed vectors and then tensors. In his words, it's "simply not true that the same mathematics works every place". [2] The historian of mathematics Ivor Grattan-Guinness made a related point: much mathematics was motivated by science in the first place, so the effectiveness is reasonable. [7] The mathematician Michael Atiyah turned the puzzle around and wrote about the unreasonable effectiveness of physics in mathematics. [7]

This explanation has trouble with Wigner's strongest cases, where the math existed first or gave far more than was put in.

Hamming's third explanation is that science answers comparatively few questions. It has contributed nothing, he says, to what truth, beauty and justice are. [2] Success is also uneven within science. A 2025 paper by Seymour Garte, Perry Marshall and Stuart Kauffman argues that biology has "resisted the formulation of precise mathematical laws". [14] The same authors go much further and argue that life goes beyond what can be computed, a far stronger claim that is not an established result. [14]

His fourth is that evolution shaped our minds to fit the world. Hamming grants this "some truth" but judges that it can explain only a small part, since it's hard to see how survival would select for very long chains of reasoning. [2] Wigner had doubted it too. [1]

Hamming himself didn't think the four added up to an answer:

> "the residue is still so large as to leave the question essentially unanswered" [2]

There's also a dispute underneath all this about what math is. Platonism holds that things like numbers exist independently of us, and nominalism holds that they don't. [10] In a 2020 survey of philosophers, 38.4 percent of the 1,639 who answered accepted or leaned toward Platonism and 41.9 percent toward nominalism, with the rest giving other answers. [11] One well-known objection to Platonism runs like this: if numbers are outside space and time and can't affect anything, how could mathematicians reliably know about them? [10]

If math is a human tool, calling it the universe's source code loses much of its appeal. Wigner's question wouldn't vanish, though, since you'd still want to know why the tool works so well.

## Can anything tell code from law?

Imagine two universes. In one, the laws simply hold. In the other, a computer somewhere runs a program that produces exactly the same events. Ask what someone inside could measure.

![Two columns. One has laws with no programmer, the other laws run as a program. The boxes listing what an inhabitant measures are identical.](opn-1-two-worlds.svg "If both produce the same events, no observation inside can separate them. A diagram of the argument.")

Every fact in this article is compatible with both. Kolmogorov complexity measures how short a description can be, and says nothing about where the thing described came from. [4] So short laws don't favor "it's code" over "it's lawful". Preferring the simpler account doesn't rescue the program either, if the runner adds something to the story and no new prediction.

The strongest reply is Schmidhuber's: a program that runs everything can be shorter than a description of one universe. [3] That is a reason to find the picture economical if you already accept that all those universes get run. It isn't an observation that they do.

There is also a selection effect. Schmidhuber notes that learning is possible only in regular universes, and that regularity alone isn't enough. [3] A creature able to ask why the laws are simple could hardly find itself in pure noise. This makes it less surprising that we see order, though it doesn't explain why an orderly world exists. It's also a different puzzle from [why the constants of nature allow life](phy-8-fine-tuning.md).

The program version does say one thing that bare lawfulness doesn't: everything must be computable. Something in nature that no program could produce would count against it. The trouble is that any set of measurements is finite, and a long enough list of random-looking results can't be shown to have no rule behind it. Schmidhuber also points out that rules binding the inhabitants of a universe need not bind whoever is outside, who could read states that the inhabitants can't. [3] Whether physics could ever be shown to be uncomputable is taken up in [a related article](agn-5-undecidable-physics.md), and proposed tests of simulation in [another](phy-12-tests.md).

You could also imagine testing Wigner's puzzle itself. Take a fair sample of mathematics invented for its own sake and count how much of it later found a use in physics. A high share would be striking, and a very low one would suggest we remember the hits. The essays by Wigner and Hamming offer examples rather than a count. [1, 2] Even a surprising result would be about math and physics, and would still leave open whether anyone ran anything.

## The main arguments by year

None of these is an experiment about whether the universe is code. They are essays, arguments, a survey and some papers on neighboring questions.

| Year | Who | What they offered | Main claim |
|---|---|---|---|
| 1960 | Eugene Wigner | Essay with examples from physics | The fit of math to physics has no rational explanation [1] |
| 1980 | Richard Hamming | Essay from engineering experience | Four partial explanations, which aren't enough [2] |
| 1997 | Jürgen Schmidhuber | Argument about computer programs | Running all universes takes less information than running one [3] |
| 2007 | Max Tegmark | Physics and philosophy paper | The physical world is a mathematical structure [8] |
| 2020 | PhilPapers | Survey of philosophers | Opinion on Platonism and nominalism is divided [11] |
| 2025 | Jun Wan and Lingrui Mei | AI theory paper | Model training approximates Solomonoff's method [12] |
| 2025 | Seymour Garte, Perry Marshall and Stuart Kauffman | Paper on biology | Biology resists precise mathematical laws [14] |
| 2026 | Hector Zenil and others | AI theory paper with tests | Model training alone can't implement Solomonoff's method [13] |

## What you can fairly say

The record is solid. The world has regularities, people have written many of them as compact mathematics, and some of that mathematics has proved far more accurate than the evidence that first suggested it.

Why this is so remains open. Wigner found no explanation, Hamming offered four and judged them too weak, and Tegmark's answer depends on accepting that the world is a mathematical structure. The answers aren't all rivals, and none has been shown to be right.

One popular shortcut fails. "The universe can be compressed, so someone computed it" confuses a short description with an author. A second shortcut fails too. Wigner didn't say the universe is made of math. He said the fit was a mystery.

The link to the simulation hypothesis (the idea that our world is a computer simulation run by someone else) is weak. Short laws are what you'd expect of a short program, so the comparison is a fair one. They are also what you'd find in a world that is simply lawful, and as long as both predict the same observations, the fit of math to nature can't choose between them. The broader case for and against living in a simulation is in [Are we living in a simulation?](phl-1-bostrom-multiverse.md).

## Sources

Most sources were read in part, and three (12, 13 and 14) only as summaries. The points from Grattan-Guinness, Atiyah, Hut and Alford come through Wikipedia's accounts, not their own papers.
