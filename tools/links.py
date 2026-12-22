import re,os,sys,glob
root=sys.argv[1]; bad=n=0
def anchors(p):
    s=open(p,encoding="utf-8").read(); a=set(re.findall(r'<a id="([^"]+)"',s))
    for h in re.findall(r"(?m)^#+ (.*)$",s):
        h=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",h).lower()
        a.add(re.sub(r"[^\w\- ]","",h).replace(" ","-"))
    return a
fs=[root+"/TOPICS.md"]+glob.glob(root+"/topics/*.md")
for f in fs:
    for u in re.findall(r"\]\((?!http)([^)]+)\)",open(f,encoding="utf-8").read()):
        n+=1; p,_,h=u.partition("#"); q=os.path.normpath(os.path.join(os.path.dirname(f),p)) if p else f
        if not os.path.exists(q) or (h and h not in anchors(q)): bad+=1; print("BAD",f,u)
print(len(fs),"files",n,"internal links",bad,"bad")
