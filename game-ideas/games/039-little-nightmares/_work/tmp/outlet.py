import os, re, glob, sys, html
sys.stdout.reconfigure(encoding="utf-8")
D = r"D:\Omar Games\games\039-little-nightmares"
W = os.path.join(D, "_work")

def norm(s):
    s = html.unescape(s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s).lower()
    return s

src = {}
for pat in (("pages", "*.txt"), ("steam", "*.md")):
    for f in glob.glob(os.path.join(W, *pat)):
        src[os.path.basename(f)[:46]] = norm(open(f, encoding="utf-8", errors="replace").read())

for f in sorted(glob.glob(os.path.join(D, "[01][0-9]-*.md"))):
    if os.path.basename(f).startswith("12"):
        continue
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for m in re.finditer(r'"([^"\n]{8,400})"', line):
            q = m.group(1)
            if len(q.split()) < 4:
                continue
            after = line[m.end():m.end() + 60]
            before = line[max(0, m.start() - 70):m.start()]
            if re.search(r"^[^\"]{0,30}\b[PN]\d{1,4}\b", after):
                continue
            pieces = [p.strip(" .,!?;:-") for p in re.split(r"\.\.\.|…", norm(q)) if p.strip(" .,!?;:-")]
            hits = [k for k, t in src.items() if all(p in t for p in pieces)]
            print("%s:%d | %s [[%s]] %s | %s" % (os.path.basename(f)[:2], i, before[-55:], q[:70], after[:45], ",".join(h[:34] for h in hits[:3]) or "-"))
