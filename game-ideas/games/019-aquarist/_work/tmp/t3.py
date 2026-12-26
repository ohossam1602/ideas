import json,re,collections
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}; exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(ns['themes']['fish/graphics pretty'],re.I)
other=[];only=[]
for r in rows:
    if r['kind']!='positive' or len(r['text'] or '')<3: continue
    t=(r['text'] or '').lower().replace(chr(10),' ')
    ms=list(p.finditer(t))
    if not ms: continue
    i='P'+str(r['n']).lstrip('P')
    if all(m.group()=='pretty' or (m.group()=='美' and t[max(0,m.start()-1):m.end()]=='完美') for m in ms):
        only.append((i,[t[m.start():m.end()+18] for m in ms]))
    else: other.append(i)
print(len(only)+len(other),'only pretty/perfect:',len(only))
for i,x in only: print(i,' | '.join(x))
