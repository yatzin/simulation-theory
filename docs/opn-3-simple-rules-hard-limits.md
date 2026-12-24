---
id: opn-3
title: Do unknowable tiny programs and "least action" physics say anything about a computed world?
covers: [opn-3, opn-7]
updated: 2026-12-23
phenomenon: {rating: Established, reason: "Both are settled mathematics: the busy beaver numbers grow faster than any computable function, and action principles give the same equations as the usual local rules."}
link: {rating: None, reason: "They describe idealized machines and a way of writing physics. Neither needs a simulation, and neither gives a test for one."}
art: {file: opn-3-hero.svg, alt: "On the left, a card holding a few rules above a short tape of 0s and 1s. On the right, a thrown ball with three dashed imagined routes and one solid route between the same two points.", caption: "Two kinds of simple rule: a tiny program working on a tape, and a way of describing a ball's flight by comparing whole routes. A simplified diagram."}
sources:
  1: {title: "Determination of the fifth Busy Beaver value", who: "The bbchallenge Collaboration, arXiv", year: 2025, url: "https://arxiv.org/abs/2509.12337", read: abstract}
  2: {title: "Busy beaver", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Busy_beaver", read: part}
  3: {title: "Chaitin's constant", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Chaitin%27s_constant", read: part}
  4: {title: "Action principles", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Stationary-action_principle", read: part}
  5: {title: "Hamilton's principle", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Hamilton%27s_principle", read: part}
  6: {title: "Path-integral formulation", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Path_integral_formulation", read: part}
  7: {title: "With Fifth Busy Beaver, Researchers Approach Computation's Limits", who: "Ben Brubaker, Quanta Magazine", year: 2024, url: "https://www.quantamagazine.org/amateur-mathematicians-find-fifth-busy-beaver-turing-machine-20240702/", read: part}
  8: {title: "BusyBeaver(6) is really quite large", who: "Scott Aaronson, Shtetl-Optimized", year: 2025, url: "https://scottaaronson.blog/?p=8972", read: part}
  9: {title: "Variational integrator", who: "Wikipedia", url: "https://en.wikipedia.org/wiki/Variational_integrator", read: part}
  10: {title: "Richard P. Feynman, Nobel Lecture", who: "NobelPrize.org", year: 1965, url: "https://www.nobelprize.org/prizes/physics/1965/feynman/lecture/", read: part}
---
## Hook

A certain computer program just ten instructions long runs for exactly 47,176,870 steps and then stops, and proving that no program of its size that stops can run longer took a worldwide online team and software that checks mathematical proofs. [1, 7] Allow more instructions and the answers soon pass anything you could write down, and no method exists that can work them all out. [2]

Physics has its own surprise about simple rules. You can describe the flight of a thrown ball by comparing whole routes from start to finish and picking out a special one, almost as if the ball had shopped around. [4]

Both sound like clues that the world is a computation. Each turns out to say something precise, and it's worth knowing exactly what.

## A computer you could run with a pencil

In 1936 Alan Turing described an imaginary machine that captures what it means to compute something step by step. [7] It has a long strip of tape divided into squares, each holding a 0 or a 1. A "head" sits over one square at a time. The tape can go on as far as the machine needs, and at the start every square holds 0. [2]

The machine is always in one of a few modes, called states, which you can name A, B, C and so on. Its instructions say what to do for each state and each symbol: what to write, whether to move left or right, and which state to switch to. One special instruction is to stop, which computer scientists call halting. [2, 7]

A machine with two states therefore needs four instructions. Here is one such machine run from start to finish on a blank tape, using the table Wikipedia lists. [2]

![A table of four instructions above a run of seven rows. Each row shows six tape squares after a step, with the head's square outlined. The tape gradually fills with 1s, and the machine stops after step six with four 1s.](opn-3-machine.svg "A two-state machine run from a blank tape. It takes 6 steps, leaves four 1s, and stops.")

Nothing clever happens. The head shuffles back and forth, turning 0s into 1s, until it reads a 1 while in state B, and that instruction says stop.

Not every machine stops. A one-state machine told to move right whenever it reads a 0 will march along the blank tape forever, because every square it reaches holds another 0. [7]

## The contest to run the longest

In 1962 the mathematician Tibor Radó turned these machines into a game. Take all the machines with a given number of states, start each on a blank tape, throw out the ones that never stop, and find which of the rest runs longest. [2, 7] The winner is called a busy beaver, and the number of steps it takes is written S(n), where n is the number of states. [2]

With one state the answer is 1 step. [7] With two it's 6, the run you just saw. With three it's 21, and with four it's 107. [2, 7]

To settle one of these numbers you have to do two things. Timing a machine that does stop is straightforward: you run it and count. You also have to prove that every machine still running will never stop, and watching it can't do that, because it might stop on the very next step. [7]

Shen Lin and Radó settled the three-state case, publishing in 1965. They ran 82,944 essentially different machines for up to 21 steps, then analyzed the ones still going and showed that none of them would ever stop. [2] Allen Brady found the 107-step machine in 1966 and finished proving it was the winner in 1974. [7]

Five states resisted for decades. In 1983, more than 100 competitors met in Dortmund to hunt for the winner and fell short. [7] In 1989 Heiner Marxen and Jürgen Buntrock found a machine that ran for 47,176,870 steps, but nobody could prove that nothing beat it. [2, 7]

The proof came from an unusual group. Tristan Stérin, a graduate student, launched a website called the Busy Beaver Challenge in 2022, and it grew to more than 20 contributors around the world, most without traditional academic credentials. [7] There are nearly 17 trillion possible five-state machines, but the great majority differ only in ways that never matter. [7] The team's final proof lists 181,385,789 machines and decides for each one whether it halts. [1]

The proof was written for Coq, a program that checks every logical step of a mathematical proof. [1, 7] The team announced the result in July 2024, and their paper followed in September 2025. [1, 7] It describes the first new busy beaver value in over 40 years and the first ever to be formally verified in this way. [1]

## Why no program can work out every answer

You might think that with faster computers and more volunteers, the rest of the numbers will fall in turn. The obstacle is deeper than effort, and it starts with a question about stopping.

Could one program read the instructions of any machine and always say correctly whether it will ever stop? Turing proved that no such program can exist. This is the halting problem. [7] [How that proof works](agn-5-undecidable-physics.md) is a short and clever argument.

Now suppose someone handed you the true value of S(n). You could take any machine with n states, start it on a blank tape, run it for that many steps, and watch. If it stops, you know it halts. If it's still running, it has outlasted the longest runner that ever stops, so it never will. [2]

![A flow chart. Run any n-state machine for S(n) steps. If it stopped, it halts. If it is still running, it will never stop. A note says this would settle the halting problem, which is impossible.](opn-3-bound.svg "Why the busy beaver numbers are so hard: knowing them all would answer a question that can't be answered in general.")

A program that could calculate S(n) for every n would therefore solve the halting problem, so there isn't one. Mathematicians say the function is uncomputable. Radó proved something just as striking: S(n) eventually outgrows every function that any program can calculate. [2]

These numbers hold real mathematics. Goldbach's conjecture says that every even number from 4 upward is the sum of two primes, and nobody has proved it. You can build a machine that checks the even numbers one by one and stops only if it finds an exception. A 25-state version exists. If you knew S(25), you could run it that long and settle the conjecture, although that number is far too large ever to use. [2]

The limit is easy to overstate. It doesn't say that no program's behavior can ever be known. You sorted two machines above, and the five-state team sorted all of theirs. [1] What's impossible is a single method that works for every machine of every size.

## Where the known numbers end

Six states is where the hunt now stands. Nobody knows S(6), but people have found six-state machines that run for absurdly long times and then stop, and each one proves that S(6) is at least that large.

The scale needs a little notation. A "tower" of 2s such as 2 to the 2 to the 2 to the 2 is worked from the top down: it equals 65,536. The expression 2↑↑↑5 goes a level further. It's a tower of 2s whose height is itself the result of a tower of 2s that is 65,536 high.

In 2022 Pavel Kropitz showed that S(6) is bigger than a tower of 10s 15 levels high. In 2025 a contributor known as mxdys raised that to a tower ten million levels high, with a proof checked in Coq, and then, days later, past 2↑↑↑5. [8] These are floors, and the true value could be far above them. [2]

This chart shows the jump. Its vertical scale counts digits, more or less, so that the first five values fit on it.

![A line chart on a log scale. Dots for 1, 2, 3, 4 and 5 states read 1, 6, 21, 107 and 47,176,870 steps. An arrow at 6 states points off the top, labeled more than 2 up-up-up 5.](opn-3.svg "The most steps a halting machine with n states can run. The vertical scale is logarithmic: each equal rise multiplies the value. The six-state value is unknown, and the arrow marks a lower limit far off the chart.")

Size isn't even the main obstacle. In June 2024, mxdys and another contributor known as Racheline found a six-state machine, nicknamed Antihydra, that keeps applying a simple bit of arithmetic. [7] In effect it starts at 4, repeatedly takes one and a half times the number, rounds down and adds 2, and counts how many results are odd and how many even. It stops only if the odd ones ever reach twice the even ones. [2]

Nobody knows whether that ever happens. The puzzle resembles the Collatz conjecture, a famous unsolved problem about repeating a simple arithmetic rule, and it appears to need a real mathematical breakthrough. [7] Scott Aaronson, a computer scientist who has worked on busy beavers (and sits on Quanta Magazine's advisory board), told the magazine:

> "It's conceivable that this is the last busy beaver number that we will ever know" [7]

He was speaking of S(5). This is a judgment about how hard Antihydra looks. It hasn't been proved that S(6) can never be found.

Some larger machines are out of reach in a stronger sense. Mathematicians usually build their proofs on a standard set of starting assumptions called ZFC. In 2016 Adam Yedidia and Aaronson built a 7,910-state machine whose behavior those assumptions can't settle, provided certain stronger assumptions are consistent. Later work has cut the size to 745 states, and still smaller machines have been claimed. [2]

## A number nobody can compute

The mathematician Gregory Chaitin found a way to pack the whole halting problem into a single number. Picture writing a program by flipping a coin for each bit (each 0 or 1), in a programming language set up so the machine can tell where a program ends. Some of these random programs halt and others run forever. The chance of getting one that halts is a number between 0 and 1, called Omega. [3]

Omega is perfectly well defined, but there is no program that can produce its digits one after another without end. The reason is that its digits are extraordinarily informative. If someone gave you the first N bits, you could work out which programs up to N bits long halt, and that would settle questions like Goldbach's conjecture, as long as the program checking it was no longer than N bits. [3]

It also puts a ceiling on proof. For any consistent formal system of the usual kind, a set of starting assumptions and rules of deduction, there is a point after which it can't prove whether any further bit of Omega is a 0 or a 1. [3]

Omega's digits pass the tests for randomness, which tempts people to say the universe is random at bottom. That doesn't follow. Omega is a particular mathematical number, there is a different one for each way of encoding programs, and its definition says nothing about physics. [3]

## Physics written as one number for a whole route

School physics usually works moment by moment. A force acts on the ball now, so its speed changes a little, and then you repeat. There is a second way to get the same answer.

Fix where the ball starts and ends, and when. Then imagine any route between those two points, sensible or silly. For each route, add up a running score over the whole trip: at every instant, take the energy of motion minus the energy of height, and count it for that slice of time. The total is called the action. [4, 5]

Here is a case you can check. Throw a ball straight up and catch it at the same height 2 seconds later, ignoring air and taking gravity as 32 feet per second per second. Compare throws of the same smooth shape that reach different peak heights. The picture draws height against time, so each arch is one throw going up and coming down.

![Left: five arches showing height against time, peaking at 8, 12, 16, 20 and 24 feet. Right: their action scores, minus 256, minus 320, minus 341, minus 320 and minus 256, forming a valley with its lowest point at 16 feet.](opn-3-paths.svg "Five imagined throws and their action scores. The real throw, peaking at 16 feet, sits at the bottom of the valley. A worked example, not measured data: each score is the action divided by the ball's mass, in square feet per second.")

The 16-foot throw is the one the ball really makes, and its score sits at the bottom. Look at how flat the bottom is. Changing the peak from 16 feet to 15 or 17 moves the score by only about 1, while changing it from 8 to 9 moves it by about 20.

That flatness is the rule. The real route is one where small changes to the route barely change the total. Physicists say the action is "stationary" there. [4, 5] The five throws are only an illustration, since the rule compares the real route with every nearby route of any shape.

People call this the principle of least action, but "least" is not always right. The stationary point can also be a saddle, like the middle of a horse's saddle, which is lowest in one direction and highest in another. [4] For a planet on an oval orbit, going around one way or the other can give two routes with the same action, so neither is the single least. [4]

The method reaches a long way. It covers classical mechanics and is the basis for general relativity, quantum field theory and Richard Feynman's version of quantum mechanics. Friction is one of the main exceptions. [4]

It doesn't add a new fact about the ball, though. You can derive the ordinary moment-by-moment equations from it, [5] and as one source puts it:

> "The Newtonian and action-principle forms are equivalent" [4]

So it isn't evidence that nature has a purpose or a goal. The two descriptions predict the same flight, and one is sometimes much easier to calculate with. [4]

## Why it looks as if nature is choosing

A ball can't know the score of a route it hasn't taken. So how does the stationary route get singled out? Quantum theory offers an answer.

In Feynman's version, every possible route from start to finish contributes to the odds of the ball, or more realistically the electron, arriving there. Each contribution works like a small arrow whose direction is set by that route's action. To get the result you lay all the arrows end to end, and the longer the total, the better the odds. [4, 6] This is the same adding up of in-step and out-of-step waves that makes the stripes in the [double-slit experiment](phy-1-double-slit.md).

Near the stationary route, neighboring routes have nearly the same action, so their arrows point nearly the same way and add up to something long. Far from it, the action changes quickly from one route to the next. The arrows swing around, curl into circles and largely cancel. [4]

![Arrows laid end to end. They first curl in a tight spiral, then run nearly straight, then curl into a second spiral. The straight middle section supplies most of the total.](opn-3-arrows.svg "Why one route stands out. Routes near the classical one add up, and routes far from it mostly cancel. A simplified diagram with a few routes standing for endlessly many.")

For something as large as a real ball the arrows spin so fast that only routes very close to the stationary one count, and you see a single ordinary arc. [4, 6] Nothing looks ahead and nothing is picked in advance.

Whether a particle "really" travels every route is a matter of interpretation. The sum over routes gives the same results as the other ways of writing quantum theory. [6]

Paul Dirac saw in 1933 how this leads back to the stationary-action rule when the action is large, and Feynman developed the full method in 1948. [6] In his Nobel lecture Feynman tells how a visiting physicist showed him Dirac's paper, which said one quantum quantity was "analogous" to a classical one, and how working it through showed him that the link was far closer than an analogy. [10]

## The case that these point to a computed world

No study cited here tests whether the world is simulated. The case is an argument from resemblance, and in its strongest form it runs like this.

A very short set of rules can produce behavior that nobody can predict by any shortcut. A universe with compact "source code" could therefore hold facts its inhabitants can never compute, and the same wall would face anyone inside trying to predict or probe whatever is running it.

Physics, meanwhile, fits into a remarkably compact form. One kind of principle underlies much of it, [4] as you might expect if something short were generating everything.

That principle is also useful for computing. A variational integrator is a type of simulation software built by cutting time into short steps, approximating the action over each, and requiring the total to be stationary. It's good at preserving quantities such as momentum. [9] So programmers really do run physics through the action.

## The case against

The busy beaver results are about an idealized machine with a tape that never runs out. [2] Proving things about it tells you what rules can do in principle. It doesn't show that our universe contains anything like that machine, though there are [questions about idealized physical systems that no program can answer](agn-5-undecidable-physics.md).

More basically, a limit that holds whether or not someone is running the world can't tell the two apart. If physics is a set of computable rules, these limits apply to it whether it was programmed or simply is that way. A compact set of laws is just as much what an unsimulated, law-governed universe would have.

The action principle is another way of writing equations we already had. [5] The "optimizing" that sounds like a solver at work isn't a search: in the quantum account it comes from arrows adding and canceling. [4, 6] And software using the action shows that the principle helps programmers, which is different from showing that nature uses it as a program. [9]

For these reasons the link to the simulation hypothesis, the idea that our world is a computer simulation run by someone else, rates as none. A simulator could be built to fit either fact, but it could be built to fit almost anything, and a possibility of that kind isn't evidence.

## How you could try to find a difference

For the idea to be testable, some version of it has to predict an observation that plain physics doesn't. None of the work cited here proposes such a test, so these are only suggestions.

One would be to find a physical measurement whose outcome depends on whether a particular program halts, and then carry it out. The catch is that a real system has limited size and time, while the mathematical results assume there's no limit.

Another would be a version of "least action as a solver" that predicts something ordinary mechanics doesn't. In classical physics there is no room for one, since the two give the same equations.

Solving Antihydra would be a real advance in mathematics, but it wouldn't test anything about a simulator. The proof would come out the same in a simulated world and an unsimulated one. Searches for signs of a simulation have to look elsewhere, for example at [proposed physical tests](phy-12-tests.md).

## The main results, by year

| Year | Who | What they did | What they found |
|---|---|---|---|
| 1933 | Dirac [6] | Carried the action into quantum theory | For large actions, routes near the stationary one dominate |
| 1948 | Feynman [6] | Completed the sum over routes | The full method, which recovers classical stationary action |
| 1962 | Radó [2] | Defined the busy beaver game (original proof) | S(n) outgrows every computable function |
| 1965 | Lin and Radó [2] | Ran and analyzed all three-state machines (original) | S(3) = 21 |
| 1974 | Brady [7] | Proved his 1966 four-state machine was the winner (original) | S(4) = 107 |
| 1989 | Marxen and Buntrock [2, 7] | Searched five-state machines; Buntrock reproduced Marxen's find | A 47,176,870-step machine, not yet proved to be the winner |
| 2016 | Yedidia and Aaronson [2] | Built a 7,910-state machine | ZFC can't settle its behavior, under stated assumptions |
| 2022 | Kropitz [8] | Found a long-running six-state machine | S(6) above a tower of 15 tens (a floor, not the value) |
| 2024 to 2025 | bbchallenge team [1, 7] | Decided every five-state machine, checked in Coq | S(5) = 47,176,870 |
| 2025 | mxdys [8] | Found longer-running six-state machines | S(6) above 2↑↑↑5 (a floor, not the value) |

## What's settled and what isn't

The mathematics is settled. No program can calculate the busy beaver numbers in general, the first five values are known, and Omega can't be computed. Action principles give the same predictions as the ordinary equations of motion, and the quantum sum over routes explains why the classical route stands out.

The open questions are real but they're mathematical: how large S(6) is, whether Antihydra ever stops, and whether anyone will ever know. How to picture the quantum routes is a question of interpretation.

The simulation connection is the weakest part. These results do support one modest, conditional statement: if our world runs on short rules, we shouldn't assume that everything about it can be predicted by a shortcut. That would be true with a simulator or without one, so it gives no help in deciding between them.

## Sources

The busy beaver paper was read only as its abstract, so its method is reported no further than the abstract states. The Wikipedia pages are summaries rather than the original papers by Radó, Chaitin or Dirac. The cited works are about mathematics and physics, and the case about simulation weighed here is not one they put forward.
