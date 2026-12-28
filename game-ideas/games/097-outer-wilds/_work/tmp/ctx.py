import json,re,sys
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 150; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60
n=0
for l in open('reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); t=d.get('text') or d.get('review') or ''
    last=-10**9
    for m in pat.finditer(t):
        if m.start()<last+w: continue
        last=m.start(); n+=1
        if n<=mx: print(d['n'],'|',t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
print('hits',n)
