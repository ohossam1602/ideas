import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
kind=sys.argv[1]; pat=sys.argv[2]; width=int(sys.argv[3]); lang=sys.argv[4] if len(sys.argv)>4 else 'english'
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
n=0; seen=0
for r in rows:
    if r['kind']!=kind: continue
    if lang!='all' and r['language']!=lang: continue
    t=' '.join(r['text'].split())
    ms=list(re.finditer(pat,t,re.I))
    if not ms: continue
    n+=1
    m=ms[0]
    a=max(0,m.start()-width); b=min(len(t),m.end()+width)
    print(f"{r['n']}({r['helpful']}) ..{t[a:b]}..")
print('REVIEWS:',n)
