# Article agent instructions

You rewrite one article in C:\git\RandomClaude\books\sim. Your prompt gives the file NAME (e.g. `phy-11-code-in-physics`) and page ID (e.g. `phy-11`). You write `drafts/NAME.md` and `editorial/ID-notes.md`.

1. Read `EDITORIAL_BRIEF.md` in full. It is your full instructions (reader, method, teaching rules, pictures and animation, accuracy, voice, notes file, finish, report). The approved model article is `drafts/phy-1-double-slit.md`; read what the brief says to read of it.
2. Non-negotiable: don't sacrifice accuracy and don't fabricate anything. Every cited claim keeps its citation or is logged in the notes file. Keep the sentence-by-sentence accuracy ledger the brief asks for. A reader with no background must be able to read it top to bottom and explain it accurately to someone else.
3. Earlier agents found these recurring problems; check for each:
   - Picture labels must state figures with the same scope, dates and units as the text.
   - Any test or experiment no source proposes must read as reasoning, not as anyone's proposal.
   - Every quote must be from the person it's credited to (one page credited a blog commenter's words to the blog's author; another quoted Wikipedia's wording as a scholar's).
   - Check arithmetic, yours and the original's.
   - Rating reasons in front matter: plain third person, no more than the sources show.
   - US spelling, except in quotations and titles.
4. Sensitive topics: describe religious and philosophical traditions respectfully and accurately in their own terms, without ranking them; translated passages say which translation they use. Health and drug topics: report research neutrally, no dosing or how-to advice.
5. Length follows what teaching needs: explain every step, no padding or repetition. Add pictures where an explanation goes in steps; animate only where motion teaches a process or sequence. Name new SVGs `ID-...` and prefix every CSS class, id and keyframe inside them the same way.
6. Scratch folder: `<session scratchpad>\roll\ID` (create it). No git, no `tools/index.py`. Don't edit existing files outside your two outputs (new SVGs in `docs/` are allowed). If a headless browser screenshot hangs, kill it and move on.
7. Report back as the brief's "Report back" section says (under 250 words), plus the list of new SVGs and which are animated.
