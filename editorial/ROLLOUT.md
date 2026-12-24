# Rollout tracker

One Sonnet agent per article, about 6 at a time, using EDITORIAL_BRIEF.md. Prompt: "Follow editorial/ARTICLE_PROMPT.md exactly. Your article: NAME = ..., ID = ...". QC: editorial/QC_BRIEF.md. Statuses: queued, running, drafted, qc-done.

| Page | Status |
|---|---|
| phy-1-double-slit | approved pilot |
| agn-11-replies-to-the-skeptics | qc-done |
| agn-2-can-a-computer-simulate-physics | qc-done |
| agn-4-godel-proof | qc-done |
| agn-5-undecidable-physics | qc-done |
| gli-1-mandela-effect | qc-done |
| gli-12-savants-and-past-lives | qc-done |
| gli-16-truman-delusion | qc-done |
| gli-3-coincidence-and-psi | qc-done |
| gli-5-physics-anomalies | qc-done |
| gli-9-placebo-and-time-slips | qc-done |
| hya-1-dna-instinct-memory | qc-done |
| hya-11-made-up-explanations | qc-done |
| hya-12-one-model-many-minds | qc-done |
| hya-5-no-controller | qc-done |
| hya-6-mycelium-and-bioelectric-minds | qc-done |
| hya-8-shared-patterns-jung-twins | qc-done |
| hyb-1-inner-voice | qc-done |
| hyb-10-reasoning-models-human-patterns | qc-done |
| hyb-4-language-shapes-thought | qc-done |
| hyb-6-language-thought | qc-done |
| mnd-11-brain-edits-time | qc-done |
| mnd-2-simulated-minds | qc-done |
| mnd-3-controlled-hallucination | qc-done |
| mnd-4-hoffman-interface | qc-done |
| mnd-5-dreams-and-dmt | qc-done |
| mnd-8-near-death | qc-done |
| mnd-9-split-brain | qc-done |
| opn-1-why-math-works | qc-done |
| opn-12-cosmic-selection-and-coincidences | qc-done |
| opn-15-life-from-simple-rules | qc-done |
| opn-3-simple-rules-hard-limits | qc-done |
| opn-4-level-of-detail | qc-done |
| opn-5-learned-worlds | qc-done |
| opn-6-universe-as-network | qc-done |
| opn-8-contextuality-and-free-will | qc-done |
| phl-1-bostrom-multiverse | qc-done |
| phl-13-npcs | qc-done |
| phl-5-chalmers-reality-plus | qc-done |
| phl-6-boltzmann-brains | qc-done |
| phl-8-ancient-precursors | qc-done |
| phy-10-digital-physics | qc-done |
| phy-11-code-in-physics | qc-done |
| phy-12-tests | qc-done |
| phy-14-infodynamics | qc-done |
| phy-16-consciousness-theories | qc-done |
| phy-17-quantum-immortality | qc-done |
| phy-18-fermi-paradox | qc-done |
| phy-19-patterns-and-genetic-code | qc-done |
| phy-3-bell-tests | qc-done |
| phy-4-speed-of-light | qc-done |
| phy-6-holographic-principle | qc-done |
| phy-8-fine-tuning | qc-done |
| rel-1-christianity | qc-done |
| rel-11-buddhism | qc-done |
| rel-12-yogacara | qc-done |
| rel-15-taoism-sikh-jain-zoroastrian | qc-done |
| rel-17-indigenous-and-african | qc-done |
| rel-24-bahai-and-mormon | qc-done |
| rel-26-simulation-religion | qc-done |
| rel-28-themes-across-traditions | qc-done |
| rel-3-kabbalah | qc-done |
| rel-31-prayer-and-miracles | qc-done |
| rel-5-islam-and-sufism | qc-done |
| rel-8-hinduism | qc-done |
| tst-1-ai-noticing | qc-done |
| tst-4-gaming-the-test | qc-done |
| tst-7-test-realism-and-observers | qc-done |
| who-10-signalling-and-escape | qc-done |
| who-13-who-believes | qc-done |
| who-2-training-worlds | qc-done |
| who-3-game-or-experiment | qc-done |
| who-5-nested-simulations | qc-done |
| who-8-living-in-one | qc-done |

## Follow-ups found by agents

- agn-4: Hossenfelder 2021 article does not say "can't be tested"; topics/case-against.md AGN-10 may need the same softening.
- agn-4: paper's version of Chaitin's theorem looks broader than standard (unsourced suspicion); draft attributes it to the paper.
- agn-11: front-matter link reason says "the simplicity test I found leans against it"; Kipping calc is not a simplicity test, and "I found" is a working remark in the ratings box. Check all pages' rating reasons for first-person working remarks at promotion.
- agn-5: old docs/agn-5.svg now unused by draft (art replaced). Grid section uses uncited textbook background; physicist review.
- gli-12: Treffert nine-dot figures [1] vs 2011 abstract [5] mismatch; link rating arguably None.
- agn-2 agent logged a fetched source (Bostrom PDF, 200) into sources/agn-2.tsv; harmless.
- gli-1: original hook "about half drew a monocle" wrong (31.71% familiar drawers); no sentence ledger kept, QC must compare closely; link-rating reason "every example has an ordinary explanation" overreaches.
- gli-16: "distress" clinical line rests on Wikipedia (citation needed) + one Burns remark; clinical review needed, incl. crisis-line wording.
- agn-2: added Bostrom 2003 as source 13 (observer-only cost estimate); link reason says no paper rules a host out though Vazza rules out same-physics hosts; Edge & Brown reply not read. Old agn-2.svg unused.
- gli-9: link reason says trial habits "explain" placebo trend; sources only show association. Title "placebo effects" maybe "placebo responses" (user decision). 27%/9% from one Nature news piece, unclear kind.
- gli-5: link reason says muon case "has closed"; source [1] says far from conclusive. Sources [16] vs [12] cosmic-ray cutoff ~12x apart (expert check). "Online glitches" premise unsourced.
- hya-11: sources 5 and 10 hit bot check on re-fetch; claims rest on 12-21 reading.
- gli-3: link reason says remote viewing failed "preregistered tests"; no source shows such a test (suggested wording in notes).
- hya-12: source 9 PDF measured sameness vs people (0.657/0.750/0.857), conclusion changed; rating reason rewritten (rating None). topics/hypothesis-a HYA-16 repeats old claim. DID section needs clinical review.
- QC1 judgement calls open: gli-1 title "millions" unsourced; gli-1 published Monopoly paper unchecked (draft uses manuscript 31.7%); agn-4 link reason "its argument fails" vs "premise unproven"; agn-2 "none does the calc from physics" near Vazza low-detail estimate; gli-12 link maybe None. Fixed by editor: agn-2-ops label (two years), agn-11-fork Birch label/caption.
- hya-8: Pioneer Fund grant mention moved to notes (reads as insinuation without sourced context); user decide restore. Joseph critique unread; IQ figures via Wikipedia.
- QC2 open: gli-5 cosmic-ray cutoff (physicist); gli-16 clinical review + crisis notice; hya-1 link reason awkward (notes suggest wording); hya-11 shared authorship restored by editor.
- hya-5: ant short-bridge mechanism is textbook background beyond cited abstract. Original misread fish alignment [6].
- Spelling: brief now says US spelling (org rule). Drafts written before this (most of the first 15) use British spelling; normalize in the final cross-article pass, leaving quotes and titles.
- hyb-1: Hurlburt sources 2 and 7 now return bot-check pages; open manually. Lind abstract vs paper disagree on rhyme speed (article silent).
- hyb-10: 58% vs 23% reading needs paper supplement check; source 3 entry changed after opening Chen PDF.
- hya-6: worm memory only after reminder feeding (original omitted); voltage reset 34%; "Adamatzky quote" was journalist paraphrase. All corrected.
- hyb-4: Piraha "matched exactly when both sets visible" wrong (24 of 56); check topics/ for same error. 2026 erratum to colour re-run unread. Added source 22.
- mnd-2: link rating "Strong" sits awkwardly with "not evidence" (user decision). Source 18 read level unclear. Old mnd-2.svg unused.
- mnd-4: proposed tests unsourced (QC: must read as reasoning, not as anyone's proposal); worked "6 or 10" example is writer arithmetic; Hoffman reply to Yale study only from interview.
- mnd-3: 2025 paper overstated as support (fixed). Source 9 gives 272 and 274 participants (272 used).
- mnd-11: two quotes credited to Sean Carroll came from a blog reader comment; removed with source 27. Other pages cite that Carroll post: final pass must check how they use it.
- hyb-6: Russian-blues effect lacked failed 2020 re-run (added source 31); wrongly said no outside replication of Anthropic workspace finding. Workspace section is Claude writing about Claude: human check.
- QC3 open: hya-8 Gray filed a caveat not a patent (text follows Wikipedia [4]); hya-12 and hya-5 rewrote link reasons (values unchanged), user approval.
- mnd-5: one dreamer gave 21 of 29 correct answers (others 8 of 93); original "strongest case" overstated, now rebutted; doses dropped.
- mnd-9: 2017 study vs 2018 critique disagree on identity crossing; original stated critique as fact, draft shows both (qualified read). Old mnd-9.svg unused.
- mnd-8: Xu 2023 gamma-surge patients both had seizure history (omitted in original); AWARE II groups add to 13 not 11; AWARE II abstract only. Old mnd-8.svg unused.
- opn-1: Wigner URL timed out (checked via Dartmouth transcription); "eminently reasonable" was Wikipedia wording, not Grattan-Guinness; Hamming inverse-square argument too strong (physicist). Title says "maths": US-spelling title change needs user OK (list all British titles in final pass).
- QC4 open: mnd-2 Strong vs text (consider Moderate); hyb-6 Contested vs text calling "people think in words" wrong; mnd-4 Hoffman emeritus. Live docs/mnd-11 and docs/hyb-4 originals still carry the errors until promotion.
- opn-3: Antihydra date (late June vs July 2024); thrown-ball scores writer calculation (labelled worked example); smallest unprovable machine size uncertain.
- opn-12: raised 2.0 solar-mass ceiling rests on one uncited Wikipedia sentence (Smolin 2006 says 1.6).
- opn-4: original said grid test "came back empty" (only a limit and a proposal); shadowing lemma misattributed, same error in topics/ AGN-9. Old opn-4.svg unused.
- opn-15: mineral "broke cut-off of 15" disputed (Walker/Cronin vs Hazen reply; new sources 15, 16); same claim in topics/new-themes.md and old opn-15.svg.
- opn-6: wormhole experiment challenge lacked team reply (added [11], abstracts only); added source [12]; network-spacetime passage still hard.
- opn-5: Genie consistency figures inconsistent across sources; original misstated which Vazza case is untestable; 10^63 pixel comparison moved to notes.
- opn-8: MKC/Cabello material only via Stanford entry; grid application is writer inference; rating reason says "loophole-free Bell tests" (plural) with one cited. von Neumann/Bell history fixed.
- phl-1: Bostrom footnote factors multiply to ~10^34-10^37 not stated 10^33-10^36; option one reworded "never get powerful enough" (QC: check against paper wording, extinction must stay as one route); survey n=1,092 not 1,785; "just under 33%" is writer reasoning.

## Paused 2026-12-24 (resumed same day)

RESUMED: the rollout is running again; this note is history only. User asked to pause. All in-flight agents finished: 39 drafted (incl. pilot phy-1), 30 QC-checked. Nothing running. To resume: run QC on the 11 drafted-but-unchecked pages (opn-4, opn-5, opn-6, opn-8, opn-15, phl-1, phl-5, phl-6, phl-8, phl-13, phy-10) in two QC agents, then continue the queued list with roll.sh and the same prompt template.
- phl-13: Bostrom "100 billion times" applies to single-mind sims only; same error in topics/philosophy-and-history.md PHL-13. Original had a Claude disclosure on AI consciousness, dropped: user decide.
- QC5 open: titles mnd-8 "player unplugs", mnd-9 "cutting the brain in half", opn-1 "maths"; topics/ mnd-5 entry lacks 21-of-29 caveat; opn-3 745-state record unverified. Editor fixed opn-12-masses label ("same star, another estimate").
- phl-6: "10^66 zeros" wrong (~4 x 10^65); Page vs Carroll explanation is writer synthesis; new sources Chalmers [19], Birch [20].
- phl-5: link rating None vs Reality+ 25%+ odds (user decision); original misattributed a Chalmers claim to Godfrey-Smith; Reality+ itself never read.
- phy-10: original reversed Tegmark on simulated vs mathematical, gave one test not two, credited Alford argument to Hut (all fixed).
- phl-8: uncited "maps directly" quote from a supporter not found in any source (still on live page); Republic date rests on a blog post.
- phy-16: microtubule decoherence range wrong (only 10^-13 s for microtubules; same error in topics/physics.md); "25 ms exceeds all corrected times" wrong. Rat study blinding concerns not followed up.
- phy-11: code-diagram match limited to colored diagrams in a time-only SUSY version (now stated); Gates "extremely unlikely" vs his 1% estimate; SUSY status via Wikipedia (new source 26). Old phy-11.svg unused.
- phy-14: Landauer limit "measured in four labs" overstated (two erasure experiments); same in topics/physics.md and old phy-14.svg. Gravity-paper mass-information concern flagged in notes only.
- phy-12: CUSAC unplugged-detector data file records filter ~90 deg vs diagram 45 deg (at 90 no stripes expected); blocked-partner run at 45 also null. Cross-check phy-1 draft and topics/physics.md wording in final pass. "100 million" corrected to tens of millions. result.svg plots CUSAC data under non-commercial licence: check before paid use.
- QC7 open: phl-5 hook "made doubt too easy" vs Crane; phl-6 title compares without numbers (retitle?); phl-8 title "ancient" but al-Ghazali medieval; phl-13 Claude disclosure decision. Editor removed phl-8 source [12] (low-quality blog).
- QC6 open: phl-1 Bostrom footnote factors give 10^34-10^37 (draft keeps his stated figures; mention?); opn-5 Genie 4 claims unverified (TechCrunch 403); opn-8 TOPICS.md Established vs page Contested.
- phy-17: added US 988 crisis lifeline line (user confirm, same question as gli-16); "most reject survival step" softened to "several"; Carroll misattribution fixed; Tegmark current view vs 2014 book unchecked.
- phy-19: old page said common plant spiral turns 144 deg (calculated on an assumption Cooke says rarely holds; measured 139.1). 2013 "Wow!" paper unread (method from one critic).
- phy-3: "locally real" framing misleading (giving up pre-written answers does not save locality); title unchanged (user decision); 2026 test did not close detection loophole; poll was 2011.
- phy-6: "any region limited by boundary area" false as general rule (Bousso; only light-ray version); Lloyd 10^90 bits is matter alone; hook and phenomenon reason still use short "area limit" wording (QC). Physicist review of black-hole and island sections.
- phy-4: 2015 direction test used microwave sapphire resonators, not lasers; moved video script overstates precision (do not reuse); Beane squared-delay inference needs physicist. Old phy-4.svg unused.
- phy-18: Fodor says 4 of 6 checkable estimates in 2018 paper supplement misreported (unverified); added Bostrom compressed-representation line.
- QC8 open: phy-1 draft cites CUSAC unplugged run ("failed") without the 90-degree filter caveat (confirmed on live site: diagram 45, data 89.88); add caveat or lean on wall run. phy-17 crisis line: add non-US numbers? phy-16 Moderate vs mnd-2 Strong on similar question; phy-11 Established covers softer holographic claim.

## Paused again 2026-12-24 (handoff to another account; resumed on the new account)

User chose: let running agents finish, start nothing new; work resumes from another account.
- Running at this point: none. All launched agents finished and checked clean (phy-8, rel-1, rel-11, rel-12, rel-15). Check each with `bash editorial/roll.sh NAME` (prints clean or the problems); if a draft is missing or not clean, rerun that article.
- Article prompt: "Follow C:\git\RandomClaude\books\sim\editorial\ARTICLE_PROMPT.md exactly. Your article: NAME = ..., ID = ...". One Sonnet agent per article, about 6 at a time.
- Accuracy check: one agent per 6 drafted pages with editorial/QC_BRIEF.md. Pages drafted but not checked yet: phy-3, phy-4, phy-6, phy-18 (plus the five running ones once done).
- Queued: see the table above (status "queued").
- After all 73: final cross-article pass (US spelling, Carroll-post uses, phy-1 CUSAC caveat, consistent shared terms), then the user's decisions in Follow-ups, then promote drafts over docs/ with originals copied to archive/v1/, rebuild html and index.
- rel-1: no Catholic or Orthodox source on predestination; several history points via Wikipedia.
- phy-8: Barnes quoted Higgs "observed value" about half the standard figure (article uses only window endpoints); Landsman misreported, TV-knobs image was Glashow's, Diaz-Pachon overstated (all fixed).
- rel-11: Huayan "One Mind" foundation contradicts old "no base layer" claim (fixed, link reason reworded); Steinhart sentence rests on rel-26 page not a listed source (QC: cite or cut); no primary Buddhist texts read.
- rel-12: old "no stable base layer" vs Stanford standard reading (flow of experience) and Gold (mind not ultimate); page now gives both. "Ultimate reality" wording and condensed Twenty Verses quote need specialist.
- rel-15: original said sources rule out "illusory world" Sikh reading while quoting "palace of smoke"/maya; draft shows both. Heavy Wikipedia reliance (Sikh material, Jinasena quote translator unnamed); Jain-Chalmers comparison is writer reasoning. Specialist/adherent review.
- rel-26: theodicy claim not in Steinhart paper (cut); "peer-reviewed" unverified (removed, incl. rating reason). Steinhart nesting is conditional; rel-11 wording matches. Old rel-26.svg unused.
- rel-28: original errors: karma "needs no judge" (Vedanta: God dispenses), Ghazali as occasionalist (source: left open). Hunefer papyrus date softened to "more than 3,000 years ago". Final pass: recheck rel-28 Ghazali and Advaita wording against rel-5 and rel-8 drafts.
- rel-17: phenomenon rating "Contested" reads as doubt about living traditions when only the Sirius story is disputed (user decision); Kay Olan misattribution fixed (was American Yawp editor headnote); Dreaming detail via flawed Wikipedia page. Old rel-17.svg unused.
- rel-24: blog quote was cut to "a bit crude" dropping "is functionally the Mormon worldview", and implied nonbelieving author was a believer (fixed). Title still says "Mormon" (church prefers "Latter-day Saint"; user decision). Jesus-as-creator and Lucifer claims via Wikipedia. Old rel-24.svg unused.
- QC9: editor changed phy-3-delft-3-tally.svg label "Quantum theory" to "Quantum best" (85% is the maximum). Open: phy-8, phy-18 titles presuppose answers; phy-18 Fodor vs Sandberg supplement bears on 30% and 10% figures (unchecked).
- rel-3: Sefaria gives two date ranges for Sefer Yetzirah (200 BCE-200 CE and 3rd-6th c.); article gives both. Title says "Kabbalah" though Sefer Yetzirah predates it (user decision).
- rel-8: IEP gives Shankara 8th c. in one article, 9th in another (text says 8th per "many scholars"); link reason wrongly implied no school has a maker distinct from world (fixed). Karma line not checked against BS 3.2.38. rel-8-compare.svg labels nudged after last screenshot (check render). Old rel-8.svg unused.
- QC10 open: rel-12 title says "Buddhists" but covers one school (mainly Vasubandhu); rel-15 Chalmers "beings outside space-time" vs Sikh God also within (qualifier?); rel-11 Steinhart sentence cut (rel-26 now states it with source; could restore with link in final pass).
- rel-5: Preserved Tablet scope and school positions rest mainly on Wikipedia (no classical commentary); half-bracket note from writer knowledge of The Clear Quran; "program computes each frame from last" objection is writer reasoning; rel-5-step-direct.svg nudged after last screenshot. Old rel-5.svg unused.
- rel-31: STEP abstract says major events similar, ACC summary reports 18% vs 13% (p=0.027); draft reports both (health topic: human review). Original claim that occasionalism predicts a null trial cut (no source). Older reviews via Wikipedia; coverage mainly monotheist.
- tst-1: OpenAI result is one test on own models with approximate real-work matches; Opus 5.5 figures via a commentator; four sources abstract-only. Discusses Anthropic models (same disclosure question as phl-13).
- tst-4: original called unprompted sandbagging "rare"; Apollo paper v1 (no goal given) shows Claude 3.5 Sonnet 96% vs 61%, Opus 3 46% vs 30% (p=0.016 misses paper's 0.01 bar); QC confirm against v2. "One conference paper" is two. Title broader than alignment-faking evidence.
- who-3: original misread Braddon-Mitchell and Latham (discovery need not spoil research, not "our world isn't special"); original said no source addresses selection effect, Turchin does. Tegmark paragraph extends their point to motive (writer reasoning).
- who-2: original errors: Schwitzgebel credited with a list he only describes; Turchin quotes truncated ("perhaps trillions" for other purpose); Rubik's cube overstated (full solve 2 of 10, sensor cube). Voyager 3.3x run counts unclear.
- who-5: Kipping body sentence contradicts his abstract and eq. 22 (draft follows latter); "unable to run simulations is a mild point for being simulated" removed; Barrow glitches not from nesting (fixed). Link rating Weak vs None (user decision).
- who-8: Chalmers 25% and simplicity argument only via Schwitzgebel quotes of Reality+ (book not opened); "first serious attempt" and "people who've thought hardest" cut. Two cited sources are Anthropic's: human check for even-handedness (AI-disclosure question). Old who-8.svg unused.
- tst-7: PRE abstract says Claude 4.1 Opus had largest deception drop but its Table 1 shows two models higher (original repeated abstract). Eyes result now carries meta-analysis (source 17 is a research summary; paper did not open). Qur'an translation unnamed.
- who-13: CivicScience poll lacks sample size, weighting, field dates ("April 2019 to February 2026" only from Wikipedia); 41% "YouGov 2021" untraced; Yampolskiy ">99.9999999%" line may be editor text; "Ziso" not a group name per Virk. Old who-13.svg mislabeled the 22% (now unused).
- who-10: "no search found" wrong; Hippke 2020 CMB message search exists (preprint; added [21]). topics/who-runs-it.md#who-10 still says no search (topics fix list). Beane lattice test and overstatements fixed.
- QC12 open: tst-4 title "AI models fake alignment" broader than evidence; tst-4-sandbag.svg lacks "no goal given"/"multiplication" (caption has it); rel-31 rating reason "mostly came back empty" vs 2000 review counting 13 of 23 distant-healing trials positive (reword?); tst-1 link rating None also defensible; tst-4 [17] Claude 3.7 card figures unverified.
- QC11 open: "Established" phenomenon rating on religion pages could read as "the teaching is true" (rel-24 and others; consider defining it as "the teaching exists as described"). rel-8 karma line confirmed by Brahma Sutra III.2.38 with Shankara.
- QC13 open: who-13 should add Yampolskiy "pretty close" to 100% (Lex Fridman #431, 2024; Decrypt source used in who-10) so readers do not think he rejects the view; who-8 Anthropic examples + AI-drafted (disclosure decision); who-5 link Weak vs None.

## Final pass (started after all 73 qc-done)

Brief: editorial/FINAL_PASS.md. Four agents by group (agn/gli/hya/hyb; mnd/opn/phl; phy incl. phy-1 CUSAC caveat; rel/tst/who incl. who-13 Yampolskiy and rel-11 Steinhart). Promotion over docs/ waits for the user decisions above.
- Final pass phy: phy-1 now carries CUSAC 90-degree caveat, leans on 45-degree wall run (cited via phy-12 link). Open: phy-1 link reason "has data against it" (revisit?); topics/physics.md PHY-12 still lacks caveat (topics fix list).
- Final pass done: all 74 drafts check clean; pytest 25 passed. Editor fixed British spellings in 9 SVG labels (agn-4-life, gli-5-grid, gli-9-saw, hya-8 x3, hyb-4-colour x3). Titles with British spelling (user decision): agn-11 "favour", agn-5 "maths", opn-1 "maths". who-13 odds graphic lacks Yampolskiy (text has it). rel-11 Steinhart sentence restored with source.

## Published 2026-12-24

User decisions delegated to the editor (editorial/DECISIONS.md) and applied. Drafts promoted over docs/; originals in archive/v1/. HTML and index rebuilt; all 74 pages check clean; pytest 25 passed. Site-wide AI-authorship footer added to tools/template.html and tools/index.py.
