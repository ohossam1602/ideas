import json,re,collections
src=open('C:/Users/ahdeb/AppData/Local/Temp/claude/s/970169445159/scratchpad/aquarist019/count.py',encoding='utf-8').read()
ns={}
exec(src[src.index('themes={'):src.index('res=collections')],ns)
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
def words(p,t):
    out=[]
    for m in p.finditer(t):
        a,b=m.start(),m.end()
        while a>0 and t[a-1].isalpha() and ord(t[a-1])<0x2E80: a-=1
        while b<len(t) and t[b].isalpha() and ord(t[b])<0x2E80: b+=1
        out.append(t[a:b])
    return out
for th in ['relax','fish/graphics pretty','price good','real aquarium substitute','bugs','save','time/clock','dad','toilet','realism','developer good','addict','music','repetitive/tedious','algae/clean','learn/educational','tutorial']:
    p=re.compile(ns['themes'][th],re.I)
    c=collections.Counter()
    for r in rows:
        for w in set(words(p,(r['text'] or '').lower())): c[w]+=1
    print(th,'::',', '.join(f'{w} {n}' for w,n in c.most_common(22)))
