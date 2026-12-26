import json,re,sys
base=r'D:/Omar Games/games/015-farming-simulator-25'
revs={}
for l in open(base+'/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); k=('P' if str(r.get('kind','')).lower().startswith('p') else 'N')
    revs[str(r['n'])]=r
keys=list(revs)[:3]
def get(c):
    n=c[1:]
    r=revs.get(c) or revs.get(n)
    return r
f=sys.argv[1]; width=int(sys.argv[2]); only=set(sys.argv[3].split(',')) if len(sys.argv)>3 else None
text=open(base+'/'+f,encoding='utf-8').read()
seen=set()
for i,line in enumerate(text.split('\n'),1):
    for m in re.finditer(r'\b([PN])(\d{1,4})\b',line):
        c=m.group(0)
        if c in seen or (only and c not in only): continue
        seen.add(c)
        ctx=line[max(0,m.start()-160):m.start()].strip()
        r=get(c)
        if not r: print(f'{i} {c}: NOT FOUND'); continue
        t=' '.join(str(r.get('text',r.get('review',''))).split())
        kind=str(r.get('kind'))[:3]
        print(f'{i} {c}({kind},{str(r.get("language"))[:3]}) CLAIM: ...{ctx[-150:]}\n    REV: {t[:width]}')
