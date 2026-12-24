---
id: who-5
title: Could simulations sit inside simulations, and what happens if someone pulls the plug?
covers: [who-5, who-9]
updated: 2026-12-22
phenomenon: {rating: Speculation, reason: "Nobody has seen a nested simulation or a shutdown. Both are conclusions from an argument that is itself unproven, and the papers that treat them disagree on how deep nesting could go."}
link: {rating: Weak, reason: "Compute limits suggest most simulated worlds would sit at the bottom of the stack, which fits our present position, but the result depends on the prior odds each author feeds in and shrinks if simulators can cap their sims."}
art: {file: who-5.svg, alt: "Three nested rounded squares in violet, the innermost dashed and holding a yellow dot, next to three horizontal bars that get shorter from top to bottom", caption: "Each simulated world has less computing power than the one that runs it (bars on the right). The yellow dot marks us, if we are the bottom layer. Drawn to show the idea, not to scale."}
sources:
  1: {title: "Are You Living in a Computer Simulation?", who: Nick Bostrom, year: 2003, url: "https://simulation-argument.com/simulation.pdf", read: part}
  2: {title: "The Simulation Argument FAQ", who: Nick Bostrom, year: 2025, url: "https://simulation-argument.com/faq", read: part}
  3: {title: "Maybe We Do Not Live in a Simulation: The Resolution Conundrum", who: Sean Carroll, year: 2016, url: "https://preposterousuniverse.com/blog/2016/08/22/maybe-we-do-not-live-in-a-simulation-the-resolution-conundrum/comment-page-2/", read: full}
  4: {title: "Do We Live in a Simulation? Chances Are about 50-50", who: Anil Ananthaswamy, Scientific American, year: 2020, url: "https://www.scientificamerican.com/article/do-we-live-in-a-simulation-chances-are-about-50-50/", read: part}
  5: {title: "A Bayesian Approach to the Simulation Argument", who: David Kipping, year: 2020, url: "https://arxiv.org/pdf/2008.12254", read: part}
  6: {title: "The Termination Risks of Simulation Science", who: Preston Greene, year: 2020, url: "https://simulation-argument.com/pdf/preston-greene-termination-risks.pdf", read: part}
  7: {title: "Ancestor simulations and the Dangers of Simulation Probes", who: David Braddon-Mitchell and Andrew J. Latham, year: 2022, url: "https://pure.au.dk/ws/files/356886925/s10670-022-00560-8.pdf", read: part}
  8: {title: "Simulation Typology and Termination Risks", who: "Alexey Turchin, Michael Batin, David Denkenberger and Roman Yampolskiy", year: 2019, url: "https://arxiv.org/pdf/1905.05792", read: part}
  9: {title: "How To Live In A Simulation", who: Robin Hanson, year: 2001, url: "https://mason.gmu.edu/~rhanson/Lifeinsim.html", read: full}
  10: {title: "The Simulation Argument Reconsidered", who: Keith Harris, year: 2024, url: "https://simulation-argument.com/pdf/harris-the-simulation-argument-reconsidered.pdf", read: full}
  11: {title: "Living in a Simulated Universe", who: John D. Barrow, year: 2007, url: "https://simulation-argument.com/barrowsim.pdf", read: part}
  12: {title: "The Matrix as Metaphysics", who: David J. Chalmers, year: 2003, url: "https://consc.net/papers/matrix.html", read: part}
  13: {title: "Let's Hope We're Not Living in a Simulation", who: Eric Schwitzgebel, year: 2023, url: "https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Simulation-230309.htm", read: part}
  14: {title: "The Thirteenth Floor (Wikipedia)", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/The_Thirteenth_Floor", read: part}
  15: {title: "World on a Wire (Wikipedia)", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/World_on_a_Wire", read: part}
---
## Hook

Yes, in theory, and the stack probably can't go far. Every simulated world runs on the computer of the world above it, so each layer has less power to spend than the last. [3, 5, 6] That means most simulated worlds would sit near the bottom, unable to run simulations of their own. [2, 3, 5] As for the plug: a handful of philosophers argue that simulators might end a simulation that gets too costly, or too different from what they wanted to study. [1, 6, 8] Nobody has shown they would, or that anyone could notice. [My reasoning.]

## Verdict

The phenomenon is Speculation. Nesting and shutdown are things a simulation would do, if we're in one. They are not things anyone has observed, and none of the papers here has a test that would catch either. [My reasoning.]

The simulation link is Weak. Kipping's 2020 calculation says nesting makes most simulated worlds childless, which matches our own position: we can't run full simulations of minds yet. [4, 5] But the answer, about even odds that we're simulated, comes from an assumption of equal starting odds that Bostrom calls "shaky". [4] Shutdown adds a reason for caution if we're simulated. It adds no reason to think we are. [My reasoning.]

## The theory

Bostrom's 2003 paper already noticed the stacking. If we're simulated, the people running our simulation may be simulated too, "and their creators, in turn, may also be simulated beings", so reality "may thus contain many levels". [1] The paper adds a catch. The machines at the very bottom would face "prohibitively expensive" bills, and if so "we should expect our simulation to be terminated when we are about to become posthuman". [1]

The "lowest level" argument came later. In August 2016 Sean Carroll described a question from the audience at David Chalmers's table at a physics conference: simulated civilisations can run simulations of their own, but a simulated civilisation has less computing power than the one simulating it, so lower levels have lower resolution. [3] Somewhere there's a bottom level that can't run realistic civilisations. [3] Carroll then ran the standard simulation argument on that and got a conundrum: if most observers live in simulations and the stack bottoms out, "we probably live in the lowest-level simulation", the one that can't run simulations. [3] That clashes with the premise that simulating civilisations is easy. [3]

Kipping put numbers on it in 2020. He pictures a base civilisation that runs some number of simulations, each of which may in turn run its own, "dreams within dreams". [5] Each generation has less computing power than the one above, so there's a limit to how deep the stack can go. [5] Most realities then sit in the last generation. [5]

Shutdown has its own thread. Hanson wrote in 2001 that if simulations tend to be ended when enough of their inhabitants become confident they're in one, you might want to prevent that, and that it might even be a problem "if too few people said this". [9] Greene argued in 2020 that nesting itself creates a risk of termination for the simulators, and that experiments probing whether we're simulated could too. [6]

## In plain words

Think of a computer running a virtual machine, which runs another virtual machine inside it. Each layer works, but each costs the layer beneath it some speed. Start a third and a fourth and the real machine slows to a crawl. Its owner can cap the layers, or stop the program that's eating the memory.

The picture holds for the cost and for the cap. It breaks at the people. A virtual machine has no residents who might notice they're in one, and its owner doesn't need a reason to end it. For a simulated world, the hard question is why anyone would bother. [My reasoning.]

## Evidence for

This panel holds the best case that simulations nest, that the stack has a bottom, and that a plug-pull is a live risk.

### Compute has to run out somewhere

Greene puts it plainly: "any computation performed in a simulation must ultimately be supported by computation on the basement level". [6] Keith Harris says the same: if the base level's resources are finite, "there must be a limit to the layers of simulation these resources can support". [10] Kipping's model builds that in: each simulated generation has less than the one above, so the number of generations is capped. [5] A civilisation with a fixed budget can't fund a bottomless stack. [My reasoning.]

### Most simulated worlds would sit at the bottom

Kipping shows that when each world runs several others, the last generation holds a large share of all the worlds. [5] Bostrom's 2025 FAQ agrees on the shape of the result: unless the basement universe allows infinite computation, "most civilizations would be leaf nodes of the simulation tree". [2] Leaf nodes can be simulated but "never run genuine simulations of their own". [2] Today we can't run a simulation holding conscious minds, which fits a leaf. [4, 5] That's a mild point in favour of being simulated, not a proof. [My reasoning.]

### Nesting is a real termination risk

Greene describes a "hanging problem". If a simulated computer ran a simulation, and that one ran another, the program would never halt. [6] The usual fix in ordinary computing is to terminate the program that loops or exhausts resources. [6] Bostrom's FAQ makes a similar move from the other side: simulators "could avoid" the cost explosion by stepping in, or by ending sims that start using too much, which "wouldn't necessarily entail ending the individuals". [2] Turchin and co-authors rank computational overload as the most probable cause of simulation shutdown, because "it inevitably follows from the setup" of the simulation argument. [8]

### Philosophers take the stack seriously

Barrow wrote in 2007 that simulators can "watch their simulated realities grow to a level of sophistication that allows them to simulate higher-order realities of their own". [11] Chalmers allows that our world could have been made by a relatively ordinary being in the "next universe up". [12] Hanson built an essay on the practical side: if simulations end when their people grow confident they're simulated, a rational inhabitant might want to hold that back, though the essay adds that if the real history held many such confident people, it "should be all right" for a simulated world to hold a similar number. [9]

## Evidence against

This panel holds the best case that nesting and shutdown say little about our world.

### The numbers depend on the prior

Kipping starts from equal odds for "no simulations" and "simulations exist". [4] Bostrom's reply in Scientific American: "The invocation of the principle of indifference here is rather shaky," because the same logic gives the original three options a third each, or "any result one wishes". [4] Kipping's paper agrees with the limit: the most generous probability for simulation is one half. [5] Change the prior and the answer moves. [My reasoning.]

### Carroll's premise is the weak point

Carroll doubts the first step, that simulating a civilisation is easy. [3] The last premise gets harder treatment: assuming "we are typical observers" is "more or less completely without justification" when the group we're drawn from is mixed, and "that's a fake kind of humility". [3] Carroll also says the argument is probably not original, and the point came from someone in the audience. [3] The lowest-level result is a puzzle for the standard argument, not a finding about us. [My reasoning.]

### Simulators can cap the stack, which removes the problem

Bostrom answers the cost objection by saying simulators can limit what their sims do. [2] A capped stack doesn't bottom out through bad luck, it bottoms out by design, so the compute argument says nothing about which level we're on. [My reasoning.] Harris goes the other way: because of the cost, beings who fear for their survival have good reason not to run complex simulations at all, which supports Bostrom's second option and lowers the odds that we're simulated. [10]

### Shutdown rests on assumptions nobody can check

Braddon-Mitchell and Latham answer Greene in four steps, "even if" arguments each built to catch a reader unmoved by the last. [7] Simulators may care as much about sims as about base worlds. [7] Discovery may change little. [7] Any effect of seeming to discover could also happen in a base world. [7] There's little reason to think a catastrophe follows, and no precaution can rest on "the negligible credence one ought have in this". [7] Their conclusion: "if we do develop a simulation probe, then let's do it." [7] Bostrom's FAQ meets Greene halfway: it advises against such an experiment, but says a test looks hard to design because simulators "could fake the results". [2]

### A plug-pull can't be seen from inside

If a simulation stops, nobody inside is left to report it. That makes shutdown unusable as evidence for or against anything, whatever its odds. [My reasoning.] The one exception is Turchin's claim that a slow shutdown could look to its inhabitants like parts of the world fading, with "glitches are much more probable in it". [8] That's a speculation about what a power cut would look like, not an observation.

### The plain explanation

There's no sign of a stack, a bottom, or a plug. If our world isn't a simulation, none of this applies. The argument is built from "if". [My reasoning.]

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Bostrom [1] | 2003 | Philosophical argument | n/a | Notes many levels are possible; the base machines' cost counts against it | Not applicable |
| Carroll [3] | 2016 | Blog essay on an audience question | n/a | Bottom level should hold most observers, which clashes with simulating being easy | Not a study |
| Kipping [5] | 2020 | Bayesian calculation | Model with a stack of generations | Simulation odds at most about one half; most sims childless | Bostrom agreed with the result, with caveats [4]; no independent rerun found |
| Greene [6] | 2020 | Decision theory plus computing analogies | n/a | Nesting and probes create termination risk; the model says believe we're at the basement level and don't build sims | Answered by [7] |
| Braddon-Mitchell and Latham [7] | 2022 | Four nested arguments | n/a | Probes are unlikely to cause termination; do them | A reply, not a rerun |
| Turchin and others [8] | 2019 | Typology and risk list | Typology of simulation kinds | Most simulations end after the singularity | Not replicated |
| Harris [10] | 2024 | Philosophical argument | n/a | Fear of overload gives reason not to run sims | Single paper |

I found no experiment that tests whether our world is nested or that it can be shut down. Every row is an argument. [My reasoning.]

## What people get wrong

### "Sean Carroll showed we live in the lowest level"

Carroll called it a conundrum for the standard argument and said "one of the premises must be false". [3] The post doesn't claim we're at the bottom. It credits the starting point to a young audience member at Chalmers's table, and doubts it's original. [3]

### "Kipping proved the odds are fifty-fifty"

The even split is an input, not a finding. Kipping assigns equal prior odds and calls one half "the most generous probability" for the simulation idea. [4, 5] Bostrom calls the equal prior "rather shaky". [4] The paper's abstract says the chance we're simulated is "less than 50%", while one passage in the body says the chance we're in base reality is below 50%. Both can't be right, and the Scientific American account says base reality comes out ahead by "just a smidgen". [4, 5]

### "Testing whether we're simulated could switch off the universe"

Greene says termination is a risk under assumptions, and calls the conclusions "provisional". [6] The assumption is that simulators watch, care about the result, and react. [6] Braddon-Mitchell and Latham argue each of those is shaky. [7] Bostrom's advice is that we should "probably not" run such a test, and the FAQ adds that a good test looks hard to design. [2]

### "Philosophising about simulation can get us deleted"

Bostrom's FAQ says "philosophical" methods are "immune" to Greene's concern, because both simulated and non-simulated civilizations would reason the same way and reach the same conclusions. [2] Greene makes a similar point: theorising creates no divergence from the basement level. [6] Turchin and co-authors say "observed glitches, but not philosophical speculations" could end a simulation. [8]

### "Hanson says you must act interesting or be deleted"

Hanson's advice is a list of weak "all else equal" nudges: care less about others, live more for today, be "dramatic". [9] Bostrom says the considerations "may well be sound as far as they go, but they are quite weak". [2] Hanson doesn't claim anyone is watching.

### "The stack goes on forever"

Bostrom's 2003 paper says the hierarchy may bottom out and that "the number could be increasing over time". [1] The 2025 FAQ says that unless the base universe allows infinite computation, most worlds would be leaves. [2]

## People and story

Bostrom's 2003 paper mentioned both the stack and the shutdown, in a few sentences. [1] Hanson's 2001 essay, inspired by reading Bostrom's paper, took the shutdown idea in a practical direction: if you might be simulated, what should you do? [9] Barrow, a cosmologist, wrote in 2007 that simulators might see their creations simulate "higher-order realities", and expected glitches and slow drifts in physical constants as a result. [11]

The lowest-level argument comes from a conference. Carroll was at a Foundational Questions Institute meeting in Banff in August 2016, at a "science speed-dating" session where Chalmers sat at one of the tables. [3] A young audience member raised the compute point, and Carroll wrote it up on the Carroll blog. [3] Kipping, an astronomer at Columbia, then turned it into an equation in 2020. [4, 5]

The shutdown debate is a short exchange. Greene's paper was received in November 2017 and published in Erkenntnis in 2020. [6] It cites earlier remarks on simulation shutdown by Bostrom in 2002 work on existential risk, by Cirkovic, and by Torres. [6] Turchin's team added a typology of termination causes in 2019. [8] Braddon-Mitchell and Latham replied in 2022 with "then let's do it". [7] Harris, in 2024, turned Greene's worry around: if running simulations is dangerous, a careful civilisation won't. [10] Bostrom's FAQ, in its 2025 version, now carries a section on Greene's argument and the cost of nesting. [2]

## Existing media

I opened no video, podcast or finished documentary for this page. What I read about: the 1999 film The Thirteenth Floor, summarised on Wikipedia. It has three layers, a 1937 simulation inside a 1999 simulation inside a 2024 base world, and a character who realises his own world isn't real and asks whether someone will unplug him. [14] It's a remake of the 1973 West German miniseries World on a Wire, where a character is told that his "real world" is a simulation of the real world, "one level above", and the news unhinges him. [14, 15] I read plot summaries only. I haven't watched either. Media is not evidence.

For articles, Carroll's blog post and the Scientific American piece are the two plain-language accounts I opened; Hanson's essay is the only one on practical advice. [3, 4, 9]

The gap I can see: I didn't find a plain-language piece that puts the nesting limit, the lowest-level argument and the shutdown debate in one place. My search was short, so this may exist. [My reasoning.]

## What would prove it wrong

### Already tried

Nothing tests nesting or shutdown directly. For tests of the wider question see [PHY-12](phy-12-tests.html). [My reasoning.]

### Not yet run

- Check whether physical limits on computing, if they ever become known, rule out a stack of any depth. The compute argument needs the cost of a world, which nobody knows. [My suggestion]
- Look for a drop in resolution of the kind Carroll's argument implies for lower levels. [3] I found no report of one. [My suggestion]
- A plug-pull gives no result inside the simulation, so tests of shutdown can only look for what comes before it, such as the slow fading Turchin describes. [8] A test like that has no known design. [My reasoning.]

## Rabbit holes

- Greene's decision-theory result is to believe you're at the bottom and not build sims. Kipping's is that building conscious sims would make you almost certainly simulated. [4, 6] They look like they pull against each other, but the papers use different assumptions and I haven't seen either reply to the other. [My reasoning.]
- Our own training worlds run under compute caps and their owners can end them at will, which is a small model of the cap-and-terminate idea. [My reasoning.] See [WHO-2](who-2-training-worlds.html) for training worlds and [TST-1](tst-1-ai-noticing.html) for models that notice they're being tested.
- Kipping's "parous" and "nulliparous" worlds raise a count of observers. See [PHL-1](phl-1-bostrom-multiverse.html) for the counting dispute.
- See [WHO-6](../topics/who-runs-it.md#who-6) on whether simulators are bad people, since Schwitzgebel says cost might favour "small or brief" simulations. [13]
- See [AGN-1](../topics/case-against.md#agn-1) for the energy cost of simulating a universe.

## Content kit

### 60-second script

Could a simulation run its own simulations? Yes, in theory. Nick Bostrom said so in 2003. [1] But every layer runs on the computer of the layer above, so each has less power to spend. [3, 5]

In 2016 a young audience member put that to David Chalmers at a conference table, and Sean Carroll wrote it up. [3] If every simulated world runs more simulations until it runs out of room, most worlds sit at the bottom. [5] Carroll's twist: the argument would then say we're the bottom level, the one that can't run a simulation. [3]

In 2020 David Kipping turned that into numbers and got about even odds. [4] But the even odds come from assuming even odds. Bostrom called that "rather shaky". [4]

And the plug? Preston Greene argued in 2020 that running such experiments could get us shut down. [6] Two other philosophers replied: "then let's do it". [7]

My read: the stack is a real puzzle, the plug is a guess.

### Slide outline

1. Title over three nested boxes
2. Bostrom 2003: many levels, and a cost catch [1]
3. The audience question at Banff, August 2016 [3]
4. Compute shrinks with each level [5, 6]
5. Kipping's even odds and the equal-prior objection [4, 5]
6. Bostrom: most worlds are leaf nodes [2]
7. Hanson: how to behave if you might be simulated [9]
8. Greene: termination risk, and the reply [6, 7]
9. What nobody can test
10. Verdict and where it connects

### Short quotes

> "We probably live in the lowest-level simulation" [3]

> "most civilizations would be leaf nodes of the simulation tree" [2]

> "The invocation of the principle of indifference here is rather shaky" [4]

> "if we do develop a simulation probe, then let's do it" [7]

### Visual ideas

- The top picture: three nested boxes and shrinking bars. Drawn for this project, so free to use.
- A tree with the base at the top and sims below, leaf nodes greyed. Needs drawing. [2, 5]
- A flow chart of Greene's argument and the four replies in [7]. Needs drawing.
- Still images from the films belong to their studios. Ask before reusing. [14, 15]

## Sources and gaps

What I couldn't open or settle:

- I read the Bostrom paper, his FAQ, Greene, Turchin, Kipping and Braddon-Mitchell in the sections cited here, not end to end. [1, 2, 5, 6, 7, 8]
- The Scientific American article was opened in full, but I read the part on Kipping and not the later part on physics experiments. [4]
- Chalmers: the excerpt of Reality+ and the 2003 Matrix paper don't discuss stacked layers directly, beyond the line about a "next universe up". I couldn't open the book, so what Chalmers says about nesting there is unchecked. [12]
- Kipping's abstract and one body paragraph disagree on which side of 50% the chance of base reality sits. I report both. [5]
- Several philosophy papers on nesting and simulation hierarchies sit behind a 403 error on the archive site and I couldn't read them.
- Torres's work on simulation shutdown is known to me only through how Greene and Turchin cite it. [6, 8]
- Schwitzgebel's page came with garbled quote marks, so I don't quote it. [13]
- Barrow's paper has no date in the copy I opened. 2007 comes from my earlier work on the Bostrom page, not from this copy. [11]
- No source I read puts a number on how deep a stack could go. Both "bounded" and "unbounded" rest on assumptions about the base world's physics. [2, 5, 6]
- Status for 2024 to 2026: the newest work I read is Harris (2024) and the 2025 version of Bostrom's FAQ. [2, 10] I found no new experiment and no paper that bounds the depth.
