import json,re,sys
ids=set(sys.argv[1].split(',')); rx=re.compile(sys.argv[2],re.I); w=int(sys.argv[3])
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['n'] in ids:
        t=re.sub(r'\s+',' ',r['text']); last=-9999
        for m in rx.finditer(t):
            if m.start()-last<w: continue
            last=m.start(); print(r['n'],r['date'][:7],r['language'][:4],'…'+t[max(0,m.start()-w):m.end()+w]+'…')
