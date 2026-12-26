import io, json, sys
sys.stdout.reconfigure(encoding="utf-8")
cap = int(sys.argv[2]); want = sys.argv[3:]
R = {}
for l in io.open(sys.argv[1], encoding="utf-8"):
    d = json.loads(l); R[d["n"]] = d
for n in want:
    d = R.get(n)
    if not d: print(n, "NOT FOUND"); continue
    t = " ".join((d.get("text") or "").split())
    print(f"--- {n} {d.get('date')} {d.get('language')} h={d.get('hours_total')} helpful={d.get('helpful')}: {t[:cap]}")
    a = d.get("developer_answer")
    if a: print("    DEV:", " ".join((a if isinstance(a, str) else json.dumps(a, ensure_ascii=False)).split())[:cap])
