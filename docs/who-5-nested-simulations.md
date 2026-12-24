---
id: who-5
title: Could simulations sit inside simulations, and what happens if someone pulls the plug?
covers: [who-5, who-9]
updated: 2026-12-23
phenomenon: {rating: Speculation, reason: "Nobody has seen a nested simulation or a shutdown. Both are conclusions from an argument that is itself unproven, and the papers that treat them disagree on how deep nesting could go."}
link: {rating: Weak, reason: "Limits on computing power suggest that most simulated worlds would be ones that can't run simulations of their own, which fits our present position. A world that isn't simulated could look the same, and the odds that come out depend on the starting assumptions. A case can be made for None, since nesting supplies no evidence, but Weak stands because the computing-limit argument at least connects to our own position."}
art: {file: who-5-hero.svg, alt: "Three boxes nested inside one another: a real world, a simulated world inside it, and a second simulated world inside that. A cable runs from the outer world into the first simulation and ends in an unplugged plug.", caption: "A simulation inside a simulation, and the plug that someone outside could pull. A simplified diagram of the idea."}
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
  13: {title: "Let's Hope We're Not Living in a Simulation", who: Eric Schwitzgebel, year: 2023, url: "https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Simulation-230309.htm", read: part}
  16: {title: "Theological Implications of the Simulation Argument", who: Eric Steinhart, year: 2010, url: "https://curiousrealm.s3.us-east-2.amazonaws.com/vault/Theological%20Implications%20of%20the%20Simulation%20Argument.pdf", read: part}
---
## Hook

If a computer could hold a whole world, with people in it, those people might one day build computers and make worlds of their own. Their creations could do the same, and you'd have simulations stacked inside simulations like a set of nesting dolls.

The idea raises two unsettling questions. If there's a stack, where in it would we be? And since every world in it runs on somebody else's machine, what happens if the owner switches that machine off?

## A world inside a world

Start with the basic idea, called the simulation hypothesis: our world, including us, is a computer simulation run by someone else. In 2003 the philosopher Nick Bostrom put forward an argument about it. The argument is that at least one of three things is true: almost no civilizations like ours survive to become far more technologically advanced; almost none of the advanced ones run many simulations of their ancestors; or we are almost certainly living in a simulation. [1] The argument doesn't say which of the three is true, and [the page on it](phl-1-bostrom-multiverse.md) goes through it step by step.

Bostrom also noticed that simulations could be nested. Computers can already do a small version of this: one computer can imitate a second computer, which imitates a third. Bostrom pointed out that such "virtual machines" can in principle be stacked many times over. [1]

So if our descendants one day run simulations full of conscious people, we would have to suspect that whoever runs our world is simulated too, and perhaps their creators as well. "Reality may thus contain many levels," Bostrom wrote. [1]

It helps to name the ends of the stack. The world that isn't running on anyone's computer is usually called base reality, or the basement. A simulation it runs is one level down, a simulation inside that one is two levels down, and so on.

## Why each level has less to work with

A simulated computer isn't a second machine. When people inside a simulation run their computer, the work is really being done by the computer that runs their whole world. The philosopher Preston Greene put it this way: "any computation performed in a simulation must ultimately be supported by computation on the basement level". [6]

Picture the basement's computer as a fixed budget. At first nobody has spent any of it on simulations.

![A large box labeled base reality. Beside it, a bar showing the whole computing budget.](who-5-step-one.svg "Base reality, with one computer and a fixed amount of computing power. A simplified diagram.")

Now the basement runs ten simulated worlds on that computer. The astronomer David Kipping, who turned this picture into a mathematical model, pointed out that each of the ten can then have no more than a tenth of the budget. [5]

![The base reality box now holds ten simulated worlds. Beside it, the budget bar is cut into ten slices, one of them highlighted.](who-5-step-two.svg "Ten simulations share the budget, so each gets at most a tenth. The number ten is chosen for illustration.")

Suppose each of those runs ten of its own. Their share is at most a tenth of a tenth, or one hundredth. In fact it's less, because each parent also has to use part of its share to generate its own world. [5]

![Each of the ten simulated worlds now holds ten smaller ones. The highlighted tenth of the budget bar is cut again into ten thin slices.](who-5-step-three.svg "One level further down, each world gets at most a hundredth of the budget. A simplified diagram.")

The worlds further down don't have to stop working right away. They could be smaller, coarser and less detailed than the worlds above them. But if the basement's budget is finite, at some depth there isn't enough left to run a world whose people are conscious. [5] The philosopher Keith Harris draws the same conclusion: finite resources at the base mean a limit to the number of layers. [10]

The people running a simulation could also set the limit on purpose. Bostrom's online answers to common questions say simulators could stop a simulated civilization from using too much computing power, or end the simulation once it starts to, which wouldn't necessarily mean ending the individuals in it. [2]

This limit leans on an assumption, which is that the stack has a basement with a finite computer. The philosopher Eric Steinhart goes a step further than Bostrom here. Steinhart argues that if it's at all plausible that our universe is simulated from outside, it's equally plausible that the outer universe is simulated too, and so on for every universe after that, each with a more powerful computer, with no basement at all. [16] The claim is conditional on that first step, and it's an argument about what would be arbitrary, not an observation. [The page on simulation and religion](rel-26-simulation-religion.md) follows where Steinhart takes it.

## Where most of the worlds would be

Go back to the example with a basement, and count the worlds. There is one base reality, then ten simulations, then a hundred simulations inside those. If the stack stops there, 100 of the 110 simulated worlds are on the bottom level.

![A tree that grows in three stages: one base world at the top, then ten simulated worlds, then a hundred on the bottom row.](who-5-tree.svg "Each world that can runs ten more, so the last row holds most of them. The numbers are chosen for illustration.")

If every world above the bottom runs several of its own, the last generation is always bigger than all the others put together. In Kipping's model too, when the worlds that simulate run many simulations each, most realities end up in that last generation, which can't create conscious simulations of its own. [5]

Bostrom's answers reach a similar picture by the other route. If simulators cut off their simulations before they get expensive, one result may be that most civilizations are dead ends: simulated themselves, but never running real simulations of their own. The exception would be a basement universe that allows unlimited computing. [2]

We can't run a simulation with conscious people in it, so we look like one of those dead ends. [4, 5] It's tempting to count that as a clue that we're simulated. It isn't much of one, because a real world that never gets around to building such simulations would look exactly the same from where we stand.

## The puzzle of the bottom level

In August 2016 the physicist Sean Carroll was at a conference in Banff, Canada, where the philosopher David Chalmers was leading a table discussion on whether we live in a simulation. One of the younger people at the table raised the point about shrinking computing power, and Carroll wrote it up afterwards. [3]

Carroll set it against a popular version of the argument that says we probably are simulated. That version starts by saying that it's easy to imagine simulating civilizations, so it probably happens a lot. Simulated people then far outnumber unsimulated ones, and since we should assume we're typical, we're probably among the simulated. [3]

Now add that the stack has a bottom and that most observers are down there. The same reasoning leads somewhere odd:

> "We probably live in the lowest-level simulation, the one without an ability to perform effective simulations." [3]

The argument began by assuming that simulating a civilization is easy. It ends by saying that we're in a world where it can't be done. When a chain of reasoning contradicts its own starting point, one of its links has to be wrong. [3]

Carroll named two suspects. The starting assumption, that such simulations are easy to run, struck Carroll as questionable. The assumption that we're typical observers fared worse: Carroll called it more or less completely without justification when the group you're drawing from is very mixed and you already know something about your own situation. [3]

So the puzzle doesn't show that we live on the bottom level. It shows that this kind of counting can go wrong. Carroll also doubted that the point was new. [3]

## What nesting does to the odds

Kipping tried to put a number on the whole question. You begin with two possibilities. Either nobody ever runs simulations containing conscious beings, or somebody does. With no evidence either way, Kipping gave each a 50% starting chance. [4, 5]

In the first case there's only base reality, so you're certainly in it. In the second case there's one real world among many, and your chance of being in it is small. Using the tree above, it would be 1 in 111. [5]

Then you combine the two, giving each its half. The chance of being in base reality comes to half of 100% plus half of a tiny number, which is a little over 50%. [5]

![Two equal halves. In the left half, with no simulations, the whole area is shaded as base reality. In the right half, with simulations, only a thin sliver is base reality. Together the shaded part is just over half.](who-5-odds.svg "Kipping's sum, using the ten-and-a-hundred example. The half-and-half start is an assumption, and it largely decides the answer.")

The more simulations there are, the closer the answer gets to even, but it never tips past it. Kipping concluded that one half is the most generous probability the simulation idea can be given under these assumptions. [5] Kipping also checked what happens if you take into account that we haven't built such simulations, and got much the same result. [5]

The weak spot is the starting split. Bostrom, who agreed that the result doesn't conflict with the original argument, called the equal starting chances "rather shaky". [4] You could just as well give a third each to Bostrom's three options, or divide the possibilities some other way "and get any result one wishes". [4] An even split is a choice about what to assume, so the 50% isn't a measurement of anything.

Kipping's model has one dramatic feature. If we ever did create simulations with conscious beings, the possibility that nobody can do it would be ruled out. The odds would then swing to make it very probable that we're simulated too. [4, 5]

## Why someone might pull the plug

Every level of the stack depends on the levels above it. If a machine stops, the world it was running stops, and so does everything being simulated inside that world.

![A column of nested worlds. The plug is pulled on the first simulation, and it and the simulation inside it fade to empty dashed outlines.](who-5-plug.svg "Stopping one simulation also stops every simulation running inside it. A simplified diagram of the reasoning.")

One reason to do it is cost. In the same 2003 passage, Bostrom wrote that simulating even one very advanced civilization might be prohibitively expensive for the basement, and that "if so, then we should expect our simulation to be terminated when we are about to become posthuman", meaning about to reach that far more advanced stage. [1]

Nesting makes the bill worse. Greene pointed out that if every simulated computer ran a simulation containing another such computer, without end, the program would never finish. The ordinary fix for a program that loops forever or eats up all the memory is to shut it down. [6] A group led by Alexey Turchin, which listed possible reasons for ending a simulation, judged this overload to be the most probable one. [8]

Another reason has nothing to do with cost. Suppose a simulation is run to learn how a civilization like the simulators' own would have developed. Greene argued that once its people discover they're simulated, their history stops resembling the real one, the simulation loses its value, and the simulators might end it. [6] Turchin's group also expects many simulations to be ended once they've covered the period they were built to study, such as the arrival of very advanced AI. [8]

Would anyone inside notice? A sudden stop would leave nobody to report it. Turchin's group speculates that a slow one, with different machines switching off at different speeds, might look from inside as though parts of the world were ceasing to exist, maybe with the stars disappearing first. [8]

The philosopher Eric Schwitzgebel adds a related worry. If we're simulated, Schwitzgebel argues, we have good reason to doubt that there will be a tomorrow, partly because cost might favor simulations that are small or brief. [13]

All of these are descriptions of what a simulator could do. Nothing tells us whether there is one, what it would want or what its machine can afford.

## Is it dangerous to test whether we're simulated?

Some physicists have suggested experiments that might catch signs of a simulation, such as odd features in high-energy particles arriving from space. [6] [The page on tests](phy-12-tests.md) looks at what they could and couldn't find. Greene argued that such an experiment is risky: if it succeeds, it could be the very discovery that gets the simulation switched off. Greene calls the essay's conclusions provisional. [6]

Thinking about the question is a different matter, according to Greene. People in base reality would reason their way to the same thoughts, so philosophy doesn't make a simulated history differ from a real one. An experiment that could only succeed inside a simulation does. [6] Bostrom's answers agree, and say that if a test could give clear evidence, we should "probably not" run it, though one looks hard to design because simulators could fake the results. [2]

Greene applied similar reasoning to building simulations. If you go ahead and run one, that's a sign civilizations like yours do such things, including any that might be running you, and your new simulation adds to the load on their machine. Greene's simplified decision model recommends not building them. [6]

The philosophers David Braddon-Mitchell and Andrew Latham replied in 2022 with four arguments, each one meant for a reader who wasn't persuaded by the one before. [7] Simulators are as likely to be interested in worlds that run simulations as in real ones. Even if they only care about mimicking real worlds, the discovery would change little about ordinary events. Even if it did change things, a real world could also wrongly believe it had made the same discovery, and simulators might want to study that. [7]

The last argument is that there's little reason to expect a catastrophe, and that such a small chance can't justify holding back on grounds of precaution. Their conclusion: "if we do develop a simulation probe, then let's do it." [7]

The two sides disagree about what unknown beings would care about, and neither has any way to ask them.

## How to behave if the plug is real

Robin Hanson asked in 2001 what you should do if you might be simulated. One of the answers concerns shutdown. If simulations tend to be ended when enough of their inhabitants become confident that they're simulated, and you want to live long, you might want to prevent that. [9]

Hanson added a twist. If real history included plenty of people saying they were probably in a simulation, a simulated world should be able to hold a similar number, and having too few might even be a problem. [9] Other advice follows the same logic: be entertaining, since a simulation run for fun may be dropped when it gets dull. [9]

Every piece of this hangs on an "if" about the simulators' tastes. Bostrom's view is that Hanson's considerations may be sound as far as they go, but are quite weak and partly outweighed by others. [2] [The page on living in a simulation](who-8-living-in-one.md) takes up that question.

Simulators who fear for their own safety have something to think about too. Harris argued in 2024 that running a simulation risks starting a chain that ends in one too expensive to support, which could bring down worlds above it. A careful civilization therefore has a strong reason never to start. [10] If most civilizations decide that way, simulated worlds are rare and we're less likely to be in one. [10]

## Who has argued what

None of these is an experiment. Each is an argument or a model, listed by year.

| Year | Who | Kind of work | What they concluded |
|---|---|---|---|
| 2001 | Robin Hanson [9] | Essay | If you might be simulated, it may pay to be entertaining and not rock the boat |
| 2003 | Nick Bostrom [1] | Philosophical argument | There may be many levels, but the cost to the basement counts against it |
| 2010 | Eric Steinhart [16] | Philosophical argument | If our world is plausibly simulated, an endless series of outer worlds is just as plausible |
| 2016 | Sean Carroll [3] | Blog post on an audience member's point | Counting observers puts us on the bottom level, so a premise must be wrong |
| 2019 | Turchin and colleagues [8] | List of types and risks | Overload is the likeliest reason for a shutdown |
| 2020 | Preston Greene [6] | Decision theory | Building or testing for simulations carries a risk of termination |
| 2020 | David Kipping [5] | Mathematical model | Chance we're simulated is just under even at most |
| 2022 | Braddon-Mitchell and Latham [7] | Reply to Greene | The risk from testing is too small to stop us |
| 2024 | Keith Harris [10] | Philosophical argument | Fear of overload is a reason not to run simulations |

## What we can and can't say

The clearest result is a conditional one. If there's a basement with a finite computer, the stack can't go down forever, because every level draws on the same budget. [5, 6, 10] If worlds that can run simulations usually run several, most simulated worlds are near the bottom. [5]

How deep a stack could be is unknown. Nobody knows what a simulated world costs or what a basement computer could do, and Steinhart argues that if our world is plausibly simulated, there's no basement at all. [16] Our own level is unknown too, even granting that we're simulated. You might think that a lack of glitches puts us near the top, since deeper worlds have less power. Harris argues that it doesn't follow: there are so many more worlds further down that most of the glitch-free ones could still be there. [10]

Other signs have been proposed. The cosmologist John Barrow suggested that a simulated world might show occasional glitches and slow drifts in its constants of nature, as its makers patch and correct it. [11] That would be a sign of being simulated, not of how deep. No version of the stack here says how large a glitch or drift to expect, so finding none rules nothing out.

A shutdown is even harder to study. It would leave no one behind to record a result, and a world that carries on tells you only that nobody has stopped it yet.

For the simulation question itself, the link is weak. Nesting changes how you'd count worlds if simulations exist, but it supplies no evidence that any do. The fact that we resemble a bottom-level world also fits a world that was never simulated, and the headline odds come out of the assumptions that went in. The plug is a consequence of the hypothesis, so it can't count in its favor. What would change the picture is something none of these papers has: an observation that comes out differently in a simulated world than in a real one.

## Sources

Most of the papers were read in the parts cited here rather than from start to finish. The newest work used is from 2024, apart from Bostrom's answers in their 2025 version.
