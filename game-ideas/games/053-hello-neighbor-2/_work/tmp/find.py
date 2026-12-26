import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
fd = Path(r"D:\Omar Games\games\053-hello-neighbor-2")
pat = re.compile(sys.argv[1], re.I)
w = int(sys.argv[2]) if len(sys.argv) > 2 else 110
kind = sys.argv[3] if len(sys.argv) > 3 else ""
n = 0
for line in (fd/"_work"/"reviews"/"raw.jsonl").read_text("utf-8", "replace").splitlines():
    r = json.loads(line)
    if not r.get("n") or (kind and not r["n"].startswith(kind)): continue
    t = (r.get("text") or "").replace("\n", " / ")
    m = pat.search(t)
    if m:
        n += 1
        a, b = max(0, m.start()-w), min(len(t), m.end()+w)
        print(f"{r['n']} ({r['language'][:4]}, {r['date']}, {r['helpful']}): ...{t[a:b]}...")
print("==", n, "reviews")
