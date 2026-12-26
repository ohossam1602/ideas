import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/020-electrician-simulator/_work/'
rows=[json.loads(l) for l in open(base+'reviews/raw.jsonl',encoding='utf-8')]
pat=re.compile(sys.argv[1],re.I)
width=int(sys.argv[2]) if len(sys.argv)>2 else 160
limit=int(sys.argv[3]) if len(sys.argv)>3 else 60
n=0;hits=set()
for r in rows:
    t=r.get('text') or ''
    for m in pat.finditer(t):
        hits.add(r['n'])
        n+=1
        if n<=limit:
            a=max(0,m.start()-width);b=min(len(t),m.end()+width)
            print(r['n'],r.get('language'),r.get('date'),'h'+str(r.get('helpful')),'|',t[a:b].replace('\n',' '))
print('places',n,'reviews',len(hits),sorted(hits,key=lambda x:(x[0],int(x[1:]))))
