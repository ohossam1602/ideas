import json,re,sys
base='/home/user/gmwork/games/091-grounded/_work/'
R=[json.loads(l) for l in open(base+'reviews/raw.jsonl',encoding='utf8')]
news=open(base+'steam/news.md',encoding='utf8').read().split('\n')
W=int(sys.argv[1]); M=int(sys.argv[2])
for pat in sys.argv[3:]:
    rx=re.compile(pat,re.I); hits=[]
    for r in R:
        if not r['n']: continue
        t=re.sub(r'\s+',' ',r['text'])
        for m in rx.finditer(t):
            hits.append((r['n'],t[max(0,m.start()-W):m.end()+W])); break
    nn=[]
    date=''
    for l in news:
        if l.startswith('### '): date=l[4:14]
        m=rx.search(l)
        if m: nn.append((date,l[max(0,m.start()-W):m.end()+W]))
    print('##',pat,'| reviews',len(hits),'| news',len(nn))
    for a,b in nn[:M]: print('  ',a,':',b)
    for a,b in hits[:M]: print('  ',a,':',b)
