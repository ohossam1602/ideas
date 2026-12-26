import json,re,sys,collections
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
src=open(sys.argv[1],encoding='utf-8').read()
g={}; exec(src.split('res=collections')[0].replace('rows=[json.loads(l) for l in open(sys.argv[1],encoding=\'utf-8\')]',''),g)
want=sys.argv[2:]
letters=r"[^\s.,;:!?()\[\]\"'/*\-–—…“”«»。，、！？（）]*"
for t,p in g['themes'].items():
    if t not in want: continue
    rx=re.compile(p,re.I)
    for kind in ('negative','positive'):
        c=collections.Counter(); n=0
        for r in rows:
            if r['kind'][:1]!=kind[:1]: continue
            tx=(r.get('text') or '').lower()
            if len(tx)<3: continue
            found=set()
            for m in rx.finditer(tx):
                a=m.start(); b=m.end()
                while a>0 and re.match(letters+'$',tx[a-1]) and tx[a-1].strip(): a-=1
                while b<len(tx) and re.match(letters+'$',tx[b]) and tx[b].strip(): b+=1
                found.add(tx[a:b][:30])
            if found: n+=1
            c.update(found)
        print(t,kind,n,dict(c.most_common()))
