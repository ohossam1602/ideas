import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rev={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    try: r=json.loads(line)
    except Exception: continue
    rev[r['n']]=r
for spec in sys.argv[1:]:
    n,pat,w=spec.split('::'); w=int(w)
    t=' '.join(rev[n]['text'].split())
    ms=list(re.finditer(pat,t,re.I))
    print('##',n,len(ms),'hits')
    for m in ms[:3]:
        print('   ...'+t[max(0,m.start()-w):m.end()+w]+'...')
