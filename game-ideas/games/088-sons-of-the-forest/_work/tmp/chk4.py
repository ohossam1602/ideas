import json,re,sys
d={}
for l in open('_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); d[r.get('n')]=r
def t(n):
    r=d[n]
    return r.get('text') or r.get('review') or ''
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2])
names=sys.argv[3].split(',') if len(sys.argv)>3 else list(d)
for n in names:
    x=t(n).replace('\n',' ')
    last=-1
    for m in pat.finditer(x):
        if m.start()<last: continue
        print(n,'|',x[max(0,m.start()-w):m.end()+w]); last=m.end()+w
