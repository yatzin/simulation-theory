---
id: agn-2
title: Could any computer simulate the whole universe?
covers: [agn-2, agn-3, agn-8]
updated: 2026-12-23
phenomenon: {rating: Contested, reason: "Lloyd's count of what the universe holds is standard-physics arithmetic. The claim that classical computers can't handle quantum systems is, in Preskill's words, widely believed but unproven."}
link: {rating: None, reason: "These papers say what certain host computers would need. They don't show that any host exists, and the limits they set don't reach every kind of host."}
art: {file: agn-2-hero.svg, alt: "A large box labeled our universe, full of dots, with a small box inside it labeled a computer built inside it, asking whether it can copy everything. Outside stands a dashed box labeled a computer outside, maybe with different physics, with a question mark.", caption: "Two different questions: whether a computer inside the universe could copy it, and whether a computer outside it could."}
sources:
  1: {title: "Computational capacity of the universe", who: "Seth Lloyd, Physical Review Letters (arXiv v1 read)", year: 2002, url: "https://arxiv.org/pdf/quant-ph/0110141", read: part}
  2: {title: "Ultimate physical limits to computation (abstract page)", who: "Seth Lloyd, Nature", year: 2000, url: "https://arxiv.org/abs/quant-ph/9908043", read: abstract}
  3: {title: "Computational complexity and fundamental limitations to fermionic quantum Monte Carlo simulations (abstract page)", who: "Matthias Troyer and Uwe-Jens Wiese, Physical Review Letters", year: 2005, url: "https://arxiv.org/abs/cond-mat/0408370", read: abstract}
  4: {title: "Quantized gravitational responses and the sign problem (arXiv version)", who: "Zohar Ringel and Dmitry Kovrizhin", year: 2017, url: "https://arxiv.org/pdf/1704.03880", read: part}
  5: {title: "Quantized gravitational responses, the sign problem, and quantum complexity (journal version, Europe PMC full-text feed)", who: "Zohar Ringel and Dmitry Kovrizhin, Science Advances", year: 2017, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5617380/fullTextXML", read: abstract}
  6: {title: "Quantum computing and the entanglement frontier", who: "John Preskill, rapporteur talk at the 25th Solvay Conference", year: 2012, url: "https://arxiv.org/pdf/1203.5813", read: part}
  7: {title: "Astrophysical constraints on the simulation hypothesis for this Universe: why it is (nearly) impossible that we live in a simulation", who: "Franco Vazza, Frontiers in Physics (arXiv version read)", year: 2025, url: "https://arxiv.org/pdf/2504.08461", read: part}
  8: {title: "Because you asked: the Simulation Hypothesis has not been falsified; remains unfalsifiable", who: "Scott Aaronson, Shtetl-Optimized blog", year: 2017, url: "https://www.scottaaronson.com/blog/?p=3482", read: part}
  9: {title: "Numerical sign problem", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Numerical_sign_problem", read: part}
  10: {title: "Quantum supremacy", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Quantum_supremacy", read: part}
  11: {title: "Programming the Universe", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Programming_the_Universe", read: part}
  12: {title: "Seth Lloyd", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Seth_Lloyd", read: part}
  13: {title: "Are you living in a computer simulation?", who: "Nick Bostrom, Philosophical Quarterly (author's copy)", year: 2003, url: "https://simulation-argument.com/simulation.pdf", read: part}
---
## Hook

In 2002 a physicist at MIT worked out the most computing the entire universe could have done since the big bang. The answer is a number so large that it seems to settle whether anyone could run a universe like ours on a computer.

It settles less than you'd think. It depends on where that computer is, what kind of computer it is, and how much of the universe it has to get right.

## What a full copy would have to do

The simulation hypothesis is the idea that our world, including us, is a computer simulation run by someone else. Whatever that computer is like, running a world takes two things. It has to remember the state of everything in it, and it has to keep updating that memory as things change.

Memory is counted in bits. One bit is a single switch that's either on or off. Two switches can be set four ways and three switches eight ways, so the more distinct arrangements a thing can be in, the more bits it takes to say which one it's in.

The work of updating is counted in operations. An operation is one elementary step, such as flipping one of those switches.

So the price of a universe comes down to two numbers: how many bits, and how many operations. You might think nobody could estimate them. Seth Lloyd, a professor of mechanical engineering at MIT known for designs for quantum computers, did it from basic physics. [1, 12]

## How physics puts a ceiling on computing

Lloyd starts from the fact that information always lives in something physical, such as an atom or a particle of light. [1] That means the laws of physics limit how much any object can remember and how fast it can change.

The first limit is on speed, and it comes from energy. Changing a system from one state to a clearly different one takes a minimum time, and more energy makes that time shorter. A theorem by Margolus and Levitin turns this into a ceiling: the number of operations per second can't exceed about twice the system's energy divided by pi times Planck's constant, a tiny number that sets the scale of quantum effects. [1]

The second limit is on memory, and it comes from entropy. Entropy is a physicist's measure of how many distinct arrangements a system could be in, given its size and energy. As with the switches, that count fixes how many bits the system can hold. [1]

Lloyd had first applied limits like these to an imagined "ultimate laptop" weighing one kilogram and filling one liter. [2] Then he applied them to everything. [1]

To do that he used the standard big-bang model, which gives the age of the universe and how much matter is in the part we could ever have received signals from. The matter's energy sets how many operations per second are possible, and the age says for how long. The result is that the universe can have performed no more than about 10¹²⁰ operations since it began. [1]

The notation 10¹²⁰ means a 1 followed by 120 zeros. For memory, the matter in the universe could register about 10⁹⁰ bits, and doing so would use every property of every particle. [1]

Gravity may offer more room. A principle from theoretical physics called the holographic principle limits the information in a region by the area of its surface, and applied to the universe it gives about 10¹²⁰ bits. [1] Lloyd notes that a firm account of this needs a theory of quantum gravity, which doesn't exist yet. [1] The [holographic principle](phy-6-holographic-principle.md) has its own story.

These are rough figures. Lloyd deliberately ignores small factors that could shift a result by about a power of ten. [1] At this size, that changes nothing that follows.

## Why a computer inside the universe can't hold a copy

Lloyd says his two numbers can be read three ways. [1] The first is as a cap: even if all the matter in the universe were organized into one computer, it couldn't store more bits or perform more operations than this. [1] The second is as a price: a quantum computer that directly simulates the universe needs at least this many bits and operations. [1] The third, that the universe is itself performing this computation, he calls more controversial. [1]

Put the first two together. A full, direct copy of the universe needs at least as much as the whole universe has, and any computer built inside the universe is only a small part of it. It's like trying to draw a full-size, completely detailed map of a country on a desk inside that country. The comparison stops working if the map is allowed to be rough, or if the desk is in some other country.

Our own machines show how far short we are. Lloyd estimated that all the computers humans had built performed no more than about 10³¹ operations in the two years before he wrote, and about twice that in all of history, "erring on the high side". [1] The picture compares that with the universe's ceiling.

![Two bars on a scale where each step is ten times more. The bar for all human computers over two years reaches 10 to the 31. The bar for the universe's ceiling reaches 10 to the 120.](agn-2-ops.svg "Lloyd's two figures. Because each step to the right multiplies by ten, the short-looking gap is a factor of 10 to the 89.")

In 2025 the astrophysicist Franco Vazza asked a related question about energy. Erasing or writing information has a minimum cost in energy, and Vazza used that to price a simulation of the visible universe. He got about 3.5 x 10¹²⁴ bits, which would take about 8.9 x 10¹⁰⁸ ergs (a small unit of energy) just to set up. [7] The visible universe contains about 2.7 x 10⁷⁸ ergs, so the setup alone would need roughly 3 x 10³⁰ times all the energy there is. [7]

Vazza's work isn't a fully separate check on Lloyd's, since it draws on Lloyd's calculations of how fast a computer can possibly run. [7] His choice of what to price has been disputed too, by people who argue that a simulator would only need [a much cheaper universe](opn-5-learned-worlds.md).

The conclusion applies to a host that shares our physics. Vazza says so himself: it may be impossible for a universe "sharing the same properties", while "universes with very different physical properties" could manage it. [7] A computer outside our universe, running on other laws, isn't bound by any of these numbers. Nothing tells us whether such a place exists.

## Why quantum systems are a second problem

Size isn't the only difficulty. The world runs on quantum physics, and quantum systems are unusually awkward for ordinary computers, which physicists call classical computers.

A quantum particle can be in a combination of possibilities at once. Take particles that each have two options, like a switch that can be on, off, or a blend. For a group of them, quantum physics doesn't let you describe each one separately. In general you need a number for every possible arrangement of the whole group, and the list doubles with each particle added.

![Rows of cells for one to five particles. The number of cells doubles from 2 to 4, 8, 16 and 32.](agn-2-doubling.svg "Writing down a general quantum state takes a list that doubles with every particle. This doubling is called exponential growth.")

At 60 particles the list has about a billion billion entries. When particles are linked so that the information sits in the relationships between them and can't be read from any one alone, they're called entangled. The physicist John Preskill compares a highly entangled state to a book whose individual pages tell you almost nothing, because the content is in how the pages relate. [6]

A long list doesn't prove the job is hard, because there might be a clever shortcut. Sometimes there is. Systems with only a little entanglement can be simulated efficiently on an ordinary computer, and so can certain special kinds of particle system. [6] Preskill also points out that most of the states on that enormous list could never be produced in nature. [6]

Still, physicists expect that for highly entangled systems in general no shortcut exists. Preskill's words for this are that it is "widely believed but unproven". [6] He points to complex molecules and certain materials, where there are questions our mathematics can't answer "yet Nature provides answers", and asks whether that's because the problems are hard for classical computers or because we haven't been clever enough. [6]

Cleverness does keep turning up. In 2019 Google said its 53-qubit quantum processor (a qubit is the quantum version of a bit) had finished in 200 seconds a task that would take a supercomputer about 10,000 years. [10] IBM, a competitor, replied that with a better method its supercomputer could do it in two and a half days. [10] In 2024 Google's own team estimated that improved classical methods would need about six seconds on a newer machine called Frontier. [10] That was one particular task, and other quantum computing claims have followed it, but it shows how an estimate of "practically impossible" can shrink.

## What a quantum computer would change

The natural way around the doubling list is to use a machine that is itself quantum. A quantum computer doesn't write the list out. Its own parts are in combinations and entangled, so it can behave like the system it's copying.

Lloyd wrote that quantum computers can simulate any physical system whose parts interact locally (each with its neighbors), using as many building blocks as the original has and a number of operations that grows in step with the time simulated. [1] No doubling list appears.

Whether that covers our whole universe depends on gravity, for which there's no finished quantum theory. Lloyd called the existing results "a strong indication" that it can be simulated too, and Preskill wrote that quantum gravity "may be governed by a local Hamiltonian" (a description built from local interactions) and so allow efficient simulation. [1, 6] Both are expectations.

A quantum host removes the doubling, and nothing else. It still needs at least as many bits and operations as Lloyd counted if it copies everything, and Vazza argues that his information limits hold whatever technique is used. [1, 7] So a quantum computer inside our universe is still too small.

Some readers take all this as a hint: our universe behaves like a quantum computer, so perhaps it is running on one. Lloyd's 2006 book *Programming the Universe* proposes that the universe is a quantum computer and could be fully simulated by one, once there's a theory of quantum gravity. [11] That doesn't make us simulated. A system that processes information can be a natural one, and Lloyd's paper says the universe "is certainly not a digital computer running Linux or Windows". [1] Whether physics is [made of information](phy-10-digital-physics.md) is a separate dispute.

## The sign problem, where one shortcut breaks

One classical shortcut has been studied closely. It's called quantum Monte Carlo, and it works a bit like an opinion poll. Instead of adding up every one of an astronomical number of arrangements, the computer picks a random sample, favoring the arrangements that count for more.

This works when each arrangement has a positive weight, which can be treated like a probability. For many quantum systems some weights come out negative, or as complex numbers (numbers involving the square root of minus one). [4, 9] Quantum possibilities can cancel each other, much as waves do in the [double-slit experiment](phy-1-double-slit.md), and a probability can't.

The sampled terms then largely cancel, and the answer is the small amount left over. The picture shows why that's a disaster for a method that works by estimating.

![A long bar of positive terms totaling 1,000 and an almost equally long bar of negative terms totaling 998 leave an answer of 2, smaller than the error in either total.](agn-2-sign.svg "The sign problem: the answer is the tiny difference between two large totals, so a small error in either one swamps it.")

To get the difference right, each total has to be computed to very high precision. [9] This is called the sign problem, and it blocks important calculations about materials, atomic nuclei and dense matter. It's one of the major unsolved problems in the physics of many particles. [9]

Could someone find a general cure? In 2005 Matthias Troyer and Uwe-Jens Wiese answered for one large family of particles, the fermions, which includes electrons. [3] For these, the computing time can grow exponentially with the number of particles. [3]

Troyer and Wiese proved the sign problem "NP-hard". [3] NP is a large class of puzzles where a proposed answer is quick to check. For the hardest of them, nobody knows a quick way to find the answer. A cure that worked for every fermion system would also crack every puzzle in that class quickly, so they concluded that such a cure is "almost certainly unattainable". [3] Cures for particular cases are still possible. [9]

Fermions have a built-in source of minus signs: swapping two of them flips the sign of their quantum description. [9] The other family, bosons, which includes particles of light, has no such flip. In 2017 Zohar Ringel and Dmitry Kovrizhin asked whether bosons could still get stuck. [4]

They argued that some can. Certain exotic states of matter, confined to thin layers, carry heat sideways in fixed steps when one side is warmer than the other. Physicists call this a quantized gravitational response. Ringel and Kovrizhin argued that in such systems no rewriting of the problem that only mixes nearby parts can get rid of the negative weights. [4, 5]

## Did 2017 prove we aren't in a simulation?

The Ringel and Kovrizhin paper produced a wave of articles. One was headlined "Researchers claim to have found proof we are NOT living in a simulation". [8] The paper itself says something much narrower, and neither version of it mentions a simulated universe. [4, 5] Its summary puts the big question this way:

> The answer to the question—whether there is a fundamental obstruction to such a sign-free representation in generic quantum systems—remains unclear. [5]

The computer scientist Scott Aaronson, who studies the theory of what computers can and can't do, wrote that to get from the paper to the headline you would have to cross four gaps, and that any one of them is fatal. [8]

The first is that the paper is about one family of methods, and within it only rewritings that mix nearby parts. [8] The authors say they don't address other approaches. [4] A method that failed doesn't show that every method fails.

The second is that nobody can yet prove quantum systems are hard for classical computers at all. Aaronson says there's no hope of an unconditional proof until a famous open problem about kinds of computation (known as P versus PSPACE) is solved. [8] The authors themselves wrote that establishing an obstacle to classical simulation "is a rather ill-defined task". [4] Aaronson's answer is that it's well defined, only extremely hard. [8]

The third gap is the one many readers spot first. Even with such a proof, the host could use a quantum computer. [8]

The fourth is that even a classical host could simply take longer. Exponentially more work means a very long wait on the host's clock, which needn't be our clock. Aaronson imagines a being spending a trillion years to produce one second as we experience it. [8]

## What if the host only computes what gets noticed?

All the large numbers so far assume the computer follows everything, everywhere, in full detail. The best-known case for taking the simulation idea seriously never assumed that.

Nick Bostrom's [simulation argument](phl-1-bostrom-multiverse.md) of 2003 says that at least one of three things is true: almost no civilizations like ours reach a far more advanced stage; almost none that do run many simulations of their ancestors; or we are almost certainly living in one. [13] It doesn't claim we are simulated. On cost, Bostrom granted the point about the full version:

> Simulating the entire universe down to the quantum level is obviously infeasible, unless radically new physics is discovered. [13]

His proposal was that a simulator needs only enough detail that the people inside don't notice anything wrong. The inside of the Earth could be left out, distant galaxies could be roughly sketched, and microscopic detail could be filled in when someone is about to look. [13] On that basis he guessed that simulating all of human history would take somewhere around 10³³ to 10³⁶ operations, mostly spent on the human brains. [13] That is nowhere near 10¹²⁰.

The saving depends on an assumption, that keeping the surroundings convincing is cheap compared with the brains. [13] Every measurement anyone makes would have to agree with every other, including with records of the distant past, and Bostrom's estimate doesn't work out from physics what that bookkeeping costs. Vazza did price a low-detail Earth, detailed only finely enough to stay consistent with the high-energy neutrinos we observe, and concluded it was still impossible for a host with our physics. [7] The two disagree about what has to be computed, which is why their answers are so far apart.

Bostrom noted one exception to his shortcut: devices we deliberately build so that unobserved microscopic events produce results we can check. His example was an ordinary computer, which the simulator might have to follow component by component. [13] He didn't think that was a problem, since our computing power is tiny by the standards of the civilization he imagined. [13] A large working quantum computer would be a far more demanding device of this kind. Whether building one would strain a host depends on what the host is, and no one knows that.

"What gets noticed" also needs care. In quantum physics, a measurement is any physical interaction that leaves a record, and it doesn't require a person looking, as the [double-slit experiment](phy-1-double-slit.md) shows. A shortcut tied to human attention and one tied to physical records are different proposals with different costs.

## The main studies in order

None of these is an experiment on a simulation. They're calculations, proofs, arguments and computing results.

| Who | Year | What they did | What they found |
|---|---|---|---|
| Lloyd [2] | 2000 | Calculated the limits on an "ultimate laptop" | Physics caps speed and memory |
| Lloyd [1] | 2002 | Applied those limits to the universe | At most about 10¹²⁰ operations on 10⁹⁰ bits |
| Bostrom [13] | 2003 | Argued about simulated minds and estimated their cost | A rough, observer-focused history needs about 10³³ to 10³⁶ operations |
| Troyer and Wiese [3] | 2005 | Mathematical proof about quantum Monte Carlo | A general cure for the fermion sign problem is very unlikely |
| Preskill [6] | 2012 | Reviewed quantum and classical computing | Classical hardness is widely believed, unproven |
| Ringel and Kovrizhin [4, 5] | 2017 | Physics argument about certain boson systems | One family of methods can't avoid negative weights there |
| Google and IBM [10] | 2019 to 2024 | Quantum processor run and classical replies | Estimated classical time fell from 10,000 years to seconds |
| Vazza [7] | 2025 | Priced simulations in information and energy | Out of reach for a host with our physics |

## What this settles and what it leaves open

A computer built inside a universe like ours can't hold a full, direct copy of it. That follows from standard physics, within the rough precision of the estimates. [1]

The claim that ordinary computers can't efficiently follow complex quantum systems is weaker. It's widely believed and unproven. [6] The proofs and arguments about the sign problem show where particular methods break down, not what nature or every computer can do. [3, 4]

How far each obstacle reaches depends on which host you imagine.

| Imagined host | Lloyd's size limits | The quantum difficulty |
|---|---|---|
| Classical computer with our physics | Rules out a full copy from inside | Probably a severe further obstacle |
| Quantum computer with our physics | Still rules out a full copy from inside | Largely removed, if gravity behaves as expected |
| A computer with different physics | Don't apply | Unknown |
| Any host computing only part of the detail | Don't say what it would need | Unknown |

Some of the open questions could be worked on. Lloyd said the overhead of simulating the known particles on a quantum computer could be studied with existing techniques, while gravity has to wait for a theory. [1] Someone could also take his method and count what it takes to keep only the things observers can measure consistent. None of the work above does that calculation from physics.

As evidence about whether we're simulated, all of this counts for nothing in either direction. These results say what certain hosts would need. They don't show that any host exists, and each version they rule out leaves others that predict nothing different from ordinary physics. A possibility that survives isn't thereby supported.

## Sources

Most of these sources were read in part, and two papers, including Troyer and Wiese's proof, only as summaries. Lloyd's figures come from the preprint version of his paper, and the Google and IBM estimates come from Wikipedia rather than the original announcements.
