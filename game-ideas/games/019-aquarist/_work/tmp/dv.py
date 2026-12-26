import json,re,random
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}; exec(src[src.index('themes={'):src.index('res=collections')],ns)
p=re.compile(ns['themes']['developer good'],re.I)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
hit=[r for r in rows if r['kind']=='positive' and len(r['text'] or '')>=3 and p.search(r['text'])]
print(len(hit))
random.seed(3)
for r in random.sample(hit,16):
    t=r['text'].replace(chr(10),' '); m=p.search(t)
    print('P'+str(r['n']).lstrip('P'),'|',t[max(0,m.start()-70):m.end()+90])
