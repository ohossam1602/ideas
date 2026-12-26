import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rows[d['n']]=d
args=sys.argv[1:]
for a in args:
    n,_,pat=a.partition(':')
    r=rows[n]; t=re.sub(r'\s+',' ',r['text'])
    if pat:
        m=re.search(pat,t,re.I)
        s=t[max(0,m.start()-120):m.end()+120] if m else 'PATTERN NOT FOUND: '+t[:200]
    else: s=t[:400]
    print(f"[{n}] {r['date']} {r['hours_total']}h {r['language']} | {s}")
