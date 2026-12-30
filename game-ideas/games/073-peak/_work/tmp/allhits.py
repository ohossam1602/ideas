import json,re,sys,random
R=[json.loads(l) for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl')]
f,kind,w,mx=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); want=sys.argv[5].split(',')
R=[r for r in R if r.get('text') and r['kind'][0]==kind]
random.seed(11)
for l in open(f):
    a,b=l.rstrip('\n').split('\t'); 
    if a.split()[0] not in want: continue
    rx=re.compile(b,re.I); h=[(r,rx.search(r['text'])) for r in R]; h=[x for x in h if x[1]]
    print(f"\n== {a}: {len(h)}")
    if len(h)>mx: h=random.sample(h,mx)
    for r,m in h: print(r['n'],r['date'][2:7],re.sub(r'\s+',' ',r['text'][max(0,m.start()-w):m.end()+w]))
