import re, sys, glob, json, os
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
W = B + "_work/"

def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).lower()

corpus = []
for f in glob.glob(W + "pages/*.txt") + glob.glob(W + "steam/*") + glob.glob(W + "remaster-*.txt"):
    corpus.append(open(f, encoding="utf-8", errors="replace").read())
reviews = {}
for l in open(W + "reviews/raw.jsonl", encoding="utf-8"):
    e = json.loads(l)
    reviews[str(e["n"])] = e["text"]
    corpus.append(e["text"])
for f in glob.glob(W + "remaster-*.txt"):
    for l in open(f, encoding="utf-8"):
        m = re.match(r"\[(R[A-Z]?\d+)[+-]? \|[^\]]*\] ?(.*)", l)
        if m:
            reviews[m.group(1)] = m.group(2)
big = norm(" \n ".join(corpus))

files = sorted(glob.glob(B + "0*.md") + glob.glob(B + "10*.md") + glob.glob(B + "11*.md"))
misses, wrongref, total = [], [], 0
for f in files:
    name = os.path.basename(f)[:2]
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        line2 = line.replace("\u201c", '"').replace("\u201d", '"')
        for m in re.finditer(r'"([^"\n]*)"', line2):
            q = m.group(1)
            if len(q.split()) > 3:
                continue
            total += 1
            nq = norm(q).strip(" .,!?;:")
            after = line2[m.end():m.end() + 70]
            ref = re.match(r"\s*\(([^)]*)\)", after)
            translated = ref is not None and "translated" in ref.group(1)
            if nq not in big:
                misses.append((name, i, q, after[:40].strip()))
            elif ref and not translated:
                ids = re.findall(r"\b(R[A-Z]?\d+|[PN]\d+)\b", ref.group(1))
                if ids and not any(nq in norm(reviews.get(x, "")) for x in ids):
                    wrongref.append((name, i, q, ",".join(ids)))
print("short quotes:", total)
print("NOT FOUND in any collected text:")
for x in misses:
    print("  %s:%d  %r  %s" % x)
print("NOT in the cited review:")
for x in wrongref:
    print("  %s:%d  %r  (%s)" % x)
