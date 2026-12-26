import json, re, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
base = "D:/Omar Games/games/049-gylt/"
R = {}
for l in open(base + "_work/reviews/raw.jsonl", encoding="utf-8", errors="replace"):
    try: r = json.loads(l)
    except ValueError: continue
    if r.get("n"): R[r["n"]] = r["text"]
def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s).lower().strip(" .,!?;:")
    return s
checked = bad = 0
for f in sorted(glob.glob(base + "[01]*.md")):
    for line in open(f, encoding="utf-8"):
        for m in re.finditer(r'"([^"]{6,300})"\s*\(([^)]*?\b[PN]\d+[^)]*)\)', line):
            q, ref = m.group(1), m.group(2)
            nums = re.findall(r"\b[PN]\d+\b", ref)
            if "translated" in ref or "translated" in line[m.end():m.end()+30]: continue
            checked += 1
            ok = any(norm(q) in norm(R.get(n, "")) for n in nums)
            if not ok:
                bad += 1
                print(f.split("/")[-1].split("\\")[-1], "|", q[:110], "|", ref[:40])
print("checked", checked, "not in the named review:", bad)

print("--- quotes that are in another review than the ones named on the line")
allR = {n: norm(t) for n, t in R.items()}
for f in sorted(glob.glob(base + "[01]*.md")):
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        nums = re.findall(r"\b[PN]\d+\b", line)
        if not nums: continue
        for q in re.findall(r'"([^"]{8,300})"', line):
            nq = norm(q)
            if len(nq.split()) < 2: continue
            holders = [n for n, t in allR.items() if nq in t]
            if holders and not set(holders) & set(nums):
                print(f.replace("\\","/").split("/")[-1], i, "|", q[:90], "| line has", nums[:4], "| found in", holders[:4])
