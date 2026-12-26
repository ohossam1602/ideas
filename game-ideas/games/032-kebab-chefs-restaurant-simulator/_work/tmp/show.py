import json,re,sys
rows={json.loads(l)['n']:json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8') if l.strip()}
for spec in sys.argv[1:]:
    k,_,pat=spec.partition(':')
    r=rows[k]; t=r['text'].replace('\n',' ')
    if pat:
        ms=list(re.finditer(pat,t,re.I))
        out=' | '.join(t[max(0,m.start()-150):m.end()+150] for m in ms[:3]) if ms else 'NOMATCH(%s) %s'%(pat,t[:250])
    else: out=t[:600]
    print(k,r['language'],r['date'],len(t),'::',out)
