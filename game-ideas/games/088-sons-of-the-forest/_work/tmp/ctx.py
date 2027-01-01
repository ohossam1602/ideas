import json,re,sys
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]); mx=int(sys.argv[3]); only=sys.argv[4] if len(sys.argv)>4 else None
n=0
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l)
    t=d.get('text') or d.get('review') or ''
    if only and d.get('lang','')!=only and d.get('language','')!=only: continue
    last=-999
    for m in pat.finditer(t):
        if m.start()-last<w: continue
        last=m.start()
        print(d['n'],d.get('date','')[:7] if isinstance(d.get('date'),str) else '', '…'+re.sub(r'\s+',' ',t[max(0,m.start()-w):m.end()+w])+'…'); n+=1
        if n>=mx: sys.exit()
