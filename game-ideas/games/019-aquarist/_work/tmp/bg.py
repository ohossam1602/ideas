import json,re
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}
exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(ns['themes']['bugs'],re.I)
clean=re.compile(ns['themes']['bugs'].replace(r'plant(e|é)',r'planté\b'),re.I)
for k in ('negative','positive'):
    s=[r for r in rows if r['kind']==k]
    a=[r for r in s if p.search((r['text'] or '').lower())]; b=[r for r in s if clean.search((r['text'] or '').lower())]
    print(k,len(a),'without plantes/planted:',len(b))
