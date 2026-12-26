import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
P=r"D:/Omar Games/games/012-cooking-simulator/_work/reviews/raw.jsonl"
rows={r['n']:r for r in (json.loads(l) for l in open(P,encoding='utf-8') if l.strip())}
lim=int(sys.argv[1])
for n in sys.argv[2:]:
    r=rows.get(n)
    if not r: print(n,'??'); continue
    print(f"[{n} {r['date']} {r['hours_then']}h {r['language']} helpful {r['helpful']}] "+re.sub(r'\s+',' ',r['text'])[:lim]); print()
