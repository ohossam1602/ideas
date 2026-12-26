import io,sys,json,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R={}
for l in open('D:/Omar Games/games/026-garden-life-a-cozy-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
W=110
for a in sys.argv[1:]:
    n,k=a.split(':',1)
    t=' '.join(R[n]['text'].split())
    m=re.search(k,t,re.I) if k else None
    if m:
        print(n,R[n]['date'][:7],'|',t[max(0,m.start()-W):m.end()+W])
    else:
        print(n,R[n]['date'][:7],'| [no match]',t[:2*W])
