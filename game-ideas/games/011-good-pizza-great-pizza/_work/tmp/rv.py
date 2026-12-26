import json,sys
sys.stdout.reconfigure(encoding='utf-8')
want=sys.argv[1:]
data={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); data[r['n']]=r
for n in want:
    r=data.get(n)
    if not r: print(n,'NOT FOUND'); continue
    t=r['text'].replace('\n',' ')
    print(f"[{n} {r['date']} {r['language']} helpful {r['helpful']} h_total {r['hours_total']}] {t[:700]}")
