import sys, json, re, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
rx = re.compile(sys.argv[1], re.I)
width = int(sys.argv[2]) if len(sys.argv) > 2 else 140
limit = int(sys.argv[3]) if len(sys.argv) > 3 else 40
only = sys.argv[4] if len(sys.argv) > 4 else ""
n = pos = neg = 0
seen = set()
rows = []
for line in open("reviews/raw.jsonl", encoding="utf-8"):
    try: r = json.loads(line)
    except Exception: continue
    t = r.get("text") or ""
    k = r.get("n") or ""
    m = rx.search(t)
    if not m or k in seen: continue
    seen.add(k)
    if k.startswith("P"): pos += 1
    else: neg += 1
    if only and not k.startswith(only): continue
    rows.append((k, str(r.get("date") or r.get("when") or "")[:10], r.get("helpful"), t[max(0, m.start()-width):m.end()+width].replace("\n", " ")))
print(f"positive {pos}, negative {neg}")
for k, d, h, s in rows[:limit]:
    print(k, d, "helpful", h, "|", s)
