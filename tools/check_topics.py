import re, sys, glob, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ok = {}
for f in glob.glob(S + "/sources/**/*.tsv", recursive=True):
    for l in open(f, encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        if len(p) >= 2 and p[0] == "200": ok[p[1].strip()] = p[2] if len(p) > 2 else ""
FIELDS = ["What it is", "Why it might point to a simulation", "Best counterargument", "Evidence label", "Sources", "Deep-dive questions"]
LABELS = {"Established", "Contested", "Anecdotal", "Speculation"}
files = sys.argv[1:] or sorted(glob.glob(S + "/topics/*.md"))
tot = 0
for f in files:
    t = open(f, encoding="utf-8").read()
    parts = re.split(r"(?m)^### ", t)[1:]
    print(f"\n== {os.path.basename(f)}: {len(parts)} blocks, {len(t)} chars")
    for p in parts:
        name = p.split("\n", 1)[0].strip()
        p = re.split(r"(?m)^#{1,2} ", p)[0]
        if "**What it is" not in p: print("  NOTOPIC", name); continue
        tot += 1
        bad = [x for x in FIELDS if f"**{x}:**" not in p]
        lab = re.search(r"\*\*Evidence label:\*\*\s*(.+)", p); lab = lab.group(1).strip() if lab else "?"
        if lab not in LABELS: bad.append("label=" + lab)
        s = re.search(r"\*\*Sources:\*\*(.*?)(?=\n- \*\*|\Z)", p, re.S)
        u = re.findall(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", s.group(1)) if s else []
        if not 2 <= len(u) <= 4: bad.append(f"links={len(u)}")
        print(f"  {name} [{lab}]", " !! " + "; ".join(bad) if bad else "")
    for x in set(re.findall(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", t)):
        if x not in ok: print("  UNOPENED", x)
print("\nTOPICS", tot, "| opened URLs", len(ok))
