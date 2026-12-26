import sys, json, textwrap
sys.stdout.reconfigure(encoding="utf-8")
want = sys.argv[2:]
d = {}
for l in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(l)
    d[r.get("n")] = r
for w in want:
    r = d.get(w)
    if not r: print(w, "not found"); continue
    t = r.get("text") or r.get("review") or ""
    print(f"[{w}] {({k:v for k,v in r.items() if k in ("date","hours_then","language","helpful","refunded")})}\n{t}\n")
