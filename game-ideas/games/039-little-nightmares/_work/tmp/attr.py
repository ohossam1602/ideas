import json, re, sys, os, glob
sys.stdout.reconfigure(encoding="utf-8")
D = r"D:\Omar Games\games\039-little-nightmares"
revs = {}
for line in open(os.path.join(D, "_work", "reviews", "raw.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    revs[r["n"]] = r

def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\[/?[a-z0-9=]+\]", " ", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s

def parts_in(q, text):
    pieces = [p.strip(" .,!?;:-") for p in re.split(r"\.\.\.|…|\[\.\.\.\]", q)]
    t = norm(text)
    return all(norm(p) in t for p in pieces if p)

pat = re.compile(r'"([^"\n]{4,400})"\s*(?:\(([^()\n]{0,60}?\b[PN]\d{1,4}\b[^()\n]{0,60})\))')
total = bad = 0
for f in sorted(glob.glob(os.path.join(D, "[01][0-9]-*.md"))):
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for m in pat.finditer(line):
            q, tail = m.group(1), m.group(2)
            ids = re.findall(r"\b([PN]\d{1,4})\b", tail)
            total += 1
            if "translated" in tail.lower() or "translat" in line[max(0, m.start()-60):m.start()].lower():
                continue
            if not any(k in revs and parts_in(q, revs[k]["text"]) for k in ids):
                bad += 1
                where = [k for k, r in revs.items() if parts_in(q, r["text"])][:5]
                print(os.path.basename(f), i, "|", q[:90], "| said", ids, "| found in", where)
        # helpful-vote claims: "(N404, 139 found it helpful)" / "(N40, 246 votes)"
        for m in re.finditer(r"\b([PN]\d{1,4}),\s*(\d+)\s*(?:votes|found it helpful|helpful)", line):
            k, v = m.group(1), int(m.group(2))
            if k not in revs or revs[k]["helpful"] != v:
                print(os.path.basename(f), i, "| VOTES", k, v, "real", revs.get(k, {}).get("helpful"))
print("attributed quotes", total, "not at the named review", bad)
