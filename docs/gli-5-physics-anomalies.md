---
id: gli-5
title: Are the physics anomalies glitches in the code?
covers: [gli-5, gli-6, gli-7, gli-8]
updated: 2026-12-22
phenomenon: {rating: Contested, reason: "All four were real measurements. One has closed (muon g-2), two are open disagreements between methods (neutron lifetime, Hubble constant), and one is a handful of detections whose source is unknown (the cosmic rays)."}
link: {rating: None, reason: "Each case has a plain explanation in progress, and the one simulation test I found that touches them (a grid pattern in cosmic-ray directions) has no reported result that I could find."}
art: {file: gli-5.svg, alt: "Four horizontal tracks. Muon g-2 has two overlapping markers. Neutron lifetime and Hubble constant each have two markers joined by a yellow bar. Cosmic ray energy has a dashed line and a marker beyond it.", caption: "The four cases in one picture: one gap closed, two methods still disagreeing, one particle past its expected limit. Each row has its own scale, and positions are schematic."}
sources:
  1: {title: "Muon g-2 achieves record precision, but theoretical tensions remain", who: Alex Keshavarzi, Physics World, year: 2025, url: "https://physicsworld.com/?p=122774", read: full}
  2: {title: "Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb", who: Muon g-2 Collaboration, year: 2025, url: "https://arxiv.org/abs/2506.03069", read: abstract}
  3: {title: "The anomalous magnetic moment of the muon in the Standard Model: an update", who: "Aliberti and others (Muon g-2 Theory Initiative)", year: 2025, url: "https://arxiv.org/abs/2505.21476", read: abstract}
  4: {title: "The beam-bottle debate at PSI", who: "Bernhard Lauss and Dieter Ries, CERN Courier", year: 2026, url: "https://cerncourier.com/a/the-beam-bottle-debate-at-psi/", read: full}
  5: {title: "Improved neutron lifetime measurement with UCNtau", who: "F. M. Gonzalez and others", year: 2021, url: "https://arxiv.org/abs/2106.10375", read: abstract}
  6: {title: "Status Report on the Chicago-Carnegie Hubble Program (CCHP): Measurement of the Hubble Constant Using the Hubble and James Webb Space Telescopes", who: Freedman and others, year: 2024, url: "https://arxiv.org/abs/2408.06153", read: abstract}
  7: {title: "Crowded No More: The Accuracy of the Hubble Constant Tested with High Resolution Observations of Cepheids by JWST", who: Riess and others, year: 2023, url: "https://arxiv.org/abs/2307.15806", read: abstract}
  8: {title: "Cosmic conflict continues: new data fuel the Hubble tension debate", who: "Keith Cooper, Physics World", year: 2025, url: "https://physicsworld.com/a/cosmic-conflict-continues-new-data-fuel-the-hubble-tension-debate/", read: part}
  9: {title: "The Local Distance Network: a community consensus report on the measurement of the Hubble constant at 1% precision", who: H0DN Collaboration, year: 2025, url: "https://arxiv.org/pdf/2510.23823", read: part}
  10: {title: "The DESI results impact the local determination of H0", who: Michael Turner and Dragan Huterer, year: 2026, url: "https://arxiv.org/abs/2606.05358", read: abstract}
  11: {title: "DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints", who: DESI Collaboration, year: 2025, url: "https://arxiv.org/abs/2503.14738", read: abstract}
  12: {title: "Telescope Array detects second highest-energy cosmic ray ever", who: "Lisa Potter, University of Utah @theU", year: 2023, url: "https://attheu.utah.edu/facultystaff/cosmic-ray-2023/", read: part}
  13: {title: "An extremely energetic cosmic ray observed by a surface detector array", who: Telescope Array Collaboration, year: 2023, url: "https://arxiv.org/abs/2311.14231", read: abstract}
  14: {title: "Detection of a Cosmic Ray with Measured Energy Well Beyond the Expected Spectral Cutoff due to Cosmic Microwave Radiation", who: "D. J. Bird and others (Fly's Eye)", year: 1994, url: "https://arxiv.org/abs/astro-ph/9410067", read: abstract}
  15: {title: "Oh-My-God particle", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/Oh-My-God_particle", read: part}
  16: {title: "Constraints on the Universe as a Numerical Simulation", who: "Silas Beane, Zohreh Davoudi and Martin Savage", year: 2012, url: "https://arxiv.org/pdf/1210.1847", read: part}
  17: {title: "Simulation hypothesis", who: Wikipedia, year: 2026, url: "https://en.wikipedia.org/wiki/Simulation_hypothesis", read: part}
  18: {title: "Government Physics Experiment Suggests Something Unknown Is Influencing Reality", who: "Becky Ferreira, Vice", year: 2021, url: "https://www.vice.com/en/article/major-physics-experiment-suggests-something-unknown-is-influencing-reality/", read: part}
---
## Hook

Four famous physics puzzles get called "glitches in the matrix" online: a muon that wobbled wrongly, a neutron that decays at two different speeds, an expanding universe with two different rates, and a cosmic ray that shouldn't exist. The short answer is that none of them behaves like a glitch. The muon puzzle was settled by a better calculation in 2025. The other three are real, open and unexplained, but they look like measurement or astrophysics problems, and nobody has shown a link to a simulation.

## Verdict

The anomalies are real as measurements, and they differ a lot in status. Muon g-2: the final Fermilab result and a new lattice-based prediction agree, so the old gap is gone, though a tension between two ways of computing the prediction remains. [1, 3] Neutron lifetime: beam and bottle experiments still differ by roughly 5 sigma, and the community is waiting for new results. [4] Hubble tension: the local and early-universe values still differ, and 2026 papers argue about whether the dispute is in the data, the analysis or the physics. [8, 9, 10] Cosmic rays: the detections are secure, and the source of the two record events is unknown. [12, 13]

For the simulation link, my read is None. I found no source in which a physicist working on these cases proposes a simulation reading as a serious explanation. The one proper simulation paper that touches them uses them as bounds, not as glitches. [16]

## The theory

The popular version goes like this. A simulation runs on finite hardware, and finite hardware has rounding errors, approximations and limits. So a place where physics gives two answers, or an energy that goes past a limit, might be the code showing through. The topic entries behind this page list the fringe versions: method-dependent constants as "approximate physics", a cosmic ray over the limit as a cap that wasn't enforced, and a rendering budget that changes with scale. I couldn't find those readings in any of the papers or news reports I opened, so treat them as online speculation and not as a published argument.

There is a serious cousin of the idea. In 2012 Beane, Davoudi and Savage asked what a simulation on a space-time grid would look like, using the way physicists simulate the strong force today as a guide. They bounded the grid spacing using the muon g-2, the fine-structure constant and the cutoff in the cosmic-ray energy spectrum. The cutoff gave the tightest bound. [16] Their paper says a simulation of that kind "could reveal itself in the distributions of the highest energy cosmic rays". [16] That's a test with a stated prediction, which a glitch story lacks. It doesn't claim the anomalies themselves are evidence.

## In plain words

Think of two shopkeepers who weigh the same sack of flour and get different weights. One weighs it on a scale and one counts the cups it fills. A tourist might say the sack changes weight depending on who looks. A shop inspector says one of them has a miscalibrated tool, and goes to check both. That's the neutron and the Hubble constant.

The analogy breaks in two places. A sack can be weighed a third way by anyone, and for the neutron and the expansion rate people are building third ways now. And a real "glitch" in a game is the same every time you hit it. These disagreements shift as methods improve, which is what errors do.

## Evidence for

### Two of the cases are still open and unexplained

The Hubble tension has lasted a decade, exceeds what a statistical fluke would give, and, in the 2025 community report's words, has "withstood extensive scrutiny of both observational data and analysis techniques". [9] The neutron beam-bottle gap is roughly 5 sigma. [4] Neither is a case of one lone outlier. If you wanted to say "physics doesn't fully close here", these are the strongest examples.

### Two correct methods giving two answers looks odd

Beam experiments give a neutron lifetime of 888.1 ± 2.0 s and bottle experiments 877.8 ± 0.3 s. [4] The early-universe route gives a Hubble constant of 67.4 km/s/Mpc, while most local measurements fall around 73. [8] A reader who likes the simulation idea can say a world with approximate physics might give method-dependent answers. That's my paraphrase of the topic entries, and I didn't find a paper that makes the argument.

### The cosmic rays sit past an expected limit

The 1991 Fly's Eye event had an energy of 320 ± 90 EeV (about 51 joules). The authors wrote that a cutoff in the cosmic-ray spectrum from collisions with background light "should occur below this energy" unless the particle came from less than about 30 Mpc away. [14] The 2021 Amaterasu event, at 244 EeV, points back to an empty region, and its discoverers list "an incomplete knowledge of particle physics" among the possible explanations. [13] Co-author John Belz said he was "just spit-balling crazy ideas" like defects in spacetime, since there is no conventional explanation. [12]

### A grid simulation could, in principle, cap particle energies

Beane and colleagues show that a hypercubic lattice puts a ceiling on the energies that can be represented, which is why the cosmic-ray cutoff sets the tightest bound on the grid spacing. [16] So a "hard cap" glitch is the kind of thing a grid simulation would produce. The same paper adds that the direction pattern of the highest-energy rays is where it would show. [16]

## Evidence against

### The muon case closed

For decades the measured value ran above the prediction. [1] In 2025 the Muon g-2 experiment released its final result at 127 parts per billion after measuring more than a trillion muons, and the Theory Initiative's new prediction, with the hardest piece calculated by lattice QCD (simulating the strong force on supercomputers), agrees with it. [1, 2, 3] Multiple independent lattice groups got consistent values. [1] So the "gap" came from the older way of getting one input, not from the muon. A tension remains between the lattice values plus the CMD-3 data on one side and decades of older data on the other, and its origin is unknown. [1]

### The neutron gap points at measurement error

The beam method counts protons and neutron flux and depends on an absolute detector calibration, which the NIST team has worked hard on. [4] The bottle method counts surviving ultracold neutrons, and the UCN-tau result of 877.75 s came from three blinded analyses. [5] The CERN Courier meeting report says other studies "largely excluded" exotic decay channels as the explanation. [4] New results from Los Alamos, NIST, J-PARC and PSI "should clarify" things in the coming years, and J-PARC uses an entirely different detection method. [4]

### The Hubble measurements disagree with each other, not just with the early universe

The Chicago-Carnegie team gets 70.39 ± 1.22 (stat) ± 1.33 (sys) from red-giant stars with Hubble and Webb data, and says this is consistent with standard cosmology. [6] A surface-brightness-fluctuation team gets 73.8 and a lensed-quasar team gets 72.1. [8] Duke's Dan Scolnic says the CCHP result changes back to a higher value if its supernova sample is completed. [8] Webb observations of Cepheids found no photometric crowding bias in the Hubble data. [7] The 2025 community report puts the local value at 73.50 ± 0.81, 7.1 sigma from the cosmic microwave background value and 5.0 sigma from a DESI-based value. [9] Meanwhile the early-universe side is moving too. DESI's 2025 data prefer dark energy that evolves, and Turner and Huterer showed in 2026 that analysing local data with those models can lower the local H0 by up to 2.5 km/s/Mpc. [10, 11] A cosmologist quoted by Physics World says the two sides are "in only mild disagreement" at the level of calibration choices. [8]

### The cosmic-ray energies are less extreme than the headlines

Utah's release says the particle "should not exist" for a cosmic ray from other galaxies, and the Telescope Array team says the event might involve particle physics not yet known, with unknown sources and magnetic deflection also on the list. [12, 13] The Fly's Eye energy has a 90 EeV uncertainty (my arithmetic: about 230 to 410 EeV). [14] The Amaterasu energy has a systematic range from 168 to 295 EeV. [13] A 2025 study cited on Wikipedia finds fewer than about 70% of very-high-energy cosmic rays are protons, and and my understanding, not checked in a source I opened, is that heavier nuclei would change the cutoff arithmetic. [15] The Telescope Array has since seen more than 30 ultra-high-energy cosmic rays, none near the 1991 energy, and hundreds of events above 5.7 × 10^19 eV. [12, 15] None of this needs the code to misbehave.

### A glitch should be reproducible and structural

My reasoning, not a sourced claim: a simulation artefact would be tied to a grid, a limit or a rounding rule, and would look the same however you measured it. These cases moved when the methods changed. The muon gap closed when a calculation changed. The neutron and Hubble numbers disagree by method, and the direction of the answer depends on the sample. That's the signature of an error to be found, not of a fixed rule.

## Existing studies

| Who | Year | Method | Size | Result | Replicated? |
|---|---|---|---|---|---|
| Muon g-2 Collaboration [2] | 2025 | Storage ring, muon precession | More than a trillion muons [1] | 127 ppb precision | Final of a series, theory side cross-checked by lattice groups [1] |
| Theory Initiative [3] | 2025 | Standard Model prediction, lattice QCD for hadronic part | Many groups | Agrees with the experiment [1] | Several lattice groups agree [1] |
| Gonzalez and others [5] | 2021 | Magneto-gravitational bottle (UCN-tau) | About 38 million neutrons counted | 877.75 s | Bottle average 877.8 ± 0.3 s [4] |
| Beam experiments [4] | Averaged | Cold neutron beam, proton counting | Several experiments | 888.1 ± 2.0 s | Beam–bottle gap unresolved |
| Freedman and others [6] | 2024 | Red-giant tip, Hubble plus Webb | 24 supernova calibrators | 70.39 ± 1.22 ± 1.33 | Disputed [8] |
| Riess and others [7] | 2023 | Webb check on Cepheids | More than 330 Cepheids | No crowding bias | Not found |
| H0DN [9] | 2025 | Network of distance indicators | Community effort | 73.50 ± 0.81 | Critiqued in 2026 preprints I haven't opened |
| DESI [11] | 2025 | Baryon acoustic oscillations | 14 million galaxies and quasars | Consistent with flat LCDM; evolving dark energy also fits | Needs other surveys |
| Bird and others [14] | 1994 | Fly's Eye air-shower detector | One event | 320 ± 90 EeV | Later events, none as high [12] |
| Telescope Array [13] | 2023 | Surface detector array | One event | 244 EeV, points to a void | Single event |
| Beane and others [16] | 2012 | Lattice-spacing bounds from g-2, alpha and the cutoff | Calculation | Inverse spacing above about 10^11 GeV | No experimental test found |

None of these is a test of a simulation, except the last row, which is a calculation with a prediction.

## What people get wrong

### "The muon result proves new physics"

The 2021 coverage said the first Fermilab result suggested "something unknown is influencing reality". [18] The final 2025 result and the lattice prediction agree, so that headline didn't hold. [1] I only read the Vice article, not the underlying 2021 papers.

### "The neutron has two lifetimes"

It has one. Two kinds of experiment get different averages, and the likely culprit is something systematic that no one has found yet. [4]

### "The Hubble tension proves the Big Bang is wrong"

Physics World frames it as two options: unknown systematic errors in the measurements, or standard cosmology needs new physics. [8] The same article quotes researchers on both sides, and the newest data are being re-analysed in light of evolving dark energy. [10]

### "The Oh-My-God particle broke the laws of physics"

It's a measurement of a very high energy, with no known source, and the claim that it exceeded the cutoff depends on how far it travelled. [14] Nothing about the event breaks a law, and the Utah release says no origin has been found. [12]

### "Amaterasu was the biggest cosmic ray ever"

It's the second highest. The 1991 event is still the record. [12, 15]

### "A simulation predicts these anomalies"

I found no paper that does. Beane and colleagues use g-2 and the cosmic-ray cutoff to bound a lattice spacing, which is a different thing from calling them glitches. [16]

## People and story

Fly's Eye detected the 1991 particle in Utah, and the group reported it in 1994 as well beyond the expected cutoff. [14] The Telescope Array, a field of 507 detector stations outside Delta, Utah, caught the 2021 event. [12] The name Amaterasu comes from the sun goddess in Japanese mythology. [12]

The Hubble dispute has two named camps in the sources I read. Wendy Freedman's team finds a lower value and Dan Scolnic says their supernova sample is incomplete, while Freedman didn't respond to Physics World's request for an interview. [8] Joe Jensen's team found a high value by a method that uses neither Cepheids nor supernovae. [8]

The muon story has an unusual feature. The author of the Physics World piece, Alex Keshavarzi, works on both the Fermilab experiment and the Theory Initiative, so the same person sits on both sides of the comparison. [1] That's from the author's note on the page.

Beane, Davoudi and Savage wrote the simulation paper as lattice-QCD physicists, using the history of their own field's computing as the model. [16]

## Existing media

I opened two web pages that count as media, and I haven't watched any film or video for this page.

- Becky Ferreira's April 2021 Vice article, headlined "Government Physics Experiment Suggests Something Unknown Is Influencing Reality", covers the first Fermilab muon result. It's the most vivid example I found of the "glitch" register, and the 2025 final result went the other way. [1, 18]
- Wikipedia's simulation-hypothesis article summarises Beane and colleagues' lattice proposal and the 2017 Campbell and others paper on testing the idea. It names neither the neutron nor the Hubble tension as evidence. [17]

Overdone: "the universe has a bug" headlines for any number that two groups disagree on. Not covered in anything I came across: the fact that the one simulation paper to use g-2 and cosmic rays uses them to set a limit, and that the muon case has since closed. [1, 16]

## What would prove it wrong

### Already tried

- Is the muon gap new physics? The final Fermilab number and the lattice prediction agree. [1, 3]
- Are Cepheid measurements biased by crowded stars? Webb found no such bias. [7]
- Do exotic neutron decays explain the neutron gap? Other studies largely excluded them. [4]

### Could still be done

- New neutron-lifetime results from Los Alamos, NIST, J-PARC and PSI. [4]
- Settle the Hubble constant by methods that share no calibration, such as lensed quasars and the planned Webb samples, and see whether the answer lands on one value. [8, 9]
- Check whether DESI's evolving dark energy survives other surveys, since it shifts what the local value is compared with. [10, 11]
- Find the source of the Amaterasu event, or collect more events at that energy and see whether arrival directions show any grid pattern. [13, 16]

### What a real simulation glitch would have to look like

This is my reasoning. A glitch from a finite simulation should be the same in every instrument, tied to something structural such as a direction, a cap or a step size, and should survive better measurements. Beane and colleagues give one version: a lattice would put a preferred set of directions on the sky at the highest energies. [16] None of the four cases has that shape. Two depend on the method, one closed when the method improved, and one is a single event with an error bar. [1, 4, 8, 14]

## Rabbit holes

- Tests for a simulation, including the grid idea. See [the tests page](phy-12-tests.md).
- What counts as a "glitch" in everyday life. See [the Mandela effect page](gli-1-mandela-effect.md).
- Why a bigger error bar can do more than a new theory: the muon case shows a prediction can move by a method change alone.
- Whether any real "lattice cutoff" is detectable in direction data from Auger and Telescope Array. I haven't opened those datasets.
- For your two hypotheses: none of the four cases touches [hypothesis A](../topics/hypothesis-a-llms-drive-organisms.md) or [hypothesis B](../topics/hypothesis-b-thinking-in-words.md). That's my comparison, with no source behind it.

## Content kit

### 60-second script

Four physics puzzles get called glitches in the matrix. Are they?

The muon was the big one. For decades its wobble disagreed with theory. In 2025 the final experiment came in, a better calculation came in, and they agree. [1]

The neutron lifetime depends on how you measure it: 888 seconds one way, 878 the other. That's five sigma, and exotic explanations have been largely ruled out. Better odds it's a systematic error. [4]

The Hubble tension is the same story at cosmic scale. The local universe says about 73, the early universe 67. Teams are still arguing about calibration, and new dark-energy data might move both. [8, 9, 10]

And the Oh-My-God particle? One cosmic ray, 1991, past the expected cutoff, source unknown. [14]

Here's what a real glitch would look like: the same in every instrument, tied to a grid. Nobody has seen that. [16]

### Slide outline

1. Title and the four tracks picture
2. The muon wobble: 2021 headline versus 2025 result
3. Neutron beam versus bottle, with the two numbers
4. Hubble tension: three methods, three answers
5. The Oh-My-God particle and Amaterasu
6. What a real glitch looks like
7. The lattice-cutoff paper, in one slide
8. Scorecard: closed, open, open, unexplained
9. Close: what would you check first?

### Short quotes

> "Simply put, the particle should not exist." [12]

> "could reveal itself in the distributions of the highest energy cosmic rays" [16]

> "apparently eliminating the discrepancy" [1]

> "withstood extensive scrutiny of both observational data and analysis techniques" [9]

### Visual ideas

- The four-track picture at the top of this page. Drawn for this project, so free to use.
- A timeline of the muon story, 2001 to 2025. Needs drawing.
- A map of the Telescope Array in Utah. Any photo needs a licence check.
- Plot of H0 values from the sources on one axis. Needs drawing from the numbers on this page.

## Sources and gaps

What I couldn't open or settle:

- The two arXiv abstracts for the muon papers ([2], [3]) showed only authors and the start of the abstract in my fetch, so I took the numbers (127 ppb, trillion muons, lattice agreement) from Physics World. [1]
- Physics World's Hubble article is partly behind a free sign-in, so I read the part the page showed. [8]
- I didn't open the 2026 critiques of the H0DN report or the local-void paper that came up in search, so I don't use them as sources.
- I didn't open the Science paper on Amaterasu or any Pierre Auger composition paper. The 2025 composition claim comes only from Wikipedia. [15]
- I read the Beane paper's abstract and the section on the cosmic-ray cutoff, not its full argument or its treatment of the g-2 bound. [16]
- I found no source in which a named physicist calls the neutron, Hubble or cosmic-ray cases glitches in a simulation. If one exists, I didn't find it.
- The 2021 Brookhaven and first Fermilab results, and the 2021 significance figures, are known to me only through the Vice article. I didn't verify them against a primary paper.
- I haven't watched any video or film on these topics.
