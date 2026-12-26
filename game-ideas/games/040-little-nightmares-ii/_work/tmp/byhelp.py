import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
want={int(x):None for x in sys.argv[1].split(',')}
keys=sys.argv[2].split('|')
for r in R:
    if r['helpful'] in want:
        t=re.sub(r'\s+',' ',r['text'])
        hits=[]
        for k in keys:
            i=t.find(k)
            if i>=0: hits.append(t[max(0,i-60):i+120])
        print(r['n'],r['kind'][:3],r['helpful'],r['language'],len(t),'|',(' // '.join(hits) if hits else t[:160]))
