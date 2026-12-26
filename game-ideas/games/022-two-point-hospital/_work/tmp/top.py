import json,sys
sys.stdout.reconfigure(encoding="utf-8")
kind=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); cap=int(sys.argv[4])
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r['kind']==kind]
rows.sort(key=lambda r:-r['helpful'])
for r in rows[a:b]:
    t=' '.join(r['text'].split())
    print(f"[{r['n']} | {r['date'][:7]} | {r['hours_then']} h | {r['language']} | helpful {r['helpful']}] {t[:cap]}")
    print()
