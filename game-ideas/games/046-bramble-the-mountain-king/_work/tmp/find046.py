import json,sys,re,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
rows=[json.loads(l) for l in open(r"D:\Omar Games\games\046-bramble-the-mountain-king\_work\reviews\raw.jsonl",encoding='utf-8')]
mx=int(sys.argv[1]); w=int(sys.argv[2])
for p in sys.argv[3:]:
    print('=====',p)
    n=0
    for r in rows:
        t=r.get('text') or ''
        m=re.search(p,t,re.I)
        if m:
            s=max(0,m.start()-w); e=min(len(t),m.end()+w)
            print(r['n'],'|',t[s:e].replace('\n',' '))
            n+=1
        if n>=mx: break
