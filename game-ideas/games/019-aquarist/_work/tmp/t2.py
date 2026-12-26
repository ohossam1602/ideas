import json,re
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}; exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
def word(t,m):
    a,b=m.start(),m.end()
    while a>0 and t[a-1].isalpha() and ord(t[a-1])<0x2E80: a-=1
    while b<len(t) and t[b].isalpha() and ord(t[b])<0x2E80: b+=1
    return t[a:b],a,b
def hits(th,kind):
    p=re.compile(ns['themes'][th],re.I)
    for r in rows:
        if r['kind']!=kind or (kind=='positive' and len(r['text'] or '')<3): continue
        t=(r['text'] or '').lower().replace(chr(10),' ')
        ms=list(p.finditer(t))
        if ms: yield ('P' if kind=='positive' else 'N')+str(r['n']).lstrip('PN'),t,ms
# price praise among good reviews
pr=list(hits('price good','positive')); junk=[]
for i,t,ms in pr:
    ws=[word(t,m)[0] for m in ms]
    if all(re.search(r'scen|ocenar|escen',w) for w in ws): junk.append((i,'scenario-type'))
    elif all(w=='sale' and re.search(r'eau|bac|devient|tr[eè]s|est sale|l\'aqua',t) for w in ws): junk.append((i,'french dirty?',t[max(0,ms[0].start()-30):ms[0].end()+30]))
print('price',len(pr),junk)
for kind in ('negative','positive'):
    sv=list(hits('save',kind)); j=[]
    for i,t,ms in sv:
        ctx=[t[m.start()-14:m.end()+14] for m in ms]
        if all(re.search(r'screensaver|save (up )?(some |a lot of |your )?(money|cash)|money sav|saved? up|save the (fish|ocean|animal|planet|reef)|sav(e|ing) (the )?(fish|animals|ocean)|sparen|partida',c) for c in ctx): j.append((i,ctx[0].strip()))
    print('save',kind,len(sv),j)
