# phy-11 notes: Did a physicist find computer code inside the equations of physics?

## Editorial change summary
The original opened with "No", gave the verdict before explaining anything, and assumed the reader knew what a code, supersymmetry, an adinkra and "doubly even" were. The new order is: how a code repairs a message, the diagrams, the folding that produces the code, the theorem, whether that is "computer code", Gates's Matrix question, the separate holographic result, a paper table, tests, conclusion. Added a worked repair example, a walk-through of the four-color fold, and an animated series of pictures. New opening picture (the old one, `phy-11.svg`, is no longer used). Self-dual, evidence for and against, misconceptions and history are woven into the sections.

## Research and accuracy flags
- "One-to-one" match: the 2011 paper proves it between doubly even codes and colored adinkra shapes (chromotopologies). Whether codes up to column relabeling classify the uncolored shapes is left open there, and source 16 calls completeness "still unproven". The original said "adinkra shapes" without the distinction. The abstract itself says "topology", and the article quotes it. A specialist could confirm the wording.
- The theorem is about one-dimensional (time only) supersymmetry. The original didn't say so. Now stated in the article.
- "Hamming [7,3] code": the paper's name for e7. The textbook Hamming code is [7,4] and is not doubly even; e7 is its even-weight part (general coding knowledge, not from a cited source). The article says "a seven-bit Hamming code". The original's "They are the codes Hamming and Golay worked on" overstated this: the 2011 paper doesn't mention Golay.
- Extended Golay code qualifying: an inference from the theorem plus the word weights in source 19 (all divisible by four). Not stated in the paper.
- Source 3 says the adinkra codes are "doubly even self-dual"; source 1 shows self-duality is possible only for maximal codes at N divisible by 8. The article says so.
- Space.com paraphrases part of Gates's "extremely unlikely" remark; only those two words are quoted from it. It sits oddly with the 1 percent estimate in the same report. Watching the debate video would settle what was meant.
- Phenomenon rating: "Established" covers the adinkra theorem well. The holographic-code claim is a proposal about AdS/CFT with toy models, weaker than a theorem about our world. The reason text also reads awkwardly (its last clause mixes the two results). Title and ratings unchanged.
- Supersymmetry status now rests on a Wikipedia page (new source 26). A review from the Particle Data Group would be stronger.
- Source 2's PDF footnote says it was to appear in an edited volume (Discrete and Computational Mathematics, Nova Science, 2008). arXiv lists no journal. Inverted World calls it peer-reviewed; unverified.
- Source 21 says the 2011 paper combines arXiv:0811.3410 and parts of 0806.0050, not 0806.0051 (source 2). The original called the 2008 paper "superseded" by it.
- Source 16's statement and source 1's "luckily we can leapfrog" remark are about the same open point; read only in part.

## Dropped or changed claims
- No conclusion about the simulation hypothesis changed materially. The link rating stays None.
- Dropped "I'd rate the simulation link None ... a reader might say Weak" (working remark).
- Changed: "the classification of adinkra shapes is equivalent to ... codes, in six parts" to the colored-shape version; "six parts" dropped.
- Changed: "The team proved two things in 2011, after earlier arXiv versions [2, 20, 21]" and the table's "Superseded" [1, 21]; 2008 is now just an earlier paper (see flags).
- Changed: table "Adinkra shapes need doubly even codes" (2008) to the wording of that paper's abstract, "problem about graphs and codes".
- Changed: "85 maximal codes at N = 32 were found by Conway and Pless in 1980 and repeated by Bilous and van Rees" moved out of the article. The paper says the classification began with Conway and Pless (1980), was corrected by Conway, Pless and Sloane (1990) and replicated by Bilous and van Rees (2007). [1]
- Changed: "Key entanglement formulas hold exactly" to "in many cases exactly", matching source 9's abstract.
- Changed: "asked whether looking for codes would be a way to detect a Matrix" to Gates's actual framing (imagined physicists inside a Matrix, reader left to judge).
- Dropped: 2023 Cianciara paper on infinite adinkras [15]; not needed to answer the question.
- Dropped: floor-tiling analogy; replaced by the worked repair and fold examples.
- Dropped: "Gates has been in supersymmetry since graduate school, earning in 1977 the first MIT PhD in the field. He was awarded the National Medal of Science in 2013 and served on President Obama's science advisory council. [4]" Biography, not needed.
- Dropped: Faux and Gates team list and "several work in mathematics departments" [1, 2]; Gates works with undergraduates and why [4]; "By my arithmetic ... about 2027".
- Dropped: "Their motive was to explain how locality emerges, not to find a computer" [8]; "I found no feud ... don't seem to cite each other" [1, 8, 9]; "I found no paper that joins the two" (search results, not findings).
- Dropped: one page's "peer-reviewed" label for the 2008 paper [22] and the Burghardt "no replication" remark.
- Added from already cited sources: Gates's "kind of evidence that would convince me" reply [6]; Tyson's 50-50 [6]; 1D limit [1]; unproven 4D conjecture and the 2009 adinkra-equation work [3]; trivial code [1]; imperfect codes and gravity [11] (expanded); three-particle example [10].
- New source: 26, Wikipedia "Supersymmetry" (opened, status 200, logged in sources/phy-11.tsv).
- Front matter: "maths" to "math" in the phenomenon reason; new `art`.

## Cold-reader assessment
The sentence about signs forcing a loop length divisible by four asks the reader to take the sign rule on trust. "Self-dual" is only gestured at, on purpose. The holographic section is the hardest: anti-de Sitter space and qubits arrive quickly, and "three states" particles aren't explained beyond that.

## Moved from the article
### Content kit
### 60-second script

Did a physicist find computer code in the equations of physics? Sort of, and the "sort of" matters.

S. James Gates and his team draw little graphs that sort out the rules of supersymmetry. In 2011 they proved that every such graph is fixed by a list of bit strings, and every list of a certain kind gives a graph. [1] Those lists are error-correcting codes, the family used to fix mistakes in transmitted data. [3, 18]

Gates wrote that this might make us a bit like the Matrix. [3] Then he quoted a warning: it's easy to overstate links between maths in different places. [3]

Here's why I'd hold back. These codes are just groups of bit strings. The same link appears in plain algebra with no physics in it. [1, 14] And in a separate line of work, physicists found error correction in toy models of gravity, which is a different thing in a different universe. [9, 10]

Gates's own odds that we're simulated: one per cent. [5]

If a pattern turns up in two places, is that a message, or just what patterns do?

### Slide outline

1. Title over the adinkra picture
2. What an error-correcting code is, with the four-bit example
3. What Gates's team proved in 2011
4. The sentence that started the "Matrix" claim, and the caution next to it
5. Where "self-dual" comes in, and where it doesn't
6. The same codes in pure algebra
7. A second, separate result: holographic codes
8. Gates's own odds
9. What popular posts add
10. Close: pattern, or message?

### Short quotes

> "We show that the topology of the Adinkra is uniquely determined by a doubly even code." [1]

> "could even be embedded in the essence of reality" [3]

> "It is certainly possible to overstate mathematical links between different systems" [3]

> "Is it possible that mathematical laws that describe our universe went through a process very much like evolution?" [4]

> "Kind of like if you’re a hammer, every problem looks like a nail." [6]

### Visual ideas

- The picture at the top is original to this page, drawn from a four-colour hypercube, so no rights issue.
- Four-bit words and the fold: needs drawing. Gates's Physics World figures belong to the publisher, so don't copy them. [3]
- Quanta's illustrations and the Escher picture they use belong to others, so check before use. [10]
- A split screen with a floor tiling on one side and a code table on the other. Needs drawing.

### Existing media
I haven't watched or listened to any of the video or audio below. I read texts about them and the slides.

- Gates's 2010 Physics World essay is the source of the "Matrix" line. It's his own writing, so it counts as primary for what he said, not for any claim about nature. [3]
- The 2016 Isaac Asimov Memorial Debate at the American Museum of Natural History, hosted by Neil deGrasse Tyson. Panel: Gates, Tegmark, Lisa Randall, David Chalmers and Zohreh Davoudi. I read two press accounts, not the video. [5, 6] Tyson put the odds at 50-50 and said "the likelihood may be very high". [6] He also pushed back on Gates, saying that if you reach for information-technology answers it may be just the fad of the moment. [6]
- "StarTalk". I found no StarTalk episode with Gates. The debate Tyson hosted is the Asimov series, and the American Museum of Natural History's page for it wouldn't open. [5] A forum thread from 2018 quotes a YouTube video titled "Neil DeGrasse Tyson Freaks Out When Physicist James Gates Finds Intelligent Code in Fabric of Space". One reply says Tyson didn't freak out and went into full skeptic mode. [23] I haven't watched the video, so I can't say which is right. The Scientific American account has Tyson sceptical. [6]
- The 2013 radio interview with Krista Tippett, On Being. I couldn't open the programme page, and relied on a blogger's summary and quotes. [25] In it Gates says the codes include "a class of codes that allow your browsers to work in an accurate way". [25] That is where the "browser code" line comes from, and he repeated it in 2016. [6]
- Rose and Gates's slides, 2013. Rose is a communications engineer. The file is a bare slide deck with almost no sentences. One slide is titled "Popular Culture Doesn't Help", and another says "show physics IS comm theory". [7] I can't tell how the talk was argued, and the slide titles don't mention simulation.
- Inverted World, 2026, headlined with "Browser's Error-Correcting Code". It calls the 2008 paper peer-reviewed, though arXiv lists no journal for that version (the 2011 one is in a journal), and says Gates kept staring at the result thinking he must be hallucinating. [20, 21, 22] I found the second claim nowhere else. [25] It does include the sceptical reading, that "critics, and Gates himself" stress the gap between a code-like structure and proof of computation. [22]
- A DEV Community post from 2025 quotes Gates saying "maybe reality is structured, or computed". [24] I couldn't trace that line to any source I opened. [3, 4, 5]
- Quanta Magazine's 2019 and 2026 pieces on holographic codes, the clearest popular accounts of the second result. [10, 11]

Overdone: "computer code in the fabric of space", with the self-dual label pasted on every adinkra. Not covered in anything I found: that the same codes appear in pure Clifford algebra, the point that most undercuts the "found in nature" reading. [14]

### Rabbit holes
- Gates's genetics comparison is a real question in biology too. See [PHY-20](../topics/physics.md#phy-20) on the genetic code and the claim it hides a signal.
- Holographic duality and the information paradox. See [PHY-6](../topics/physics.md#phy-6).
- The idea that nature is made of information. See [PHY-10](../topics/physics.md#phy-10) and [PHY-13](../topics/physics.md#phy-13).
- Tegmark was on Gates's panel, and his view is that the universe is mathematics. See [PHY-15](../topics/physics.md#phy-15).
- Davoudi, also on that panel, wrote the cosmic-ray grid test. See [the deep dive on testing](phy-12-tests.md).
- The argument that doesn't need any physics: [Are we living in a simulation?](phl-1-bostrom-multiverse.md)
- Why do the same cubes and codes show up in Clifford algebras, string-theory lattices and supersymmetry? [1, 14] That's a question for mathematicians, and I haven't found a short answer.
- For your two hypotheses: the "evolved laws" idea is about where laws come from, not about who runs organisms or how people think, so I don't see a direct tie to [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md) or [hypothesis B](../topics/hypothesis-b-thinking-in-words.md). That is my call.

### Source access notes
What I couldn't find, open or settle:

- The On Being interview page and its blog essay by Gates ("Symbols of Power") returned errors, so Gates's 2013 radio remarks reach me only through a blogger's quotes. [25]
- The AMNH page for the 2016 debate returned 403, and I didn't watch the video. The debate comes from two press reports.
- The PhilArchive copy of the Physics World essay returned 403. I read the Physics World page itself. [3]
- I read the 2011 paper to about page 34 of its 50 or so, and the 2008 paper only in part. I didn't check the proof that the code must be doubly even.
- The holographic papers were read from the abstract and introduction on. I didn't open the outlook sections, and I opened the 2022 review's abstract only. [8, 9, 12]
- I didn't confirm the current experimental state of supersymmetry searches.
- I didn't find a 2013 recording or transcript of the Rose and Gates talk, only the slides. [7]
- I found no paper that independently checks the 2011 theorem, or that criticises it. A short search can't show none exists.
- I found no source for the "StarTalk" version of the claim, nor a transcript of the video quoted in the forum thread. [23]
- The 2023 Cianciara paper and the 2022 holographic review were read from the front matter only. [12, 15]
- I didn't verify how much a Gates quote on a dev.to page and Inverted World's account of an interview matches anything he said. [22, 24]

- Inline remarks moved: "I checked the worked example in the 2010 article by hand: its single code word 1111 gives a code of four-bit strings {0000, 1111}, which is doubly even but not self-dual. That check is mine. [1, 3]" / "I read the first step in full and took the second from the paper's statement of results." / "I haven't heard the interview myself." / "I read only the introduction of the review, not its proofs." / "I didn't check where the experimental search stands now." / "He doesn't, in anything I read."

### Other
This is my reasoning. A finding that would raise the simulation question properly is an error-correcting structure that does a job in nature, not one that classifies a graph. With the adinkra codes, the explanation by group theory comes with the theorem. With the holographic codes, the explanation is that gravity's geometry has to hold together somehow. A simulator isn't needed in either, so a "yes" would need something neither result offers.

- Settle whether codes classify every adinkra shape. The 2025 paper says it is "still unproven". [16]
- Check whether supersymmetry is in nature. I didn't look up where that search stands. [2]
- Look for a physical effect of the codes, such as something that depends on the code distance. I found no paper that proposes one, in either literature.
- For the holographic codes, find out how much survives outside anti-de Sitter space. Quanta says our universe isn't of that type. [10]

## Sources moved here
  15: {title: "Unfolded Adinkra Properties of Supermultiplets (I)", who: "Aleksander J. Cianciara, S. James Gates Jr. and others", year: 2023, url: "https://arxiv.org/pdf/2311.06842", read: abstract}

Claim that cited it: "Cianciara, Gates and others [15] | 2023 | Mathematical extension | Theory | Adinkras that are infinite graphs | New, no replication".

## QC pass
- Changed "no new particles apart from the Higgs" to "no new fundamental particles" (the LHC has found new composite particles).
- Removed the uncited comparative "fullest public airing".
- Logging a drop: Almheiri says the codes in these constructions are very efficient [10]; not needed.
- Logging a drop: the 2025 paper calls the classification by codes part of the "engineering principles" of adinkras [16]; wording only.
