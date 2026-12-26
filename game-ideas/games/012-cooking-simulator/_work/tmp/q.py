import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
rows={r['n']:r for r in (json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip())}
W=int(sys.argv[1])
for a in sys.argv[2:]:
    n,_,key=a.partition(':')
    r=rows.get(n)
    if not r: print(n,'??'); continue
    t=re.sub(r'\s+',' ',r['text'])
    i=t.lower().find(key.lower()) if key else 0
    if i<0: s='!!KEY NOT FOUND!! '+t[:W*2]
    else: s=t[max(0,i-W):i+W*2]
    print(f"[{n} {r['language']} {r['hours_then']}h h{r['helpful']}{' REF' if r['refunded'] else ''} {r['date'][:7]}] {s}")
