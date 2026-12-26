import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rows[d['n']]=d
for a in sys.argv[1:]:
    n,_,mx=a.partition(':')
    r=rows[n]; t=re.sub(r'\s+',' ',r['text'])
    print(f"[{n}] {r['date']} {r['hours_total']}h {r['language']} | {t[:int(mx or 700)]}")
