import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
want=[a for a in sys.argv[1:] if a[0] in "NP"]
limit=int(next((a[2:] for a in sys.argv[1:] if a.startswith("--")),"100000"))
rows={}
for l in open(r"D:\Omar Games\games\057-untitled-goose-game\_work\reviews\raw.jsonl",encoding="utf-8",errors="replace"):
    try: r=json.loads(l)
    except ValueError: continue
    if r.get("n") in want: rows[r["n"]]=r
for w in want:
    r=rows.get(w)
    if not r: print("==",w,"not there"); continue
    meta={k:v for k,v in r.items() if k not in("text","developer_answer")}
    print("==",w,meta); print((r.get("text") or "")[:limit]); print()
