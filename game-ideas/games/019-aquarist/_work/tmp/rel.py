import json,re,collections
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}
exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and len(r['text'] or '')>=3]
p=re.compile(ns['themes']['relax'],re.I)
bad=[];tot=0
for r in pos:
    t=(r['text'] or '').lower()
    ms=list(p.finditer(t))
    if not ms: continue
    tot+=1
    ok=False
    for m in ms:
        a=m.start()
        while a>0 and t[a-1].isalpha() and ord(t[a-1])<0x2E80: a-=1
        b=m.end()
        while b<len(t) and t[b].isalpha() and ord(t[b])<0x2E80: b+=1
        w=t[a:b]
        if not re.match(r'.*(pflanz|ganz|nutz|putz|dozen|lizenz|setz|sitz|ecosystem|sakın|zufrieden)',w) or w in ('zen',): ok=True
    if not ok: bad.append(("P"+str(r["n"]).lstrip("P"), sorted({t[m.start()-12:m.end()+6] for m in ms})[:2]))
print(tot,len(bad),bad[:30])
