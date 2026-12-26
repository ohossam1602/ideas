import json,sys,datetime,re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
rows=[json.loads(l) for l in open(r'../reviews/raw.jsonl',encoding='utf-8') if l.strip()]
def m(r):
    d=r['date']
    return datetime.datetime.fromtimestamp(d,datetime.timezone.utc).strftime('%Y-%m') if isinstance(d,(int,float)) else str(d)[:7]
for a in sys.argv[1:]:
    mon,v=a.split(':')
    hit=[r for r in rows if m(r)==mon and str(r['helpful'])==v]
    print(a,'->',[(r['n'],r['language'],' '.join(r['text'].split())[:150]) for r in hit][:2])
