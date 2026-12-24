---
id: opn-15
title: Can life-like complexity grow from simple computed rules, and can anyone measure it?
covers: [opn-15, opn-16]
updated: 2026-12-23
phenomenon: {rating: Contested, reason: "Self-copying programs really do appear from random code in several toy systems, so that part is Established. Whether any score can tell life or selection from non-life is Contested: calculations on minerals challenged a proposed cut-off, the theory's authors dispute that challenge, and the math is argued over."}
link: {rating: None, reason: "Easy replicators in toy code show that computation can make life-like things. They don't show that our world is computed, and nothing in these studies offers a test that would."}
art: {file: opn-15-hero.svg, alt: "On the left, rows of small squares in mixed colors, standing for random programs. An arrow leads to the right, where every row has the same pattern of colors, standing for copies of one program.", caption: "Start with random programs and let them run on each other. In some runs, one that copies itself fills the whole collection. A simplified diagram, not real code."}
sources:
  1: {title: "Computational Life: How Well-formed, Self-replicating Programs Emerge from Simple Interaction", who: "Blaise Agüera y Arcas and seven co-authors, arXiv", year: 2024, url: "https://arxiv.org/pdf/2406.19108", read: part}
  2: {title: "Lenia: Biology of Artificial Life", who: "Bert Wang-Chak Chan, arXiv", year: 2019, url: "https://arxiv.org/pdf/1812.05433", read: part}
  3: {title: "Lenia and Expanded Universe (abstract page)", who: "Bert Wang-Chak Chan, arXiv", year: 2020, url: "https://arxiv.org/abs/2005.03742", read: abstract}
  4: {title: "Assembly theory explains and quantifies selection and evolution", who: "Sharma, Czégel, Lachmann, Kempes, Walker and Cronin, Nature", year: 2023, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10567559/fullTextXML", read: part}
  5: {title: "Identifying molecules as biosignatures with assembly theory and mass spectrometry", who: "Marshall, Mathis, Carrick and others, Nature Communications", year: 2021, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8144626/fullTextXML", read: part}
  6: {title: "Molecular assembly indices of mineral heteropolyanions: some abiotic molecules are as complex as large biomolecules", who: "Hazen, Burns, Cleaves, Downs, Krivovichev and Wong, Journal of the Royal Society Interface", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10878807/fullTextXML", read: part}
  7: {title: "Assembly Theory: What It Does and What It Does Not Do", who: "Johannes Jaeger, Journal of Molecular Evolution", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10978598/fullTextXML", read: part}
  8: {title: "On the Salient Limitations of the Methods of Assembly Theory and their Classification of Molecular Biosignatures", who: "Uthamacumaran, Abrahão, Kiani and Zenil, arXiv", year: 2024, url: "https://arxiv.org/pdf/2210.00901", read: abstract}
  9: {title: "Assembly Theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution", who: "Abrahão, Hernández-Orozco, Kiani, Tegnér and Zenil, arXiv", year: 2024, url: "https://arxiv.org/pdf/2403.06629", read: abstract}
  10: {title: "Assembly theory and its relationship with computational complexity", who: "Kempes, Lachmann, Iannaccone, Fricke, Chowdhury, Walker and Cronin, npj Complexity", year: 2025, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12408342/fullTextXML", read: part}
  11: {title: "Investigating and Quantifying Molecular Complexity Using Assembly Theory and Spectroscopy", who: "Jirasek, Sharma, Bame, Mehr, Bell and others, ACS Central Science", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11117308/fullTextXML", read: abstract}
  12: {title: "Assembly theory", who: Wikipedia, url: "https://en.wikipedia.org/wiki/Assembly_theory", read: part}
  13: {title: "Will the assembly theory imbroglio do anything for evolution?", who: "Philip Ball, Chemistry World", year: 2023, url: "https://www.chemistryworld.com/opinion/will-the-assembly-theory-imbroglio-do-anything-for-evolution/4018232.article", read: part}
  14: {title: "A new theory linking evolution and physics has scientists baffled, but is it solving a problem that doesn't exist?", who: "The Conversation", year: 2023, url: "https://theconversation.com/a-new-theory-linking-evolution-and-physics-has-scientists-baffled-but-is-it-solving-a-problem-that-doesnt-exist-216639", read: part}
  15: {title: "Experimentally measured assembly indices are required to determine the threshold for life", who: "Walker, Mathis, Marshall and Cronin, Journal of the Royal Society Interface", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11576842/fullTextXML", read: part}
  16: {title: "Reply to 'Experimental measurement of assembly indices are required to determine the threshold for life'", who: "Hazen, Burns, Cleaves, Downs, Krivovichev and Wong, Journal of the Royal Society Interface", year: 2024, url: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11576840/fullTextXML", read: part}
---
## Hook

Fill a computer with random gibberish, let the pieces of gibberish run as programs on one another, and sometimes the whole collection ends up taken over by programs that make copies of themselves. Nobody writes those programs, and nobody tells the computer what to aim for.

Copying yourself is one of the things living creatures do. If it can appear out of noise, you might wonder whether a simple set of computer rules could grow something like life, and whether our own world could be running on such rules.

That raises a second puzzle. If complicated things can come from simple rules, how would you tell which ones came from life? Some chemists say you can put a number on it, and other scientists say the number doesn't work.

## A soup of random programs

A program is a list of instructions that a computer carries out one after another. In 2024 a team from Google and the University of Chicago, led by Blaise Agüera y Arcas, made a huge pool of programs that weren't written by anyone. [1] Each one was a string of 64 characters picked at random, and there were usually about 131,000 of them. [1] The authors call the pool a "soup." [1]

The programming language was an altered version of a tiny, awkward language called Brainfuck. [1] Out of 256 possible characters, only a handful are commands, and the rest do nothing when run. [1] So a random program is mostly junk.

The team made one change that matters a lot. In their version a program can copy characters around and overwrite its own text, as well as the text of a partner. [1]

The soup then runs in rounds. Two programs are picked at random, stuck end to end into one longer program, and run for a limited number of steps. [1] Then they're cut apart again and dropped back into the soup, often changed by what just happened. [1] Here is one of those meetings.

![Four steps in a row: two random programs are picked, joined end to end, run so that characters are copied and overwritten, then split and returned to the soup.](opn-15-meeting.svg "One meeting between two programs. This repeats over and over with random partners. A simplified diagram, not real code.")

Nothing in this setup rewards anything. No program gets a score, and none is removed for doing badly. [1] Now and then a random character is changed, a bit like a typo. [1]

## When copies take over

Most meetings scramble a few characters and lead nowhere. But suppose one program, by luck, ends up with instructions that write a copy of itself over its partner. Now there are two of it. When each of those meets a new partner there can be four, then eight.

![A grid of squares in random colors. One gold square appears, then two, then more, until gold squares fill the grid.](opn-15-takeover.svg "How a self-copying program can spread: each copy makes more copies. A simplified diagram, not measured data.")

A program that does this is called a self-replicator. The team didn't inspect all the programs by hand. They tracked a score for how much patterned structure the soup contained, which stays near zero for random noise and jumps when copies of the same strings fill the pool. [1]

They did 1,000 separate runs of 16,000 rounds each. In 40% of them the score made that jump, which the authors tie to stable self-replicators appearing. [1] The other 60% or so produced none in the time allowed. [1]

### Were the copiers there from the start?

With so many random programs, one of them might have been a copier by pure chance before anything ran. To check, the team did another 1,000 runs that stopped after only 128 rounds, long enough for a ready-made copier to spread. The score jumped in just 3 of them. [1]

For comparison, they slipped one hand-written copier into the soup and ran 128 rounds. It took over 22% of the time, so a lone copier is often destroyed before it can spread. [1]

![Three bars showing the share of runs that were taken over: 3 in 1,000 for a random start run for 128 rounds, 22% with one hand-written copier added and run for 128 rounds, and 40% for a random start run for 16,000 rounds.](opn-15-controls.svg "Copiers are rarely there at the start. Given many rounds, they often arise. Figures from the 2024 study.")

Typos aren't the explanation either. With the typos switched off, the takeover still happened about as often. [1] The authors conclude that copiers arise mostly because programs keep rewriting themselves and each other. [1]

## Other languages, and one that stayed lifeless

One language could be a fluke, so the team tried others. In a version of a language called Forth, almost every run changed state within 1,000 rounds. [1] That speed comes with a catch: in this version a single character is already enough to act as a crude copier. [1]

They also used the instructions of a real processor, the Z80, imitated in software, with tiny random programs of 16 characters placed on a grid where only neighbors meet. [1] Copiers appeared there too. [1] The early ones copied a couple of characters at a time, and later ones usually took over by using the chip's own command for copying a whole block. [1] This test matters because the chip's instructions weren't invented for the study.

Then there's SUBLEQ, a language with only one instruction. A person can write a copier in it, and if you drop one into the soup it often takes over. [1] Starting from random code, though, the soup stayed essentially random even after billions of program runs. [1] In the authors' words:

> "we were unable to catalyze the spontaneous emergence of self-replicators" [1]

Their best explanation is length. The shortest copier they managed to write in SUBLEQ was 60 characters, far longer than the first copiers seen elsewhere, so hitting one by chance is much less likely. [1] They expect length isn't the only factor. [1]

So the headline "self-replicators tend to arise" holds for most of the setups the team explored, not for every possible set of rules. [1]

## Is a self-copying program alive?

The authors use the rise and takeover of self-replicators as their line between "pre-life" and life. [1] That's a choice about definitions. A string of characters that copies itself is a long way from a bacterium, which also has to feed, repair itself and respond to its surroundings.

The bigger question is what happens next. Life on Earth went on to become far more complex. The paper reports signs of further change after copiers appear, but its authors call that evidence "anecdotal." [1] How much complexity such systems can reach, and whether their evolution would resemble nature's, they list as open questions. [1]

The idea of digital life is older than this study. Two earlier systems, Tierra and Avida, began with a copier that a person wrote. [1] A few other experiments had already seen copiers arise from random starts or typos. [1] What the 2024 team adds is evidence that programs rewriting one another is the main route in most of their setups. [1]

These are also worlds with rules picked by researchers. The ability for one program to write over another was built in from the start.

## Lenia: life-like shapes from one smooth rule

A different project gets something that looks far more like a creature. Picture a grid of tiny squares, like graph paper. Each square holds a number between 0 and 1, which you can think of as how bright it is.

Time moves in small steps. At each step every square looks at the squares around it, combines their values, and gets nudged a little brighter or darker depending on the total. [2] Every square follows the same rule. A system like this is called a cellular automaton, and this one, named Lenia, was built by Bert Chan in Hong Kong. [2]

![Three panels: a square in a grid with a ring of neighboring squares highlighted, the neighbors added into one total, and a choice where the square gets a little brighter or a little darker.](opn-15-lenia.svg "Lenia's rule for one square, repeated for every square at every time step. A simplified diagram.")

Run it and soft blobs can form that hold their shape and glide across the grid. Chan's paper, posted in 2018 and revised in 2019, reports more than 400 "species" in 18 families that resemble microscopic organisms, and describes them as fuzzy, resilient and adaptive. [2]

They didn't all pop out on their own. Some did emerge when the computer was started from random patches, but the main way new species were found was a person watching, picking promising shapes and adjusting them, much like breeding. [2]

The 2019 paper also says self-replication had "yet to be discovered" in Lenia. [2] In 2020 Chan reported it in an expanded version of the system, along with "virtual eukaryotes," shapes with inner parts that do different jobs, found with a partly automated search. [3]

So Lenia shows that one simple rule can support a rich variety of life-like forms. It doesn't show those forms arising and improving by themselves.

## Counting the steps it takes to build something

Soups and Lenia make life-like things inside a computer. Out in the real world, the problem runs the other way. If you find a complicated object, say a molecule in a sample from another planet, how can you tell whether something alive made it?

The chemist Lee Cronin proposed an answer in 2017, later developed with a team led by the astrobiologist Sara Walker. [12] Start with basic parts. Join two of them, then keep joining, and allow yourself to reuse anything you've already made. Count the fewest joins that get you to the finished object.

A word shows how it works. To build "abracadabra" from single letters, you can build "abra" one letter at a time, add "c," "a" and "d," and then attach the "abra" you already have in a single move. [12]

![The word abracadabra is built in seven numbered joins. In the last join, the block abra, made earlier, is reused in one move.](opn-15-steps.svg "Seven joins build an 11-letter word, because a finished block can be reused.")

That takes 7 joins. [12] Without reuse, 11 letters would need 10. This smallest number of joins is called the assembly index, and the whole framework is assembly theory. [4, 12] For molecules, the basic parts are chemical bonds, the links that hold atoms together. [5]

The index alone isn't enough. By luck, a random process could produce one very complicated thing once. [4] It's far harder for luck to produce the same complicated thing again and again. So the theory also counts copies. [4]

Think of LEGO. One small wall washed up on a beach might be an accident of tumbling bricks, but thousands of identical castles would tell you something was building them. The comparison has a limit: real chemical joins aren't all equally easy, and a simple count of joins doesn't capture that. [5]

A high index in many copies is meant to show that something is steering the outcome. [4, 5] The authors call that "selection," and they mean it more broadly than Darwin's natural selection. [4, 7]

## Trying it on real samples

In 2021 a team that included Cronin and Walker worked out the index for several million molecules. [5] Their model suggested that a molecule scoring 15 to 20 would form by chance only about once in 10 to the power 23 molecules, which is a 1 followed by 23 zeros. [5]

They also needed a way to read the score from a sample. A mass spectrometer is a machine that weighs molecules and can break them into pieces and weigh those too. The team found that molecules with a higher index tend to break into more distinct pieces, so counting the pieces gives an estimate. [5]

![Two molecules are broken apart. The one with a low assembly index gives few different pieces. The one with a high index gives many different pieces.](opn-15-pieces.svg "The instrument's clue: more different pieces suggests a higher index. A simplified diagram, not measured data.")

Then they tested mixtures. There were living sources such as bacteria, yeast and beer, non-living ones such as granite, limestone and lab-made chemical mixtures, and some samples whose origin was unknown at the time of analysis, including a meteorite. [5] They reported that it appears only samples from living things gave values above about 15. [5]

That became the proposed line: a molecule at 15 or higher, found in quantity, should be a sign of life. Living samples also contain many low-scoring molecules, so a low score doesn't rule life out. [5]

A 2024 study from Cronin's group reported that the index can also be estimated with two more laboratory methods, one using infrared light and one using magnetic fields (known as NMR), alongside mass spectrometry. [11] Being able to measure the score with an instrument is what its supporters say sets it apart from purely mathematical measures of complexity. [10, 11]

## A challenge from minerals

A rule that says "only life gets past 15" can be checked: look for something lifeless that gets past it. In 2024 Robert Hazen and colleagues did that with minerals. [6]

Some crystals grow from small, molecule-like clusters of atoms that form in water first. The team worked out the index of these clusters from their known structures. The values ran from 2 to as high as 21, with the top ones in two rare minerals, ewingite and ilmajokite. [6]

![A number line of assembly index from 0 to 25. A dashed line at 15 is labeled proposed line for life. A bar for mineral clusters runs from 2 to 21, past the line, with a note that a stricter count gives 18 at the top.](opn-15-scale.svg "Mineral clusters run from 2 to 21, past the proposed line at 15. Calculated by Hazen and colleagues; the theory's authors dispute the comparison.")

The team counted in two ways. A simpler method gave 21 for the top cluster, and a stricter one gave 18. [6] Either way it's above 15. They called a cut-off at 15 "an intriguing and testable concept," and concluded that the claim that only life can make such molecules is wrong. [6]

One of the two top minerals has a complication. Ewingite forms where earlier minerals react with oxygen, and Earth's oxygen comes largely from living things, so life arguably had an indirect hand in it. Ilmajokite forms only directly from molten or heat-altered rock, with no biological influence. [6]

### The theory's authors disagree

Walker, Cronin and two colleagues published an answer later in 2024. [15] The line at 15, they say, was never meant to apply to everything. It was found by experiment for carbon-based molecules, whose atoms are held together by shared electrons (covalent bonds), and which their instruments can measure. [15]

They also say a score worked out on paper isn't a measurement. Mineral clusters keep pairing up and changing in water, so it is probably impossible to count identical copies of one, and a count of copies is half of what the theory needs. [15] They expect minerals would need their own cut-off, if one can be measured at all. [15]

Hazen's team replied that the clusters are stable enough to be made in large numbers and studied in water, and that their bonds are largely covalent too. [16] They agreed that minerals could have a different maximum from the molecules Cronin's group studied, and that the question needs more study. [16]

Neither side reported instrument measurements of the mineral clusters. [15, 16] The calculations don't overturn what was measured on carbon-based molecules. They do leave open whether any single cut-off works for every kind of object.

## Is the score anything new?

The other fight is about the math. You've met file compression if you've ever made a zip file: the computer spots repeated chunks and stores each one once. That resembles the reuse trick in "abracadabra."

Hector Zenil, Felipe Abrahão and colleagues say the resemblance goes all the way. One of their papers argues that the assembly method is a kind of coding used by popular compression programs, and that it does no better than other simple ones. [8] A second argues it's fully equivalent to Shannon entropy, a standard measure of information from the 1940s, and that it can't explain selection or evolution. [9] The two papers share authors, and the group argues for measures of its own, so they're neither independent of each other nor neutral. [8, 9]

Cronin, Walker and colleagues replied in 2025. With worked examples and proofs, they argue that the index gives different answers from several well-known compression methods and is much harder to compute than they are. [10] They also grant that it falls in the same difficulty class as methods that search for the very best possible compression, while saying that this doesn't make the two ideas the same thing. [10] Their position on the critics' broader benchmark, the shortest possible description of an object (written K), is that "approximating K is not, and was never, the goal of AT." [10]

Biologists had their own complaints after the 2023 paper appeared in the journal Nature. [4] Philip Ball wrote in Chemistry World that "Evolutionary biologists in particular have expressed outrage," with some calling it a Trojan horse for creationism. [13] Bill Bateman, an evolutionary biologist, objected to its opening claim that scientists struggle to square evolution with physics: "I had no idea we scientists grappled with this." [14]

Johannes Jaeger, who also works on evolution, took a middle line. Jaeger judged that the theory has merit but is "not nearly as novel or revolutionary as claimed," and suggested that hype may explain some of the anger. [7] In Jaeger's account, it can detect that something beyond a system's basic rules is skewing the results, but it can't say what. [7] The cause might be evolution, or something as ordinary as some chemical reactions running much more easily than others. [7]

## The studies side by side

Each entry is an original study or argument. None of the sources reports an outside team repeating any of these results.

| Year | Who | What they did | What they found | Challenged? |
|---|---|---|---|---|
| 2019 | Chan [2] | Searched Lenia for stable shapes | Over 400 "species"; no self-replication | Extended by Chan in 2020 [3] |
| 2020 | Chan [3] | Searched an expanded Lenia | Self-replication and "virtual eukaryotes" | No challenge among these sources |
| 2021 | Marshall and others [5] | Scored molecules and tested samples | Only living samples appeared to pass about 15 | Its reach beyond organic molecules [6] |
| 2023 | Sharma and others [4] | Theory paper on measuring selection | Proposes combining the index with copy counts | Yes [7, 14] |
| 2024 | Agüera y Arcas and others [1] | Random program soups | Copiers in 40% of main runs; none in SUBLEQ | No challenge among these sources |
| 2024 | Hazen and others [6] | Scored mineral clusters | Up to 21 on paper, without life | Yes, by the theory's authors [15]; answered [16] |
| 2024 | Jirasek and others [11] | Estimated the index with instruments | Three methods give reliable estimates | No challenge among these sources |
| 2024 | Zenil's group [8, 9] | Compared the math with compression | No better than, or equivalent to, older measures | Yes, by the 2025 reply [10] |
| 2025 | Kempes and others [10] | Proofs and worked examples | The index differs from the compared measures | No later answer among these sources |

## What would settle the open questions

The gaps in the evidence point to some fairly clear next tests.

For the soups, an outside team could repeat the runs with languages chosen by someone else, to see how common life-friendly rules are. Much longer runs could show whether complexity keeps growing after copiers appear or levels off.

For the life score, Walker and colleagues hold that a number worked out on paper has to be confirmed by instrument measurement before it can test the line, and they doubt that can be done for these mineral clusters. [15] A broader exam, which none of these studies proposes, would give a lab a mixed set of samples from living and lifeless sources, chosen by skeptics to be hard, with the answers hidden until the scoring is done.

For the math, the question is practical as much as theoretical. If ordinary compression tools and the assembly index were run on the same blind set of samples, you could see whether one catches life that the other misses.

## Does any of this mean our world is computed?

Some things here are solid for the systems tested. Self-copying programs can arise from random code without anyone aiming for them, in several different programming setups, and they can fail to arise in another. [1] Simple rules like Lenia's can support strikingly life-like shapes. [2]

Other things are not. Nobody has shown that the soups keep building complexity the way life did. Whether the line at 15 means anything beyond the molecules it was measured on is disputed, [6, 15, 16] and whether the assembly index adds something new is still argued. [8, 9, 10]

The [simulation hypothesis](phl-1-bostrom-multiverse.md) is the idea that our world, including us, is a computer simulation run by someone else. The best case these results offer it is about cost. If some rules produce replicators without any design, someone simulating a world might not need to build each organism by hand. That makes one version of the idea a bit easier to imagine, though [what a whole universe would cost to run](opn-5-learned-worlds.md) is a separate problem.

Easier to imagine isn't the same as supported. Life-like copying in a computer is what you'd find whether or not our own world is simulated. The soups use rules chosen by people, not the laws of our physics, and SUBLEQ shows that being computed doesn't guarantee life will appear. [1]

You might hope the assembly index could catch a simulator, by finding things too complex for a world's basic rules to produce. It can't as things stand. A high score would at most say that something is skewing the outcome, and ordinary causes can do that. [7] None of these studies says what a simulated world would show that an unsimulated one wouldn't.

So these results tell us nothing about whether we're simulated. What you can fairly tell a friend is that copying can emerge from noise under the right rules, that nobody yet has a settled way to measure the difference between life's products and everything else, and that neither fact tells us what our world is made of. The separate idea that [physics itself is information](phy-10-digital-physics.md) has to be judged on its own evidence.

## Sources

Most of these papers were read in part, and several only as their summaries. The soup study, the Lenia papers and the critics' two math papers are posted on arXiv, a public archive where papers can appear without formal review.
