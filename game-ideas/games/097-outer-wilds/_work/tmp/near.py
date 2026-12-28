import json,re,sys
ids=sys.argv[1].split(','); pat=re.compile(sys.argv[2],re.I); w=int(sys.argv[3])
for l in open('reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d['n'] not in ids: continue
    t=(d.get('text') or d.get('review') or '').replace('\n',' '); last=-9999; k=0
    for m in pat.finditer(t):
        if m.start()<last+w: continue
        last=m.start(); k+=1
        if k<4: print(d['n'],'|',t[max(0,m.start()-w):m.end()+w])
