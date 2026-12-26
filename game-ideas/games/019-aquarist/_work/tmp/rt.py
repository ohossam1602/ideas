import json,re
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}
exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(ns['themes']['real aquarium substitute'],re.I)
tot=[];junk=[]
for r in rows:
    if r['kind']!='positive' or len(r['text'] or '')<3: continue
    t=r['text'].lower(); ms=list(p.finditer(t))
    if not ms: continue
    i='P'+str(r['n']).lstrip('P'); tot.append(i)
    words=[]
    for m in ms:
        a,b=m.start(),m.end()
        while a>0 and t[a-1].isalpha() and ord(t[a-1])<0x2E80: a-=1
        while b<len(t) and t[b].isalpha() and ord(t[b])<0x2E80: b+=1
        words.append(t[a:b])
    if all(('irl' in w and w!='irl') or w.startswith('gerçek') for w in words): junk.append((i,words[0]))
print(len(tot),len(junk),junk)
