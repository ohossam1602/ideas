import json, sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
fd = Path(r"D:\Omar Games\games\053-hello-neighbor-2")
want = sys.argv[1:]
full = "--full" in want
want = [w for w in want if w != "--full"]
for line in (fd/"_work"/"reviews"/"raw.jsonl").read_text("utf-8", "replace").splitlines():
    r = json.loads(line)
    if r.get("n") in want:
        t = (r.get("text") or "").replace("\n", " / ")
        print(r["n"], {k: r[k] for k in r if k not in ("text", "n", "developer_answer")}, "\n   ", t if full else t[:1500])
        if r.get("developer_answer"): print("   DEV:", r["developer_answer"][:600])
