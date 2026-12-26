import sys, json, re, glob, os, io
sys.stdout.reconfigure(encoding="utf-8")
W = sys.argv[1]
phr = json.load(open(sys.argv[2], encoding="utf-8"))
def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2026", "...")
    return re.sub(r"\s+", " ", s).strip().lower()
texts = []
for line in open(W + "/reviews/raw.jsonl", encoding="utf-8"):
    try: d = json.loads(line)
    except Exception: continue
    texts.append(("review " + str(d.get("n")), norm((d.get("text") or "") + " ||DEV|| " + (d.get("developer_answer") or ""))))
for f in glob.glob(W + "/pages/*.txt") + glob.glob(W + "/steam/*.md") + glob.glob(W + "/steam/*.json"):
    texts.append((os.path.basename(f), norm(open(f, encoding="utf-8", errors="replace").read())))
for p in phr:
    n = norm(p)
    hits = [(k, t) for k, t in texts if n in t]
    if hits:
        k, t = hits[0]; i = t.find(n)
        print("OK  [%s] (%d sources) %s :: ...%s..." % (p[:60], len(hits), k, t[max(0, i-60):i+len(n)+60]))
        continue
    words = n.split()
    found = False
    for size in (6, 5, 4, 3):
        if len(words) < size: continue
        for s in range(0, len(words) - size + 1):
            frag = " ".join(words[s:s+size])
            h = [(k, t) for k, t in texts if frag in t]
            if h:
                k, t = h[0]; i = t.find(frag)
                print("PART[%s] '%s' in %s (%d) :: ...%s..." % (p[:60], frag, k, len(h), t[max(0, i-120):i+len(frag)+120]))
                found = True
                break
        if found: break
    if not found:
        print("NO  [%s]" % p[:80])
