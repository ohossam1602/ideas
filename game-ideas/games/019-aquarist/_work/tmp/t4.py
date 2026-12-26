import json,re
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}; exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(ns['themes']['time/clock'],re.I)
for kind in ('negative','positive'):
    n=0
    for r in rows:
        if r['kind']!=kind or (kind=='positive' and len(r['text'] or '')<3): continue
        t=(r['text'] or '').replace(chr(10),' ')
        m=p.search(t.lower())
        if not m: continue
        n+=1
        print(('P' if kind=='positive' else 'N')+str(r['n']).lstrip('PN'),t[max(0,m.start()-45):m.end()+40])
    print(kind,n)
