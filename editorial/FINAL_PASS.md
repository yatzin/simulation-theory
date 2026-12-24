# Final cross-article pass

You are doing the last pass over rewritten drafts in C:\git\RandomClaude\books\sim before they replace the published pages. Every draft in your group has already been written and accuracy-checked. Your job is consistency, not rewriting.

Edit only `drafts/` (the .md, then rebuild the .html) and `editorial/` notes. Do not touch `docs/`, `sources/`, `topics/`, `tools/`, or git. Do not change titles, ids, covers or rating values; those wait for the user.

## 1. US spelling

Change British spellings to US in the article's own prose, alt text and captions: colour, behaviour, favour, honour, centre, metre, analyse, organise, realise, recognise, summarise, criticise, characterise, defence, offence, licence (noun), sceptic, programme (except a TV or research "programme" proper name), travelled, modelled, signalled, labelled, judgement, grey, whilst, amongst, maths, and similar -ise/-our/-re forms.

Leave unchanged:
- anything inside quotation marks or a block quote
- titles of books, papers, articles and organizations, including in the Sources list
- URLs, file names and ids (for example `who-10-signalling-and-escape`)
- the front-matter `title:` line (title changes wait for the user; if the title has a British spelling, list it in your report)

"Towards" and "among" are fine either way; change "towards" to "toward" only in the article's own prose.

## 2. Cross-page consistency

- If a draft quotes or paraphrases Sean Carroll from a blog post, check that the words are Carroll's and not a commenter's (mnd-11's notes record that earlier quotes were a commenter's). Report any doubtful case; fix only if the notes of another draft already settle it.
- If a draft describes Steinhart's endless nested simulations, it should match drafts/rel-26-simulation-religion.md: conditional (if our universe is plausibly simulated, every deeper one is equally plausible), and his own step beyond Bostrom.
- Measurement, observer and entanglement wording in physics passages should not contradict drafts/phy-1-double-slit.md.
- Links between drafts (`other-page.html`) must point at pages that exist in `docs/`.

Do the group-specific items in your launch prompt.

## 3. Finish

For each draft you changed: run `python tools/build.py drafts/NAME.md` and `python tools/check.py drafts/NAME.md` (rerun up to 3 times if it says a source did not open) until it prints `clean`. Add a `## Final pass` section to `editorial/ID-notes.md` listing what you changed (a count of spelling fixes is enough; list consistency changes one per line).

Report back in under 250 words: pages changed, spelling fixes count, consistency changes, anything you left for the user (with page and reason), and the check result.
