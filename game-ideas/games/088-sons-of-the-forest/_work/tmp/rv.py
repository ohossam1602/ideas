import json,sys,re
raw={}
for l in open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[str(d.get('n'))]=d
if len(sys.argv)<2:
    d=next(iter(raw.values())); print(d.keys()); print(len(raw)); sys.exit()
mode=sys.argv[1]
def tx(d):
    for k in ('text','review','t'):
        if k in d: return re.sub(r'\s+',' ',d[k])
if mode=='full':
    for n in sys.argv[2:]:
        print('##',n,raw[n]['date'],raw[n]['language'],raw[n]['hours_then'],'h');print(tx(raw[n]));print()
elif mode=='ctx':
    # rv.py ctx N1,P2 'regex' [width]
    w=int(sys.argv[4]) if len(sys.argv)>4 else 250
    for n in sys.argv[2].split(','):
        t=tx(raw[n]); last=-1; print('##',n,raw[n]['date'],raw[n]['language'],raw[n]['hours_then'],'h')
        for m in re.finditer(sys.argv[3],t,re.I):
            if m.start()<last: continue
            s=max(0,m.start()-w); e=min(len(t),m.end()+w); last=e; print('  ..',t[s:e])
elif mode=='find':
    w=int(sys.argv[3]) if len(sys.argv)>3 else 120
    lim=int(sys.argv[4]) if len(sys.argv)>4 else 60
    c=0
    for n,d in raw.items():
        t=tx(d); ms=list(re.finditer(sys.argv[2],t,re.I))
        if ms:
            c+=1
            if c<=lim:
                last=-1
                for m in ms[:3]:
                    if m.start()<last: continue
                    s=max(0,m.start()-w); e=min(len(t),m.end()+w); last=e
                    print(n,d['date'][2:],'|',t[s:e])
    print('reviews:',c)
if mode=='late':
    # like find, only reviews dated from argv[3] on
    w=130;c=0
    for n,d in raw.items():
        if d['date']<sys.argv[3]: continue
        t=tx(d); ms=list(re.finditer(sys.argv[2],t,re.I))
        if ms:
            c+=1; last=-1
            for m in ms[:3]:
                if m.start()<last: continue
                s=max(0,m.start()-w); e=min(len(t),m.end()+w); last=e
                print(n,d['date'][2:],'|',t[s:e])
    print('reviews:',c)
