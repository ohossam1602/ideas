import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
rev={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); rev[j['n']]=j
spec=json.load(open(sys.argv[1],encoding='utf-8'))
for n,kw,w in spec:
    j=rev[n]; t=j['text'].replace('\n',' ')
    hits=[m.start() for m in re.finditer(kw,t)]
    print(f"== {n} {j['language'][:5]} helpful={j['helpful']} len={len(t)} hits={len(hits)}")
    if not hits: print('   HEAD:',t[:w*2])
    last=-999
    for h in hits[:3]:
        if h-last<w: continue
        print('  ..',t[max(0,h-w):h+w]); last=h
